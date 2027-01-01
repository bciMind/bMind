import unittest
from clock import EARLY, LATE, contains, decode, orbit, step

# Test fixture transcribed from the published letter, not used by the encoder.
FIXTURE = '晚早晚早晚晚早早早早晚早晚早晚晚晚早晚早晚晚早早早早晚早晚早'

class ClockTests(unittest.TestCase):
    def test_letter(self):
        pre,p = orbit()
        self.assertEqual(pre,'')
        self.assertEqual(len(p),16)
        self.assertEqual(p+p,FIXTURE+LATE+LATE)
        self.assertEqual(FIXTURE.count(LATE),14)
    def test_first_return(self):
        a,b=13,0
        for i in range(1,17):
            _,(a,b)=step(a,b,16)
            self.assertEqual((a,b)==(13,0),i==16)
    def test_interval(self):
        for j in range(len(FIXTURE)):
            self.assertTrue(contains(FIXTURE[:j+1],13,16))
            other = EARLY if FIXTURE[j] == LATE else LATE
            self.assertFalse(contains(FIXTURE[:j]+other,13,16))
    def test_midnight_and_noon(self):
        self.assertEqual(orbit(0,1),('',EARLY))
        self.assertEqual(orbit(1,2),('',EARLY+LATE))
        self.assertEqual(step(-1,1,1),(LATE,(0,0)))
    def test_invalid(self):
        with self.assertRaises(ValueError): orbit(1,1)
        with self.assertRaises(ValueError): decode('x')
        with self.assertRaises(TimeoutError): orbit(budget=15)
    def test_each_minute(self):
        for m in range(1440):
            a,b=m,0
            letters=''
            for _ in range(30):
                letter,(a,b)=step(a,b,1440)
                letters+=letter
            self.assertTrue(contains(letters,m,1440))
    def test_half_turn(self):
        a,b = 13,0
        for _ in range(8):
            _,(a,b)=step(a,b,16)
        self.assertEqual((a,b),(5,0))
        p=orbit()[1]
        self.assertEqual(orbit(5,16),('',p[8:]+p[:8]))
if __name__=='__main__': unittest.main()
