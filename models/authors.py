from extension import db

class Authors(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    authorname = db.Column(db.String(100))

    books = db.relationship('BookAuthors', back_populates='author')
   
    def to_dict(self):
        return {
            "id": self.id,
            "authorname": self.authorname,
    
        }
