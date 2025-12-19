import os
import qrcode
from flask import Flask, render_template, request, redirect, url_for
from database import db
from models import User, Card
from forms import NameCardForm
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-key-123')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///local.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create tables and folders on startup
with app.app_context():
    db.create_all()
    if not os.path.exists('static/qrcodes'):
        os.makedirs('static/qrcodes')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/create-card', methods=['GET', 'POST'])
def create_card():
    form = NameCardForm()
    if form.validate_on_submit():
        new_card = Card(
            full_name=form.full_name.data,
            job_title=form.job_title.data,
            company=form.company.data,
            department=form.department.data,
            phone=form.phone.data,
            email=form.email.data,
            website=form.website.data,
            location=form.location.data,
            bio=form.bio.data,
            linkedin=form.linkedin.data,
            twitter=form.twitter.data,
            github=form.github.data,
            instagram=form.instagram.data
        )
        db.session.add(new_card)
        db.session.commit()

        # QR generation
        view_url = request.host_url + f"view-card/{new_card.card_id}"
        qr = qrcode.make(view_url)
        file_name = f"{new_card.card_id}.png"
        file_path = os.path.join('static/qrcodes', file_name)
        qr.save(file_path)

        new_card.qr_image_path = f"qrcodes/{file_name}"
        db.session.commit()

        return redirect(url_for('view_card', card_id=new_card.card_id))
    
    return render_template('create-card.html', form=form)

@app.route('/view-card/<card_id>')
def view_card(card_id):
    card = Card.query.get_or_404(card_id)
    # This must match the variable name in your view_card.html
    qr_code_url = url_for('static', filename=card.qr_image_path)
    return render_template('view_card.html', card=card, qr_code_url=qr_code_url)

@app.route('/scanner')
def scanner():
    return render_template('scanner.html')

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)