class animal:
    def __init__(self, **kwargs):
        self._type = kwargs['type'] if 'type' in kwargs else 'kitten'
        self._name = kwargs['name'] if 'name' in kwargs else 'fluffy'
        self._sound = kwargs['sound'] if 'sound' in kwargs else 'meow'
    
    def type(self, t = None):
        if t: self._type = t
        return self._type
    
    def name(self, n = None):
        if n: self._name = n
        return self._name
    
    def sound(self, s = None):
        if s: self._sound = s
        return self._sound
    
    def __str__(self):
        return f'The {self.type()} is named {self.name()} and it says {self.sound()}.'

def main():
    a0 = animal(type= 'kitten', name= 'fluffy', sound= 'rwar')
    a1 = animal(type = 'trump', name = 'donald', sound = 'traiff traiff')
    print(a0)
    print(a1)

if __name__ == "__main__":
    main()
