
from flask import Flask, render_template, request, redirect
import json
import os

# إنشاء التطبيق باستخدام Flask
app = Flask(__name__, template_folder='templates', static_folder='static')

# الصفحة الرئيسية (تسجيل الدخول)
@app.route('/')
def index():
    return render_template('login.html')

# صفحة لوحة التحكم بعد الدخول
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')
