from flask import Flask
from flask_sqlalchemy import SQLAlchemy 


app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'


db = SQLAlchemy(app)


class Author(db.Model):
    __tablename__ = 'authors'
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(50))

    articles = db.relationship('Article', backref='author', cascade="all, delete")


class Article(db.Model):
    __tablename__ = 'articles'
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(100))
    author_id = db.Column(db.Integer, db.ForeignKey('authors.id', ondelete='CASCADE'))

    comments = db.relationship('Comment', backref='article', cascade="all, delete")


class Comment(db.Model):
    __tablename__ = 'comments'
    id = db.Column(db.Integer, primary_key=True)

    text = db.Column(db.String(200))
    article_id = db.Column(db.Integer, db.ForeignKey('articles.id', ondelete='CASCADE'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)


menga shunaqa 100 foiz toliq qilib 5 ta masala yozib ber
