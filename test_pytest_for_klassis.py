from moduls.klassis import lotery_bill

class Testlotery_bill:
    def test_init(self):
        a = lotery_bill('max')
        assert a.name == 'max'
        assert len(a.list_0) == 15
        assert len(a.l1) == 4
        assert len(a.l2) == 4
        assert len(a.l3) == 4
    def test_cross_out(self):
        a = lotery_bill('max')
        assert a.cross_out(a.list_0[0]) == True
        assert a.list_0[0] == 0
    def test_cross_check(self):
        a = lotery_bill('max')
        assert a.cross_check(a.list_0[0]) == False
        assert a.cross_check(1) == True
    def test_cross_check_win(self):
        a = lotery_bill('max')
        assert a.cross_check_win == False
        for j in range(len(a.list_0)):
            a.list_0[j] = 0
        assert a.cross_check_win == True
    def test_num_str(self):
        a = lotery_bill('max')
        assert type(a.num_str(a.list_0[0:5], a.l1)) == str
    def test_bill_out(self):
        a = lotery_bill('max')
        string_sep, string_1, string_2, string_3 = a.bill_out()
        assert type(string_sep) == str
        assert type(string_1) == str
        assert type(string_2) == str
        assert type(string_3) == str
