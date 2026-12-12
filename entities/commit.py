from datetime import datetime
import uuid

class commit():
    def __init__(self,name,parent,message):
        self._name=name
        self._parent=parent
        self._message=message
        self._timestamp=datetime.now()
        self._id=uuid.uuid()
    
    @property
    def name(self):
        return self._name
    @property
    def parent(self):
        return self._parent
    @property
    def message(self):
        return self._message
    @property
    def _id(self):
        return self._id


