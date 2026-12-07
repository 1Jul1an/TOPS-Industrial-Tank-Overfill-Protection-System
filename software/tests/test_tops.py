"""Requirements-based tests against TRACE v1.2, not hardware validation."""
import unittest
from dataclasses import replace
from controller import Controller, Inputs, Signal, Feedback, Mode, decode
from plant import Plant, Rig, budget_ok


class TOPSTests(unittest.TestCase):
    def note(self, message):
        self.observations.append(message)
        print(f'{self._testMethodName}: {message}', flush=True)

    def setUp(self):
        self.observations = []

    def inputs(self, t, **changes):
        return replace(Inputs(hh=Signal(8, t), lower=Signal(8, t), feedback=Feedback(stamp=t)), **changes)

    def ready(self):
        c = Controller()
        self.assertEqual(c.scan(0, self.inputs(0)).mode, Mode.INHIBITED)
        o = c.scan(1, self.inputs(1, reset=True))
        self.assertEqual(o.mode, Mode.READY)
        return c

    def running(self):
        c = self.ready()
        self.assertTrue(c.scan(2, self.inputs(2, start=True)).run)
        return c

    def rig(self, **params):
        r = Rig(Plant(**params))
        r.start()
        self.assertTrue(r.plant.pump_running and r.plant.valve_open)
        return r

    def safe_intent(self, o):
        self.assertFalse(o.run or o.open or o.permission)

    def test_TC001_normal_filling(self):
        r = self.rig()
        p = r.plant
        p.advance(); o = r.scan()
        self.assertGreaterEqual(p.level, 79)
        self.assertTrue(o.run and not o.latch)
        crossed = p.level
        while p.level < 80:
            p.advance(); o = r.scan()
        self.safe_intent(o); self.assertFalse(o.latch)
        normal = p.level
        r = self.rig(); r.plant.volume = 8.999
        o = r.scan(bpcs=False); self.assertTrue(o.run)
        c = self.ready(); o = c.scan(2, self.inputs(2, lower=Signal(16, 2), start=True))
        self.safe_intent(o)
        self.note(f'Lower wet at {crossed:.5f}%: RUN; BPCS stop at {normal:.5f}%; 89.99% RUN without BPCS stop; lower wet denies new start.')

    def test_TC002_HH_equality_latch(self):
        r = self.rig(); p = r.plant; p.volume = 8.999
        self.assertTrue(r.scan(bpcs=False).run)
        p.advance(); p.volume = 9.0; o = r.scan(bpcs=False, start=True)
        self.safe_intent(o); self.assertTrue(o.latch and o.status.hh_demand)
        self.assertEqual(p.command_at, p.now)
        p.advance(6); p.volume = 7.8
        o = r.scan(bpcs=False); self.safe_intent(o); self.assertTrue(o.latch)
        self.note('89.99% dry; 90.00% wet; STOP/CLOSE at recognition (0 s); latch remains after both dry.')

    def test_TC003_above_HH(self):
        r = self.rig(); r.plant.volume = 9.001
        o = r.scan(bpcs=False, start=True); self.safe_intent(o)
        self.assertTrue(o.status.hh_demand); self.assertEqual(r.plant.command_at, r.plant.now)
        self.note('90.01%: HH wet, both safe commands at 0 s.')

    def test_TC004_priority(self):
        c = self.running()
        for t in range(3, 10):
            o = c.scan(t, self.inputs(t, hh=Signal(16,t), lower=Signal(16,t), start=True, manual_start=True))
            self.safe_intent(o); self.assertTrue(o.latch)
        self.note('7 scans with concurrent BPCS/manual RUN/OPEN requests: 0 unsafe output scans.')

    def test_TC005_current_boundaries_and_faults(self):
        for ma, expected in [(5.5,False),(8,False),(10.5,False),(13.5,True),(16,True),(18.5,True),(5.499,None),(10.501,None),(13.499,None),(18.501,None)]:
            with self.subTest(ma=ma): self.assertIs(decode(Signal(ma,0),0),expected)
        bad = [None, Signal(8,3,False), Signal(None,3), Signal(float('nan'),3), Signal(float('inf'),3), Signal(-float('inf'),3), Signal(12,3), Signal(0,3), Signal(20,3), Signal(8,None), Signal(8,4)]
        for channel in ('hh','lower'):
            for sig in bad:
                with self.subTest(channel=channel,signal=sig):
                    c = self.running(); o = c.scan(3,self.inputs(3,**{channel:sig})); self.safe_intent(o)
                    self.assertTrue(o.status.fault and o.latch)
        self.note(f'10 inclusive/adjacent current cases; {2*len(bad)} invalid channel injections: fault and latched STOP/CLOSE in same scan.')

    def test_TC006_age_contradiction_and_stuck(self):
        c=self.running(); o=c.scan(4,self.inputs(4,hh=Signal(8,2),lower=Signal(8,2)))
        self.assertTrue(o.run)
        o=c.scan(4.001,self.inputs(4.001,hh=Signal(8,2))); self.safe_intent(o); self.assertTrue(o.status.fault)
        c=self.running(); o=c.scan(3,self.inputs(3,hh=Signal(16,3))); self.safe_intent(o); self.assertTrue(o.status.fault and o.status.hh_demand)
        r=self.rig(); p=r.plant; p.volume=9.49
        for _ in range(8):
            p.advance(); o=r.scan(bpcs=False,hh=Signal(8,p.now))
            self.assertTrue(o.run and not o.status.fault)
        self.assertGreater(p.volume,9.5)
        self.note(f'Age 2 s valid; 2.001 s stale; HH wet/lower dry faults. Fresh stuck-dry HH leaves RUN at {p.volume:.6f} m³ >9.5: expected unsafe outcome, not detection.')

    def test_TC007_diagnosed_faults(self):
        for source in ('sensor','logic','output','shared resource'):
            with self.subTest(source=source):
                c=self.running(); o=c.scan(3,self.inputs(3,diagnosed_fault=True)); self.safe_intent(o); self.assertTrue(o.latch and o.status.fault)
                o=c.scan(4,self.inputs(4,start=True)); self.safe_intent(o); self.assertTrue(o.latch)
        c=self.running(); o=c.scan(3,self.inputs(3,hh=Signal(16,3))); self.safe_intent(o); self.assertTrue(o.status.fault)
        self.note('4 abstract diagnosed fault sources + contradiction: immediate trip; clearing flag does not unlatch. No physical detectability credit.')

    def test_TC008_feedback(self):
        c=self.running(); o=c.scan(3,self.inputs(3,feedback=Feedback(False,False,False,3)))
        self.assertTrue(o.run and not o.status.failed_shutdown and not o.status.fault)
        bad=[None,Feedback(stamp=0),Feedback(quality=False,stamp=3),Feedback(contradictory=True,stamp=3),Feedback(stopped=None,stamp=3),Feedback(stamp=float('nan'))]
        for fb in bad:
            with self.subTest(fb=fb):
                c=self.running(); o=c.scan(3,self.inputs(3,feedback=fb)); self.safe_intent(o)
                self.assertTrue(o.status.fault and o.status.unconfirmed and o.latch)
                o=c.scan(4,self.inputs(4,feedback=None,reset=True)); self.safe_intent(o); self.assertTrue(o.latch)
        self.note('Valid running feedback accepted. 6 invalid feedback variants fault and inhibit reset; unconfirmed status visible.')

    def test_TC009_deadline(self):
        for missing in ('stopped','closed','no_sustained_flow'):
            c=self.running(); c.scan(3,self.inputs(3,hh=Signal(16,3),lower=Signal(16,3)))
            for t,expected in [(74.999,False),(75,True),(76,True)]:
                fb=replace(Feedback(stamp=t),**{missing:False})
                o=c.scan(t,self.inputs(t,feedback=fb,reset=t==76)); self.safe_intent(o)
                self.assertIs(o.status.failed_shutdown,expected)
                self.assertTrue(o.latch)
        c=self.running(); c.scan(3,self.inputs(3,hh=Signal(16,3),lower=Signal(16,3)))
        self.assertFalse(c.scan(75,self.inputs(75)).status.failed_shutdown)
        c=self.running(); c.scan(3,self.inputs(3,hh=Signal(16,3),lower=Signal(16,3)))
        c.scan(75,self.inputs(75,feedback=Feedback(closed=False,stamp=75)))
        o=c.scan(76,self.inputs(76)); self.assertTrue(o.status.failed_shutdown and o.latch)
        o=c.scan(77,self.inputs(77,reset=True)); self.assertFalse(o.status.failed_shutdown or o.latch); self.safe_intent(o)
        self.note('Late confirmation alone retains failure latch; valid reset after confirmed isolation clears it without starting.')
        self.note('Each of three missing confirmations: no timeout at 71.999 s, failed at 72 s, reset blocked. All confirmed at 72 s accepted.')

    def test_TC010_energy_and_restore(self):
        for field in ('sis_power','drive_energy','air_ok'):
            with self.subTest(field=field):
                r=self.rig(); p=r.plant; setattr(p,field,False)
                o=r.scan(bpcs=False,start=True); self.safe_intent(o); self.assertTrue(o.latch)
                self.assertIs(o.energized,field!='sis_power')
                p.advance(6); self.assertTrue(p.safe)
                setattr(p,field,True); o=r.scan(bpcs=False,start=True,reset=True); self.safe_intent(o); self.assertTrue(o.latch)
        # Power loss must physically act without calling the controller.
        r=self.rig(); p=r.plant; p.sis_power=False; p.advance(6); self.assertTrue(p.safe)
        p.sis_power=True; o=r.scan(bpcs=False,start=True,reset=True); self.safe_intent(o); self.assertTrue(o.latch); self.assertEqual(o.mode,Mode.INHIBITED)
        self.note('SIS/drive/air loss each produces both safe intents and modeled safe state by 6 s; restoration with held commands blocked. Independent no-scan SIS power-loss case safe at 6 s; reboot with held requests inhibited.')

    def test_TC011_reset_latch(self):
        c=self.running(); c.scan(3,self.inputs(3,hh=Signal(16,3),lower=Signal(16,3)))
        o=c.scan(4,self.inputs(4)); self.assertTrue(o.latch); self.safe_intent(o)
        o=c.scan(5,self.inputs(5,reset=True)); self.assertFalse(o.latch); self.safe_intent(o); self.assertEqual(o.mode,Mode.READY)
        self.note('Cleared HH alone leaves latch set; fresh reset with healthy dry/isolation guards clears only latch.')

    def test_TC012_reset_guards(self):
        for level in (78.99,79,79.01,80):
            r=Rig(Plant(volume=level/10)); r.scan(); r.plant.advance(); o=r.scan(reset=True,bpcs=False)
            self.assertIs(o.latch,level>=79); self.safe_intent(o)
        cases=[('hh',None),('lower',None),('lower_dry_upper_pp',None),('lower_dry_upper_pp',80),('cause_resolved',False),('cause_resolved',None),('protection_ok',False),('protection_ok',None),('maintenance',True),('maintenance',None),('bypass',True),('bypass',None),('restored',False),('restored',None),('proof_ok',False),('proof_ok',None),('diagnosed_fault',True),('diagnosed_fault',None),('sis_power',False),('drive_energy',False),('air_ok',False),('feedback',Feedback(stopped=False,stamp=1)),('feedback',Feedback(closed=False,stamp=1)),('feedback',Feedback(no_sustained_flow=False,stamp=1)),('feedback',None)]
        for key,value in cases:
            with self.subTest(key=key,value=value):
                c=Controller(); c.scan(0,self.inputs(0)); o=c.scan(1,self.inputs(1,reset=True,**{key:value})); self.safe_intent(o); self.assertTrue(o.latch)
        self.note(f'78.99% reset accepted, 79/79.01/80% denied; {len(cases)} independent false/unknown guards deny reset.')

    def test_TC013_held_simultaneous(self):
        c=Controller(); o=c.scan(0,self.inputs(0,reset=True,start=True)); self.assertTrue(o.latch); self.safe_intent(o)
        o=c.scan(1,self.inputs(1,reset=True,start=True)); self.assertTrue(o.latch)
        c.scan(2,self.inputs(2)); o=c.scan(3,self.inputs(3,reset=True,start=True)); self.assertFalse(o.latch); self.safe_intent(o)
        o=c.scan(4,self.inputs(4,start=True)); self.safe_intent(o)
        c.scan(5,self.inputs(5)); self.assertTrue(c.scan(6,self.inputs(6,start=True)).run)
        c=self.ready(); c.scan(2,self.inputs(2,start=True,stop=True)); c.scan(3,self.inputs(3,start=None))
        self.safe_intent(c.scan(4,self.inputs(4,start=True)))
        c=Controller(); c.scan(0,self.inputs(0,reset=True)); c.scan(1,self.inputs(1,reset=None))
        self.assertTrue(c.scan(2,self.inputs(2,reset=True)).latch)
        self.note('Unknown request state does not establish release of start/reset.')
        self.note('Held boot commands rejected; simultaneous reset/start clears latch only; held start rejected; release + fresh start succeeds.')

    def test_TC014_separate_start(self):
        for level in (78.99,79,80):
            r=Rig(); r.scan(); r.plant.advance(); r.scan(reset=True); r.plant.advance(); r.plant.volume=level/10
            o=r.scan(bpcs=False,start=True); self.assertIs(o.run,level<79)
        for changes in ({'protection_ok':False},{'lower_dry_upper_pp':None},{'lower_dry_upper_pp':80},{'feedback':Feedback(closed=False,stamp=2)},{'cause_resolved':False}):
            c=self.ready(); self.safe_intent(c.scan(2,self.inputs(2,start=True,**changes)))
        self.note('Ready fresh start succeeds at 78.99%; denied at 79/80% and five unhealthy/unknown guard cases.')

    def test_TC015_stop_priority(self):
        for stop in ('stop','manual_stop'):
            c=self.running(); o=c.scan(3,self.inputs(3,**{stop:True},manual_start=True)); self.safe_intent(o); self.assertFalse(o.latch)
            self.safe_intent(c.scan(4,self.inputs(4,manual_start=True)))
            c.scan(5,self.inputs(5)); self.assertTrue(c.scan(6,self.inputs(6,manual_start=True)).run)
        c=self.ready(); self.safe_intent(c.scan(2,self.inputs(2,start=True,stop=True)))
        c=self.ready(); self.safe_intent(c.scan(2,self.inputs(2,manual_start=True,protection_ok=False)))
        self.note('BPCS/manual STOP dominates simultaneous start; held start remains denied; fresh manual start works only with permission.')

    def test_TC016_maintenance(self):
        r=self.rig(); o=r.scan(maintenance=True,managed_energy=True); self.safe_intent(o); self.assertFalse(o.test_permitted)
        r.plant.advance(6); o=r.scan(maintenance=True,managed_energy=False); self.assertFalse(o.test_permitted)
        o=r.scan(maintenance=True,managed_energy=True); self.assertTrue(o.test_permitted)
        o=r.scan(maintenance=True,bypass=True,managed_energy=True,start=True,reset=True); self.safe_intent(o); self.assertTrue(o.latch)
        self.note('Maintenance entry stops; test permission denied before isolation or without managed energy; isolated managed test permitted; no filling/reset in bypass.')

    def test_TC017_dry_bound(self):
        for bound,expected in [(79.5,True),(79.999,True),(80,False),(None,False),(float('nan'),False),(-1,False)]:
            c=Controller(); c.scan(0,self.inputs(0)); o=c.scan(1,self.inputs(1,reset=True,lower_dry_upper_pp=bound)); self.assertIs(not o.latch,expected)
        self.note('Documented upper bound 79.5/79.999% accepted; 80%, unknown, nonfinite and negative denied. Actual hysteresis/installation not validated.')

    def test_TC018_restoration(self):
        for changes in ({'bypass':True},{'restored':False},{'restored':None},{'proof_ok':False},{'proof_ok':None},{'maintenance':True}):
            c=self.running(); c.scan(3,self.inputs(3,maintenance=True)); o=c.scan(4,self.inputs(4,reset=True,**changes)); self.safe_intent(o); self.assertTrue(o.latch)
            c.scan(5,self.inputs(5)); o=c.scan(6,self.inputs(6,reset=True)); self.safe_intent(o); self.assertFalse(o.latch)
            self.assertTrue(c.scan(7,self.inputs(7,start=True)).run)
        self.note('Six incomplete restoration/proof states deny reset; after restoration, reset clears only latch; new start required.')

    def test_TC019_status(self):
        c=self.running(); o=c.scan(3,self.inputs(3,hh=Signal(16,3),maintenance=True,bypass=True,diagnosed_fault=True,feedback=Feedback(False,False,False,3)))
        s=o.status; self.assertTrue(s.trip and s.fault and s.maintenance and s.bypass and s.hh_demand and s.unconfirmed); self.assertFalse(s.available)
        o=c.scan(75,self.inputs(75,feedback=Feedback(False,False,False,75),acknowledge=True)); self.assertTrue(o.status.failed_shutdown and o.latch); self.safe_intent(o)
        o=c.scan(76,self.inputs(76,indication_power=False)); self.assertIsNone(o.status); self.safe_intent(o)
        o=c.scan(77,self.inputs(77,acknowledge=True)); self.assertTrue(o.status.failed_shutdown and o.status.trip); self.safe_intent(o)
        self.note('Concurrent flags visible in same scan; timeout visible at 72 s; indication loss yields no status; restored status current; ACK never clears trip.')

    def budget_scenario(self, **params):
        r=self.rig(**params); p=r.plant; p.volume=9.05; initial=p.now
        recognition=None; rec_volume=None; last=None
        for _ in range(125):
            last=r.scan(bpcs=False)
            if last.status.hh_demand and recognition is None:
                recognition=p.now; rec_volume=p.volume
            if p.safe_at is not None: break
            p.advance()
        self.assertIsNotNone(recognition); self.assertIsNotNone(p.safe_at)
        values=(rec_volume,p.command_at-recognition,p.safe_at-recognition,p.tail,p.volume)
        return values, recognition-initial, last

    def test_TC020_budget(self):
        base=dict(hh_threshold=90.5,recognition_delay=18,command_delay=5,pump_delay=67,valve_delay=67,tail=.05)
        values,lag,o=self.budget_scenario(**base)
        self.assertEqual(lag,18); self.assertAlmostEqual(values[0],9.10,8); self.assertEqual(values[1:4],(5,72,.05)); self.assertAlmostEqual(values[4],9.35,8)
        self.assertTrue(budget_ok(*values)); self.assertFalse(o.status.failed_shutdown)
        self.note(f'Boundary: recognition {values[0]:.6f} m³ / {lag}s; output {values[1]}s; physical {values[2]}s; tail {values[3]:.3f}; final {values[4]:.6f} m³; PASS.')
        for key,value in [('recognition_delay',19),('command_delay',6),('valve_delay',68),('tail',.051),('flow_m3h',20)]:
            values,lag,o=self.budget_scenario(**(base|{key:value})); self.assertFalse(budget_ok(*values,recognition_delay=lag,flow_m3h=(value if key=='flow_m3h' else 10)))
            self.note(f'Over-budget {key}={value}: recognition={values[0]:.6f}, lag={lag}, command={values[1]}, physical={values[2]}, tail={values[3]}, final={values[4]:.6f}; expected REJECT.')

        values,lag,_=self.budget_scenario(**(base|{'flow_m3h':1,'recognition_delay':19}))
        self.assertLess(values[0],9.10); self.assertFalse(budget_ok(*values,recognition_delay=lag,flow_m3h=1))
        self.assertFalse(budget_ok(9.1,6,72,.05,9.35))  # independent 5 s limit
        self.assertFalse(budget_ok(9.1,5,72,.05,9.35,hh_transition=90.51))
        self.note(f'Low-flow late recognition: {lag}s at {values[0]:.6f} m³, rejected independently of volume; 6s command with 72s endpoint and 90.51% transition rejected.')

    def test_TC021_energy_and_path_faults_model(self):
        for failed in ('pump_failed','valve_failed','forced_flow'):
            r=self.rig(); p=r.plant; p.volume=9.49; setattr(p,failed,True)
            r.scan(bpcs=False); p.advance(72); o=r.scan(bpcs=False)
            self.safe_intent(o); self.assertTrue(o.status.failed_shutdown); self.assertEqual(o.mode,Mode.FAILED_SHUTDOWN); self.assertFalse(p.safe); self.assertGreater(p.volume,9.5)
            self.note(f'{failed}: physical unsafe at deadline, final {p.volume:.6f} m³; failure flagged.')
        r=self.rig(); p=r.plant; p.sis_power=False; p.advance(6); self.assertTrue(p.safe)
        self.note('Loss of SIS power without execution: local de-energized paths reach modeled safe state. Actual independence not verified.')

    def test_TC022_misleading_feedback_model(self):
        r=self.rig(); p=r.plant; p.volume=9.49; p.valve_failed=True
        r.scan(bpcs=False); p.advance(72)
        o=r.scan(bpcs=False,feedback=Feedback(stamp=p.now))
        self.safe_intent(o); self.assertFalse(o.status.failed_shutdown); self.assertFalse(p.safe); self.assertGreater(p.volume,9.5)
        self.note(f'False all-safe feedback masks failed valve; controller timeout absent, oracle unsafe at {p.volume:.6f} m³. Expected limitation.')

    def test_TC024_proof_interlocks_model(self):
        r=self.rig(); o=r.scan(maintenance=True,managed_energy=True,proof_ok=False); self.safe_intent(o); self.assertFalse(o.test_permitted)
        r.plant.advance(6); o=r.scan(maintenance=True,managed_energy=True,bypass=True,proof_ok=False); self.assertTrue(o.test_permitted); self.safe_intent(o)
        o=r.scan(restored=False,proof_ok=False,reset=True); self.safe_intent(o); self.assertTrue(o.latch)
        self.note('Proof disablement permission only when isolated/managed; failed proof and incomplete restoration block filling. No proof coverage measured.')
