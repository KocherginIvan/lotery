import random
class lotery_bill(): # создание лотерейного билета
    def __init__(self, name):
        self.name = name
        self.list_0 = random.sample(range(1, 90), 15)
        self.l1 = random.sample(range(0, 8), 4)
        self.l2 = random.sample(range(0, 8), 4)
        self.l3 = random.sample(range(0, 8), 4)
    def cross_out(self, number): # зачеркивание числа в билете
        if number in self.list_0:
            for i in range(len(self.list_0)):
                if self.list_0[i] == number:
                    self.list_0[i] = 0
                    return True
        else:
            return False

    def cross_check(self, number): # проверка наличия числа в билете
        if number in self.list_0:
            return False
        else:
            return True
    @property
    def cross_check_win(self): # проверка победы
        for i in range(len(self.list_0)):
            if self.list_0[i] != 0:
                return False
            if i == len(self.list_0)-1 and self.list_0[i] == 0:
                return True
    def num_str(self, string, length): # обработка для отображения строки лотерейного билета
        string_out = ''
        j_1 = 0
        for i in range(0, 9):
            if i in length:
                string_out += '   '
            else:
                if string[j_1]<= 9 and string[j_1] != 0:
                    string_out += f'  {string[j_1]} '
                elif string[j_1] > 9 :
                    string_out += f' {string[j_1]}'
                elif string[j_1] == 0 :
                    string_out += f' - '
                j_1 += 1
        return string_out

    def bill_out(self): # обработка для отображения лотерейного билета
        self.string_out_1 = self.num_str(sorted(self.list_0[0:5]), self.l1)
        self.string_out_2 = self.num_str(sorted(self.list_0[5:10]), self.l2)
        self.string_out_3 = self.num_str(sorted(self.list_0[10:]), self.l3)
        self.string_separator = '*'*10 + f' {self.name} ' + '*'*10
        return  self.string_separator, self.string_out_1, self.string_out_2, self.string_out_3

    def __str__(self):
        return f'Лотерейный билет {self.name}\nнезачеркнутые числа билета: {[i if i > 0 else '-' for i in self.list_0]}'

    def __eq__(self, other): # проверка на одинаковые билеты
        return sorted(self.list_0) == sorted(other.list_0)

    def __getitem__(self, item): # по числам в билете
        return self.list_0[item]
