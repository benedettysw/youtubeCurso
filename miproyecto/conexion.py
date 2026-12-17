from flask import Flask , render_template 
from flask_sqlalchemy import SQLAlchemy



x = Flask(__name__)

x.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root@localhost/youtube'
x.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

x.secret_key = "legaso43213"

db = SQLAlchemy(x)
