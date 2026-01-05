#1. Create inheritance using MobilePhone as base class and Apple &
# Samsung as child class
# 1. The base class should have properties:
# 1. ScreenType = Touch Screen
# 2. NetworkType = 4G/5G
# 3. DualSim = True or False
# 4. FrontCamera = (5MP/8MP/12MP/16MP)
# 5. rearCamera = (8MP/12MP/16MP/32MP/48MP)
# 6. RAM = (2GB/3GB/4GB)
# 7. Storage = (16GB/32GB/64GB)

# Base class
class MobilePhone:
    def __init__(self, ScreenType, NetworkType, DualSim, FrontCamera, rearCamera, RAM, Storage):
        self.ScreenType = ScreenType
        self.NetworkType = NetworkType
        self.DualSim = DualSim
        self.FrontCamera = FrontCamera
        self.rearCamera = rearCamera
        self.RAM = RAM
        self.Storage = Storage


# Child class Apple
class Apple(MobilePhone):
    def __init__(self):
        super().__init__(
            "Touch Screen",
            "4G/5G",
            True,
            "5MP/8MP/12MP/16MP",
            "8MP/12MP/16MP/32MP/48MP",
            "2GB/3GB/4GB",
            "16GB/32GB/64GB"
        )


# Child class Samsung
class Samsung(MobilePhone):
    def __init__(self):
        super().__init__(
            "Touch Screen",
            "4G/5G",
            True,
            "5MP/8MP/12MP/16MP",
            "8MP/12MP/16MP/32MP/48MP",
            "2GB/3GB/4GB",
            "16GB/32GB/64GB"
        )


# Object creation
apple = Apple()
samsung = Samsung()

# Output
print(apple.ScreenType)
print(apple.NetworkType)
print(apple.DualSim)
print(apple.FrontCamera)
print(apple.rearCamera)
print(apple.RAM)
print(apple.Storage)

print("-----")

print(samsung.ScreenType)
print(samsung.NetworkType)
print(samsung.DualSim)
print(samsung.FrontCamera)
print(samsung.rearCamera)
print(samsung.RAM)
print(samsung.Storage)
