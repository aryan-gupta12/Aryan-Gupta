"""Q3. Create a Hybrid Inheritance program: (3 Marks)
• Father: property(), business()
• Son(Father): study()
• Daughter(Father): dance()
• GrandChild(Son, Daughter): gaming()
Create object of GrandChild and call ALL methods.
"""

class Father:
    def property(self):
        print("Father owns a property")
    def business(self):
        print("He also runs a business")

class Son(Father):
    def study(self):
        print("Son studies very well")

class Daughter(Father):
    def dance(self):
        print("Daughter takes dance classes")

class GrandChild(Son, Daughter):
    def gaming(self):
        print("GrandChild plays game in his free time")

grandchild= GrandChild()
grandchild.property()
grandchild.business()
grandchild.study()
grandchild.dance()
grandchild.gaming