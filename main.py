from pathlib import Path
import json
import random
import string

class Bank:
    database = 'database.json'
    data = []
    try:
         if Path(database).exists():
              with open(database , 'r')  as file:
                data =  json.loads(file.read())#-> jb pura data nikalna ho

    except Exception as err:
        print(f"An error occured as {err} try again")

    @classmethod
    def __update(cls):
        with open(cls.database , 'w') as file:
            file.write(json.dumps(cls.data))  # IMPPP
    @staticmethod
    def __generate_accountnumber():
        char = random.choices(string.ascii_uppercase ,  k = 4)
        digits = random.choices(string.digits ,  k = 8 )
        acc = char + digits
        final = "".join(acc)
        return final
##list to str -> .join -> functionality
    def create_account(self):
        info = {
            'name':input('enter ur name'),
            'age' : int(input('tell the age')),
            'mail' : input('enter ur mail'),
            'balance': 0,
            'accountno.': Bank.__generate_accountnumber(),
            'number': int(input('enter ut 10 digit number'))
        }
        # only for errors
        try:
            while True:
                pin = int(input('enter ur 4 digit pin'))
                if  len(str(pin)) != 4:
                    print('your pin must be of 4 digit ')
                else:
                    info['pin'] = pin
                    break
        except Exception as valueError:
                print('you can only have numbers try again')
        if info['age'] < 18:
             print('u are minor')
             return
        else:
            Bank.data.append(info)
            Bank.__update()

    def deposite_money(self):
        acc_no = input('tell your account number :-')
        pin = int(input('tell your pin:-'))
        #listcomprehension -> dictionary in list.
        #[i for i in l if i % 2 == 0]-> ouput in list form
        user = [i for i in Bank.data if i['pin'] == pin and i['accountno.'] == acc_no]

        if user:
            money = int(input('how much money u want to deposite:-'))
            if money > 100000 or money <= 0:
                print('you cannot deposite  more than 100000 rs or <=0')
            else:
                user[0]['balance'] += money
                print('money added successfully Thanks visit again🤑🤑')
                Bank.__update()
        else:
            print('Invalid accountno. or pin')

    def withdrawl_money(self):
                acc_no = input('tell your account number :-')
                pin = int(input('tell your pin:-'))
                #listcomprehension
                #[i for i in l if i % 2 == 0]-> ouput in list form
                user = [i for i in Bank.data if i['pin'] == pin and i['accountno.'] == acc_no]
        
                if user:
                    money = int(input('how much money u want to withdrawl:-'))
                    if money > user[0]['balance']  or money <= 0:
                        print('insufficient balance')
                    else:
                        user[0]['balance'] -= money
                        print('money withdrawled successfully from your account')
                        Bank.__update()
                else:
                    print('Invalid accountno. or pin')

    def details(self):
        acc_no = input('tell your account number :-')
        pin = int(input('tell your pin:-'))
                        #listcomprehension
                        #[i for i in l if i % 2 == 0]-> ouput in list form
        user = [i for i in Bank.data if i['pin'] == pin and i['accountno.'] == acc_no]
        if user:
            print('your details are : \n' )
            for i in user[0]:
                if i != 'pin':

                    print(f"{i} : {user [0] [i]}")
        else:
            print('Invalid account no. ')
    def update_details(self):
        acc_no = input('tell your account number :-')
        pin = int(input('tell your pin:-'))
        user = [i for i in Bank.data if i['pin'] == pin and i['accountno.'] == acc_no]

        if user == False:
            print('invalid number a pin')
        else:
            newdata = {
                'name' == input('enter to skip or type your new name : '),
                'mail' == input('enter to skip or type your new mail :'),
                'number' == input('enter to skip or type your new number :'),
                'pin' == input('enter to skip or type your new pin :'),
            }

            if newdata ['name'] == "":
                newdata['name'] = user[0]['name']
            if newdata ['mail'] == "":
                newdata['name'] = user[0]['mail']
            if newdata ['number'] == "":
                newdata['number'] = str(user[0]['number'])
            if newdata ['pin'] == "":
                newdata['pin'] = user[0]['pin']

            newdata ['pin'] = int(newdata['pin'])
            newdata ['number'] = int(newdata['number'])

        for i in user[0]:
            if i in newdata:
                user[0][i] = newdata[i]

        Bank._update()

    def delete_user(self):
        acc_no = input('tell your account number')
        pin = int(input('tell your pin:-'))
        user = [i for i in Bank.data if i['pin'] == pin and i['accountno.'] == acc_no]

        if user == False:
            print('invalid number or pin')

        else:
            print('are you  sure press y/n')
            check = input('press (y) or (N)')
            if check == 'y' or check == "Y":
                index = Bank.data.index(user)
                Bank.data.pop(index)

                Bank._update()
            else:
                print('ok')
    

    

                                            
                            
                            

                                
                
                
            
            
                            
            
            



            

        
    









bank = Bank()
print('press 1 for creating an account')
print('press 2 for deposting money')
print('press 3 for withdrawl money')
print('press 4 for checking balance')
print('press 5 for updating some details')
print('press 6 for deactivate your account')
print('press 0 to exit')
check = int(input('tell your response:-'))
bank.create_account()
if check == 1:
    bank.create_account()

if check == 2:
    bank.deposite_money()

if check == 3:
    bank.withdrawl_money()

if check == 4:
    bank.details()

if check == 5:
    bank.update_details()
if check == 6:
    bank.delete_user()




