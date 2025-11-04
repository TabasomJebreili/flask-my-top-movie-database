from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import requests
from sqlalchemy import desc
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
api_url = os.getenv("api_url")
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv("SECRET_KEY")
Bootstrap5(app)


class EditForm(FlaskForm):
    rating = StringField(label="Your Rating out of 10 e.g. 7.5", validators=[DataRequired()])
    review = StringField(label="Your Review", validators=[DataRequired()])
    submit = SubmitField(label="Done")


class AddForm(FlaskForm):
    add = StringField(label="Movie Title", validators=[DataRequired()])
    submit = SubmitField(label="Add Movie")

# CREATE DB


class Base(DeclarativeBase):
    pass


app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///movies.db"
db = SQLAlchemy(model_class=Base)
db.init_app(app)

# CREATE TABLE


class Movie(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(unique=True, nullable=False)
    year: Mapped[int] = mapped_column(nullable=False)
    description: Mapped[str] = mapped_column(nullable=False)
    rating: Mapped[float] = mapped_column(nullable=True)
    ranking: Mapped[int] = mapped_column(nullable=True)
    review: Mapped[str] = mapped_column(nullable=True)
    img_url: Mapped[str] = mapped_column(nullable=False)


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    all_movies = db.session.execute(db.select(Movie).order_by(desc(Movie.ranking))).scalars().all()
    return render_template("index.html", movies=all_movies)


@app.route("/edit", methods=['GET', 'POST'])
def edit():
    form = EditForm()
    movie_id = request.args.get("movie_id")
    current_movie = db.get_or_404(Movie, movie_id)
    if form.validate_on_submit():
        current_movie.ranking = request.form["rating"]
        current_movie.review = request.form['review']
        db.session.commit()
        return redirect(url_for('home'))
    return render_template("edit.html", form=form, current_movie=current_movie)


@app.route("/delete")
def delete():
    movie_id = request.args.get("movie_id")
    current_movie = db.get_or_404(Movie, movie_id)
    db.session.delete(current_movie)
    db.session.commit()
    return redirect(url_for('home'))


@app.route("/add", methods=['GET','POST'])
def add():
    form = AddForm()
    if form.validate_on_submit():
        movie_title = form.add.data
        params = {
            "api_key": API_KEY,
            "query": movie_title
        }
        response = requests.get(api_url, params=params)
        response.raise_for_status()
        movie_list = response.json()["results"]
        return render_template("select.html", movie_list=movie_list)
    return render_template("add.html", form=form)


@app.route('/new_card')
def new():
    selected_movie_id = request.args.get("selected_movie_id")
    detail_url = f"https://api.themoviedb.org/3/movie/{selected_movie_id}"
    detail_response = requests.get(detail_url, params={"api_key":API_KEY})
    detail_response.raise_for_status()
    movie_details = detail_response.json()
    print(movie_details)
    new_movie = Movie(title=movie_details["title"], year=movie_details["release_date"],
                      description=movie_details["overview"], rating=movie_details["vote_average"],
                      img_url=f"https://image.tmdb.org/t/p/w500{movie_details['poster_path']}")
    db.session.add(new_movie)
    db.session.commit()
    return redirect(url_for("edit", movie_id=new_movie.id))


if __name__ == '__main__':
    app.run(debug=True)
