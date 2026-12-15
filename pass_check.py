import re

password = input("أدخل كلمة المرور لفحصها: ")

if len(password) < 8:
    print("❌ ضعيفة: الطول أقل من 8 خانات.")
elif not re.search("[0-9]", password) or not re.search("[@#$%^&*!]", password):
    print("⚠️ متوسطة: أضف أرقاماً ورموزاً خاصة (مثل @ أو #) لتقويتها.")
else:
    print("✅ قوية: كلمة المرور تحقق معايير الأمان الأساسية.")
