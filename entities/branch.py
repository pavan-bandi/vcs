class Branch():
    def __init__(self,name,head):
        self._name=name
        self._head=head

    @property
    def name(self):
        return self._name
    
    @property
    def head(self):
        return self._head()

    

