# mine mistake was i was printing the subject.pass insted of passing it 

class subjects:
    
    def __init__(self,s1,s2,s3):
        self.s1 = s1
        self.s2 = s2 
        self.s3 = s3

    def _pass_(self):

        if self.s1 + self.s2 + self.s3 > 100:
           print ("pass")            
        else:
           print ("fail")



o1 = subjects(55,25,60)
o1._pass_()