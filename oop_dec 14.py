'''
Polymorphism --> Poly means many,morph --> forms

Method Overloading,Method Overriding,Operator Overloading..

#HotStar --> Free User,Premium User,VIp User
class HotStar:
    """basic example to understand polymorphism"""
    def watch(self):
        print(f'Welcome to HotStar Home page.... Content Loading')
    def watch(self,movie):
        self.movie = movie
        print(f'Loaded Hotstar and watching {self.movie}')
user = HotStar()
#user.watch("Loki")

#Now we extend above Method overloading case with default arguments
class HotStar:
    """MOL with default arguments"""
    def watch(self,movie=None):
        self.movie = movie
        if self.movie == None:
            print(f'Welcome to HotStar Home page.... Content Loading')
        else:
            print(f'Watching {self.movie}')
user1 = HotStar()
user1.watch()
user1.watch("Loki")

#Method Overloading with Variable length arguments usage
class HotStar:
    """MOL with *args usage"""
    def add_to_watchlist(self,*movies):
        print(f'Movies Added.....')
        for movie in movies:
            print(f'User watching {movie}')
user = HotStar()
user.add_to_watchlist("Leo","Vikram","Raajasaab","Itlu Arjuna")

#Method Overloading with type of arguments usage

class HotStar:
    """Checking the type of arguments usage"""
    def movies_list(self,content):
        if isinstance(content,str):
            print(f'Watching {content}')
        elif isinstance(content,list):
            print(f'Movies added')
            for movie in content:
                print(movie)
u1 = HotStar()
u1.movies_list("Vikram")
data = ["Leo","Vikram","Raajasaab","Itlu Arjuna"]
u1.movies_list(data)

#Above cases --> Method Overloading (Compile time Polymorphism)

#Method overriding --> Inheritance case (As when child class and
#parent class possess the same method name where we only want the
#behaviour change for both parent and child classes)


#Different Subsrciption plans in HotStar..

class Free_User:
    """Method Overriding with Hotstar scenario of different subscrptn plan"""
    def watch(self):
        print(f'Watching Free Content with Advertisements')

class VIP_User(Free_User):
    def watch(self):
        print(f'Watching Premium Content without Adverstisements')

class Premium_User(Free_User):
    def watch(self):
        print(f'Watching Live Content and Premium Movies')
u1= Free_User()
#u1.watch()
u2 = VIP_User()
#u2.watch()
u3 = Premium_User()
u3.watch()

#Different objects with same method exhibitng different behaviour
#if you want to access parent class method also instead of overriding
#super()

class Free_User:
    """Method Overriding with Hotstar scenario of different subscrptn plan"""
    def watch(self):
        print(f'Watching Free Content with Advertisements')

class VIP_User(Free_User):
    def watch(self):
        super().watch()
        print(f'Watching Premium Content without Adverstisements')

class Premium_User(Free_User):
    def watch(self):
        super().watch()
        print(f'Watching Live Content and Premium Movies')
u1 = VIP_User()
#u1.watch()
u2= Premium_User()
u2.watch()
'''

#if you can transform the above Hierarchical to Multilevel
#premium User get all access...
'''
#Operator overloading --> +,-,*,/
#Magic Methods / Dunder methods
a= 15;b = 25
print(a+b)
print(a.__add__(35))
print("codegnan"+"python")
print("codegnan".__add__("Python"))

a = "Codegnan is in Vizag"
print(a)
print(a.__str__()) #it just returns same as above output

a=[1,2,3,4];b = [3,4,5]
print(a+b) #merging
print(a.__add__(b))
'''
class WatchHistory:
    """Watch History"""
    def __init__(self,hours):
       self.hours = hours
    def __add__(self,other):
       return self.hours+other.hours
    def new(self):
        return f'Watching content for {self.hours} hours'
#u1 = WatchHistory(100)
#u2 = WatchHistory(50)
#print(u1+u2) #TypeError
#print(u1.hours + u2.hours)
u1 = WatchHistory(100)
u2 = WatchHistory(50)
print(u1+u2)
print(u1.new(),u2.new())





































































                
























        






