# 2. Create basic mobile phone functionalities in the classes like:
# make_call, recieve_call, take_a_picture, etc.
# Use super() constructor for calling parent class’s constructor
# Make some objects of Apple class with different properties
# Make some objects of Samsung class with different properties

# Base class
class MobilePhone:
    def __init__(self, make_call, recieve_call, take_a_picture):
        self.make_call = make_call
        self.recieve_call = recieve_call
        self.take_a_picture = take_a_picture

# Child class Apple
class Apple(MobilePhone):
    def __init__(self):
        super().__init__(
            "make_a_call",
            "recieve_call",
            "take_a_picture"
        )

# Child class Samsung
class Samsung(MobilePhone):
    def __init__(self):
        super().__init__(
            "do_a_video_call",
            "recieve_a_video_call",
            "take_a_video_picture"
        )

# Object creation
apple = Apple()
samsung = Samsung()

# Output
print(apple.make_call)
print(apple.recieve_call)
print(apple.take_a_picture)

print("-----")

print(samsung.make_call)
print(samsung.recieve_call)
print(samsung.take_a_picture)

# Output:
# make_a_call
# recieve_call
# take_a_picture
# -----
# do_a_video_call
# recieve_a_video_call
# take_a_video_picture