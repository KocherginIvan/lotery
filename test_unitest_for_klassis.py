from moduls.klassis import lotery_bill
import unittest
class Testlotery_bill_unitest(unittest.TestCase):
    def setUp(self):
        self.a = lotery_bill('max')
    def tearDown(self):
        del self.a
    def test_init(self):
        a = lotery_bill('max')
        self.assertEqual(self.a.name, 'max')
        self.assertEqual(len(self.a.list_0), 15)
        self.assertEqual(len(self.a.l1), 4)
        self.assertEqual(len(self.a.l2), 4)
        self.assertEqual(len(self.a.l3), 4)
    def test_cross_out(self):
        a = lotery_bill('max')
        self.assertTrue(self.a.cross_out(self.a.list_0[0]))
        self.assertEqual(self.a.list_0[0], 0)
    def test_cross_check(self):
        # a = lotery_bill('max')
        self.assertFalse(self.a.cross_check(self.a.list_0[0]))
        self.assertTrue(self.a.cross_check(0))
    def test_cross_check_win(self):
        a = lotery_bill('max')
        self.assertFalse(self.a.cross_check_win)
        for j in range(len(self.a.list_0)):
            self.a.list_0[j] = 0
        self.assertTrue(self.a.cross_check_win)
    def test_num_str(self):
        a = lotery_bill('max')
        self.assertEqual(type(self.a.num_str(self.a.list_0[0:5], self.a.l1)), str)
    def test_bill_out(self):
        a = lotery_bill('max')
        string_sep, string_1, string_2, string_3 = self.a.bill_out()
        self.assertEqual(type(string_sep), str)
        self.assertEqual(type(string_1), str)
        self.assertEqual(type(string_2), str)
        self.assertEqual(type(string_3), str)
    def test_str(self):
        a = lotery_bill('max')
        self.assertEqual(str(a), str(f'Лотерейный билет {a.name}\nнезачеркнутые числа билета: {[i if i > 0 else '-' for i in a.list_0]}'))
    def test_eq(self):
        a = lotery_bill('gamer_1')
        b = lotery_bill('gamer_2')
        self.assertTrue(a != b)
    def test_getitem(self):
        a = lotery_bill('gamer_1')
        self.assertEqual(a[0], a.list_0[0])

