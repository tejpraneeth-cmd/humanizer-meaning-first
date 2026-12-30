import unittest, tempfile, json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from check_invariants import compare, load_aligned_pairs
class Regression(unittest.TestCase):
    def test_literals(self):
        for a,b in [('25 cm','25 mm'),('-5 V','+5 V'),('90%','90% and 99%'),('ESP32','ESP32 and MPU6050'),('5 V and 5 V','5 V'),('Gain = a * b.','Gain = a / b.'),('Result [1].','Result [2].')]:
            with self.subTest(a=a): self.assertTrue(compare(a,b))
    def test_logic(self):
        for a,b in [('Must not start.','Must start.'),('May start.','Must start.'),('Two motors.','Three motors.')]:
            with self.subTest(a=a): self.assertTrue(compare(a,b,review_logic=True))
    def test_valid(self):
        self.assertFalse(compare('The ESP32 operates at 100 Hz.','At 100 Hz, the ESP32 operates.'))
    def test_coverage(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'pairs.json'
            p.write_text(json.dumps([{'source':'A. B.','revision':'C.'}]))
            self.assertEqual(len(load_aligned_pairs(p,'A. B.','C.')),1)
            for a,b in [('A. B. B.','C.'),('A. B.','C. D.'),('B. A.','C.')]:
                with self.subTest(a=a,b=b), self.assertRaises(ValueError): load_aligned_pairs(p,a,b)
    def test_relations(self):
        for a,b in [('Controller A handles steering; controller B handles grasping.', 'Controller B handles steering; controller A handles grasping.'), ('The motor uses 5 V; the sensor uses 3 V.', 'The motor uses 3 V; the sensor uses 5 V.'), ('Pump X supplies water; pump Y supplies oil.', 'Pump X supplies oil; pump Y supplies water.')]:
            with self.subTest(a=a): self.assertTrue(compare(a,b,review_logic=True))
        from check_invariants import relation_changes
        self.assertFalse(relation_changes('Motor uses 5 V; sensor uses 3 V.', 'The sensor uses 3 V, while the motor uses 5 V.'))
    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            d=Path(d); a=d/'a'; b=d/'b'; p=d/'pairs'; t=d/'terms'
            a.write_text('CUSTOM_BUS operates at 100 Hz.'); b.write_text('CUSTOM_BUS runs at 100 Hz.')
            p.write_text(json.dumps([{'source':a.read_text(),'revision':b.read_text()}])); t.write_text(json.dumps(['CUSTOM_BUS']))
            cmd=[sys.executable,str(ROOT/'scripts/check_invariants.py'),str(a),str(b),'--scope','blocks','--aligned-pairs',str(p),'--review-logic','--protect-file',str(t)]
            self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,0)
            p.write_text('[]'); self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,2)

    def test_gate_a_v3_modes_and_reordering(self):
        from check_invariants import relation_changes
        # Verb swap across parallel clauses
        self.assertTrue(relation_changes(
            "Motor drives shaft; sensor reads bus.",
            "Motor reads bus; sensor drives shaft.",
        ))
        # Quantity swap: review_logic=False does not catch cross-entity swap with identical literal counts
        self.assertEqual(compare(
            "Motor draws 500 mA; servo draws 100 mA.",
            "Motor draws 100 mA; servo draws 500 mA.",
            review_logic=False,
        ), [])
        # Quantity swap: review_logic=True catches clause relation reassignment
        self.assertTrue(compare(
            "Motor draws 500 mA; servo draws 100 mA.",
            "Motor draws 100 mA; servo draws 500 mA.",
            review_logic=True,
        ))
        # Legitimate clause reordering through compare() without temporal 'while'
        self.assertEqual(compare(
            "The ESP32 operates at 100 Hz.",
            "At 100 Hz, the ESP32 operates.",
            review_logic=True,
        ), [])
        # Prior to / before normalization preserves scope
        self.assertEqual(compare(
            "The apparatus was cleaned prior to use.",
            "The apparatus was cleaned before use.",
            review_logic=True,
        ), [])
        # Temporal 'while' addition stays flagged for review under review_logic=True
        self.assertTrue(compare(
            "Motor uses 5 V; sensor uses 3 V.",
            "The sensor uses 3 V, while the motor uses 5 V.",
            review_logic=True,
        ))
        # Ambiguous / unsupported structure abstains
        self.assertEqual(relation_changes(
            "If calibration drifts under thermal load, recalibrate before launch.",
            "Recalibrate prior to launch whenever drift appears.",
        ), [])

    def test_v3_ambiguous_contractions_ranges_temporal_and_modal(self):
        # Ambiguous 'I'd read' is not silently expanded to 'would'
        issues_d = compare("I'd read the log.", "I would read the log.", review_logic=True)
        self.assertTrue(any(k == "logic cue: modality" for k, _, _ in issues_d))
        # Written-number range change flagged under review_logic=True
        self.assertTrue(compare("Two to four trials.", "Five to eight trials.", review_logic=True))
        # Temporal reversal flagged under review_logic=True
        self.assertTrue(compare("Calibrate before powering the motor.", "Calibrate after powering the motor.", review_logic=True))
        # Modal negation removal flagged under review_logic=True
        self.assertTrue(compare("The valve must not open.", "The valve must open.", review_logic=True))
        # Unseen valid edit passes literal-only check
        self.assertFalse(compare("ESP-NOW packet loss stayed below 2% across 50 trials.", "Across 50 trials, ESP-NOW packet loss remained under 2%.", review_logic=False))
