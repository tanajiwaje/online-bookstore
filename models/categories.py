from extension import db

class Categories(db.Model):
    categoryid = db.Column(db.Integer, primary_key=True)
    categoryname = db.Column(db.String(100))

    books = db.relationship('BookCategories', back_populates='category')
   
    def to_dict(self):
        return {
            "categoryid": self.categoryid,
            "categoryname": self.categoryname,
    
        }
