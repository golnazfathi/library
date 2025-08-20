import pyodbc
class DataAcces:
    def __init__(self):
        self.con=pyodbc.connect("DRIVER={ODBC Driver 17 for SQL Server};"
                         "SERVER=DESKTOP-SJT1JFQ\\SQLEXPRESS;"
                         "DATABASE=section;"
                         "Trusted_Connection=yes;" 
                         "UID='gol';"
                         "Password='12345';"  )
        self.cursor1=self.con.cursor()
    def Create(self,name,family):
        self.cursor1.execute(
            "insert into f (name,family)  values(?,?)",(name,family)
        )
        self.con.commit()
        return "کاربر به لیست اضافه شد."

    def Read(self):
        self.cursor1.execute(
            "select  * from f"
        )
        return self.cursor1.fetchall()


    def Update(self,name,family,id):
        self.cursor1.execute(
            "update f set name=? , family=? where id=?",(name,family,id)
        ) 
        self.con.commit()
        return "تغییرات دخیره شد. "
    
    def Delete(self,id):
        self.cursor1.execute(
            "delete from f where id=?",(id,)
        )
        self.con.commit()
        return "deleted user"

