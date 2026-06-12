"""Q4. Create class AgeVerification: (4 Marks)
• Method set_age(age):
→ If age < 0 : raise ValueError
→ If age < 18 : raise custom UnderAgeError
→ If age > 100 : raise custom InvalidAgeError
→ Else : print 'Valid age!'
• Handle all exceptions with finally block"""

class AgeVerification:
    def set_age(self):

        try: 
            age = int(input("Enter your age: "))
            if age < 0 :
                print("ValueError")
            elif age < 18:
                print("raise custom UnderAgeError")
            elif age > 100:
                print("raise custom InvalidAgeError")
        except:
            print("Print Valid age!")
        finally:
            print("Your age verification is done.")

user = AgeVerification()
user.set_age()