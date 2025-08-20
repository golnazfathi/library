
class BusinessLogic:
    def __init__(self,dataacces):
        self.dataacces=dataacces
    
    def AddUser(self,name,family):
        try:
            return self.dataacces.Create(name,family)
        except Exception as e:
            print("error: ",e)
    
    def ShowUser(self):
        try:
            return self.dataacces.Read()
        except Exception as e:
            print("error: ",e)

    def Delete(self,id):
        try:
            return self.dataacces.Delete(id)
        except Exception as e:
            print("error",e)
    
    def Update(self,name,family,id):
        try:
            return self.dataacces.Update(name,family,id)
        except Exception as e:
            print("error",e)
   
                

        
