# LAB2
# REMINDER: The work in this assignment must be your own original work and must be completed alone.

import math

# -------- SECTION 1
#get and set the instructor’s name, view the list of courses, add a course without creating duplicates, and remove a course if it exists
class Instructor:
    '''
        >>> t1= Instructor('John Doe')
        >>> t1.get_name()
        'John Doe'
        >>> t1.get_courses()
        []
        >>> t1.add_course('MATH140')
        >>> t1.get_courses()
        ['MATH140']
        >>> t1.add_course('STAT100')
        >>> t1.get_courses()
        ['MATH140', 'STAT100']
        >>> t1.add_course('STAT100')
        >>> t1.get_courses()
        ['MATH140', 'STAT100']
        >>> t1.remove_course('MATH141')
        >>> t1.get_courses()
        ['MATH140', 'STAT100']
        >>> t1.remove_course('MATH140')
        >>> t1.get_courses()
        ['STAT100']
    '''
    courses = []
    def __init__(self, name):
        #--- YOUR CODE STARTS HERE
        self.name = name
        

    def get_name(self):
        #--- YOUR CODE STARTS HERE
        if self.name is None: #Sees if there is any name input available to return
            print(f"Instructor's name is not specified")
        return self.name
        

    def set_name(self, new_name):
        #--- YOUR CODE STARTS HERE
        if self.name is None: #Sees if there is any name input
            print(f"Need to set an instructor's name first.")
        elif len(new_name) == 0:
            print(f"Need to input a new name before changing.")
        else:
            self.name = new_name


    def get_courses(self):
        #--- YOUR CODE STARTS HERE
        return self.courses

    def remove_course(self, course):
        #--- YOUR CODE STARTS HERE
        if course in self.courses:
            self.courses.remove(course)
        
        
    def add_course(self,course):
        #--- YOUR CODE STARTS HERE
        if course not in self.courses: #adds course if not already there
            self.courses.append(course)
        


# -------- SECTION 2   
#add stock with stock_pantry, remove items with get_item, and transfer items between pantries using transfer   
class Pantry:
    """"
        >>> sara_pantry = Pantry()                
        >>> sara_pantry.stock_pantry('Bread', 2)
        'Pantry Stock for Bread: 2.0'
        >>> sara_pantry.stock_pantry('Cookies', 6) 
        'Pantry Stock for Cookies: 6.0'
        >>> sara_pantry.stock_pantry('Chocolate', 4) 
        'Pantry Stock for Chocolate: 4.0'
        >>> sara_pantry.stock_pantry('Pasta', 3)     
        'Pantry Stock for Pasta: 3.0'
        >>> sara_pantry
        I am a Pantry object, my current stock is {'Bread': 2.0, 'Cookies': 6.0, 'Chocolate': 4.0, 'Pasta': 3.0}
        >>> sara_pantry.get_item('Pasta', 2)     
        'You have 1.0 of Pasta left'
        >>> sara_pantry.get_item('Pasta', 6) 
        'Add Pasta to your shopping list!'
        >>> sara_pantry
        I am a Pantry object, my current stock is {'Bread': 2.0, 'Cookies': 6.0, 'Chocolate': 4.0, 'Pasta': 0.0}
        >>> ben_pantry = Pantry()                    
        >>> ben_pantry.stock_pantry('Cereal', 2)
        'Pantry Stock for Cereal: 2.0'
        >>> ben_pantry.stock_pantry('Noodles', 5) 
        'Pantry Stock for Noodles: 5.0'
        >>> ben_pantry.stock_pantry('Cookies', 9) 
        'Pantry Stock for Cookies: 9.0'
        >>> ben_pantry.stock_pantry('Cookies', 8) 
        'Pantry Stock for Cookies: 17.0'
        >>> ben_pantry.get_item('Pasta', 2)       
        "You don't have Pasta"
        >>> ben_pantry.get_item('Cookies', 2.5) 
        'You have 14.5 of Cookies left'
        >>> sara_pantry.transfer(ben_pantry, 'Cookies')
        >>> sara_pantry
        I am a Pantry object, my current stock is {'Bread': 2.0, 'Cookies': 20.5, 'Chocolate': 4.0, 'Pasta': 0.0}
        >>> ben_pantry.transfer(sara_pantry, 'Rice')
        >>> ben_pantry.transfer(sara_pantry, 'Pasta')
        >>> ben_pantry
        I am a Pantry object, my current stock is {'Cereal': 2.0, 'Noodles': 5.0, 'Cookies': 0.0}
        >>> ben_pantry.transfer(sara_pantry, 'Pasta')
        >>> ben_pantry
        I am a Pantry object, my current stock is {'Cereal': 2.0, 'Noodles': 5.0, 'Cookies': 0.0}
        >>> sara_pantry
        I am a Pantry object, my current stock is {'Bread': 2.0, 'Cookies': 20.5, 'Chocolate': 4.0, 'Pasta': 0.0}
    """

    def __init__(self):
        self.items = {} #dict
    
    def __repr__(self):
        #--- YOUR CODE STARTS HERE
        return f"I am a Pantry object, my current stock is {self.items}"
        

    def stock_pantry(self, item, qty):
        #--- YOUR CODE STARTS HERE
        if item not in self.items: #add item to dict 
            self.items[item] = float(qty)
        else:
            self.items[item] += float(qty) #adds when item is already in dict
        return f"Pantry Stock for {item}: {self.items[item]}" 
        


    def get_item(self, item, qty):
        #--- YOUR CODE STARTS HERE
        if item not in self.items:
            return f"You don't have {item}"
        elif qty > self.items[item]: #quanity asked was greater than what was in item dict
            self.items[item] = 0.0
            return f"Add {item} to your shopping list!"
        else:
            self.items[item] -= float(qty)
            return f"You have {self.items[item]} of {item} left"
        
    
    def transfer(self, other_pantry, item):
        #--- YOUR CODE STARTS HERE
        if item in other_pantry.items:
            if other_pantry.items[item] != 0: #cant transfer 0 items
                if item in self.items:
                    self.items[item] += float(other_pantry.items[item]) #add because item already there
                    other_pantry.items[item] = 0.0
                else:
                    self.items[item] = float(other_pantry.items[item]) #adds key to item dict
                    other_pantry.items[item] = 0.0
        


# -------- SECTION 3
#implements the game itself, allowing a player to make guesses, receive feedback on correct letters and positions, and update their game record
win = 0
class Player:
    """
        >>> p1 = Player('Susy')
        >>> print(p1)
        No game records for Susy
        >>> p1.update_loss()
        >>> p1
        *Game records for Susy*
        Total games: 1
        Games won: 0
        Games lost: 1
        Best game: None
        >>> p1.update_win(5)
        >>> p1.update_win(2)
        >>> p1
        *Game records for Susy*
        Total games: 3
        Games won: 2
        Games lost: 1
        Best game: 2 attempts
    """
    
    def __init__(self, name):
        #--- YOUR CODE STARTS HERE
        self.name = name
        self.totalGames = 0
        self.win = 0
        self.lose = 0
        self.bestAtt = None
        

    def update_win(self, att):
        #--- YOUR CODE STARTS HERE
        self.win += 1
        if self.bestAtt == None: # updates best attempt
            self.bestAtt = att
        elif att < self.bestAtt:
            self.bestAtt = att
        self.totalGames += 1
        
    
    def update_loss(self):
        #--- YOUR CODE STARTS HERE
        self.lose += 1 # updates loss count
        self.totalGames += 1
        
    

    def __str__(self):
        #--- YOUR CODE STARTS HERE
        if self.totalGames == 0:
            return f"No game records for {self.name}"
        elif self.win == 0:
            return f"""*Game records for {self.name}*\nTotal games: {self.totalGames}\nGames won: {self.win}\nGames lost: {self.lose}\nBest game: {self.bestAtt}"""
        else:
            return f"""*Game records for {self.name}*\nTotal games: {self.totalGames}\nGames won: {self.win}\nGames lost: {self.lose}\nBest game: {self.bestAtt} attempts"""


    __repr__=__str__

class Wordle:
    """
        >>> p1 = Player('Susy')
        >>> p2 = Player('Taylor')
        >>> w1 = Wordle(p1, 'water')
        >>> w2 = Wordle(p2, 'cloud')
        >>> w3 = Wordle(p1, 'jewel')
        >>> w1.play('camel')
        '_A_E_'
        >>> w1.play('ranes')
        'rA_E_'
        >>> w1.play('baner')
        '_A_ER'
        >>> w1.play('pacer')
        '_A_ER'
        >>> w1.play('water')
        'You won the game'
        >>> w1.play('rocks')
        'Game over'
        >>> w1.play('other')
        'Game over'
        >>> w3.play('beast')
        '_E___'
        >>> w3.play('peace')
        '_E__e'
        >>> w3.play('keeks')
        '_Ee__'
        >>> w3.play('jewel')
        'You won the game'
        >>> w2.play('classes')
        'Guess must be 5 letters long'
        >>> w2.play('cs132')
        'Guess must be all letters'
        >>> w2.play('audio')
        '_ud_o'
        >>> w2.play('kudos')
        '_udo_'
        >>> w2.play('would')
        '_oulD'
        >>> w2.play('bound')
        'The word was cloud'
        >>> w2.play('cloud')
        'Game over'
        >>> p1
        *Game records for Susy*
        Total games: 2
        Games won: 2
        Games lost: 0
        Best game: 4 attempts
        >>> p2
        *Game records for Taylor*
        Total games: 1
        Games won: 0
        Games lost: 1
        Best game: None
    """
    attempts = 6 # how many guess you get
    def __init__(self, player, word):
        #--- YOUR CODE STARTS HERE
        self.player = player
        self.word = word
        self.count = 0 # how many guess you made so far
        self.overCount = 0
    

    def process_guess(self, guess):
        #--- YOUR CODE STARTS HERE
        self.guess = guess
        if len(guess) != 5:
            return f"Guess must be 5 letters long"
        if guess.isalpha() != True:
            return f"Guess must be all letters"
        string = ""
        for index in range(len(guess)):
            guess = str(guess)
            if guess[index] == self.word[index]: #uppercases if letter is in correct place
                string += guess[index].upper()
            elif guess[index] in self.word: #adds letter because right letter but wrong spot
                string += guess[index]
            else:
                string += "_" #fills in string blanks
        return string


    def play(self, guess):
        #--- YOUR CODE STARTS HERE
        if guess == self.word and self.overCount == 0: # found winning word and the game did not finish because the overcount = 0
            self.overCount += 1
            self.count += 1 #counts winning guess
            self.player.update_win(self.count) #updates win total
            return f"You won the game"
        if self.count == (self.attempts - 1) and self.overCount == 0: #lost for the first time(cause of overCount = 0)
            self.overCount += 1
            self.count += 1 #counts losing guess
            self.player.update_loss()# updates loss total
            return f"The word was {self.word}"
        elif self.overCount > 0:
            return f"Game over"
        if len(guess) != 5:
            self.count += 1
            return f"Guess must be 5 letters long"
        if guess.isalpha() != True:
            self.count += 1
            return f"Guess must be all letters"
        
        string = Wordle.process_guess(self, guess)
        self.count += 1
        return string
# why the extra lowercase letters in testing
# does  the no hardcoded attempts count as how many guesses made so far or how many attempts are given         
       



# -------- SECTION 4
#classes allow geometric calculations and operations with points and lines in 2D space
class Point2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Line: 
    ''' 
        >>> p1 = Point2D(-7, -9)
        >>> p2 = Point2D(1, 5.6)
        >>> line1 = Line(p1, p2)
        >>> line1.getDistance
        16.648
        >>> line1.getSlope
        1.825
        >>> line1
        y = 1.825x + 3.775
        >>> line2 = line1*4
        >>> line2.getDistance
        66.592
        >>> line2.getSlope
        1.825
        >>> line2
        y = 1.825x + 15.1
        >>> line1
        y = 1.825x + 3.775
        >>> line3 = line1*4
        >>> line3
        y = 1.825x + 15.1
        >>> line5=Line(Point2D(6,48),Point2D(9,21))
        >>> line5
        y = -9.0x + 102.0
        >>> Point2D(45,3) in line5
        False
        >>> Point2D(34,-204) in line5
        True
        >>> line6=Line(Point2D(2,6), Point2D(2,3))
        >>> line6.getDistance
        3.0
        >>> line6.getSlope
        inf
        >>> isinstance(line6.getSlope, float)
        True
        >>> line6
        Undefined
        >>> line7=Line(Point2D(6,5), Point2D(9,5))
        >>> line7.getSlope
        0.0
        >>> line7
        y = 5.0
        >>> Point2D(9,5) in line7
        True
        >>> Point2D(89,5) in line7
        True
        >>> Point2D(12,8) in line7
        False
        >>> (9,5) in line7
        False
    '''
    
    def __init__(self, point1, point2):
        #--- YOUR CODE STARTS HERE
        self.point1 = point1
        self.point2 = point2

    #--- YOUR CODE STARTS HERE
    @property
    def getDistance(self):
        import math
        return round((math.sqrt((self.point2.x-self.point1.x)**2+(self.point2.y-self.point1.y)**2)),3) #just the distance formula
       
    
    #--- YOUR CODE STARTS HERE
    @property
    def getSlope(self): # why address both here and getDistance got both format and repr
        x1 = self.point1.x
        y1 = self.point1.y
        x2 = self.point2.x
        y2 = self.point2.y
        if x1 == x2 and y1 == y2: #prevents 0/0 error
            return "Undefined"
        elif x1 != x2: #prevent num/0 error
            return round((self.point2.y - self.point1.y) / (self.point2.x - self.point1.x), 3)
        else:
            return math.inf
    

    #--- YOUR CODE CONTINUES HERE
    def __str__(self):
        slope = self.getSlope
        if slope != math.inf and isinstance(slope, float): #want a float, but inf counts as a float and this prevents it
            x = self.point1.x
            y = self.point1.y
            b = -1* (-y + (x * slope)) #solving for b in y = mx + b
            b = round(b, 3)
            if slope != 0:
                return f"y = {slope}x + {b}"
            else:
                return f"y = {b}"
        else:
            return f"Undefined"
    
    __repr__ = __str__

    def __mul__(self, num):
        if isinstance(num, int): #multiplis every number in line and puts it into a new line
            newx1 = self.point1.x * num
            newy1 = self.point1.y * num
            newx2 = self.point2.x * num
            newy2 = self.point2.y * num
            p1 = Point2D(newx1, newy1)
            p2 = Point2D(newx2, newy2)
            newLine = Line(p1, p2)
            return newLine
        else:
            return None
    
    def __contains__(point, self):
        pointX = point.point1.x #getting x and y values from line
        pointY = point.point1.y
        pointSlope = point.getSlope
        if isinstance(self, Point2D): #Doc tests don't want to test point if it didn't come from Point2D
            x = self.x #getting x and y values from self
            y = self.y
            if pointSlope != math.inf and isinstance(pointSlope, float): #want a float, but inf counts as a float and this prevents it
                pointb = -1* (-pointY + (pointX * pointSlope)) #find b in y = mx + b
                findY = (x * pointSlope) + pointb #point unknown point into the y = mx +b equation
                if findY == y: #See if the y calculated equaled y from unknown point
                    return True
                else:
                    return False
            else:
                return False
        else:
            return False
    
            




def run_tests():
    import doctest

    # Run tests in all docstrings
    #doctest.testmod(verbose=True)
    
    # Run tests per function - Uncomment the next line to run doctest by function. Replace Pantry with the name of the class you want to test
    doctest.run_docstring_examples(Line, globals(), name='LAB2',verbose=True)
    pass
    

if __name__ == "__main__":
    run_tests()