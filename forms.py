from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Optional, URL

class NameCardForm(FlaskForm):
    full_name = StringField('Full Name', validators=[DataRequired()])
    job_title = StringField('Job Title')
    company = StringField('Company')
    department = StringField('Department')
    
    email = StringField('Email', validators=[Optional(), Email()])
    phone = StringField('Phone Number')
    website = StringField('Website', validators=[Optional(), URL()])
    location = StringField('Location')
    
    linkedin = StringField('LinkedIn')
    twitter = StringField('Twitter')
    github = StringField('GitHub')
    instagram = StringField('Instagram')
    
    bio = TextAreaField('Bio')
    submit = SubmitField('Generate Card & QR Code')