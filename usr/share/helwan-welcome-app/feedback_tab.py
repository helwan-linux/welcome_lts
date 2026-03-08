# استيراد الأدوات اللازمة لبناء واجهة إدخال البيانات (صناديق نص، أزرار اختيار، قوائم)
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QGroupBox, QTextEdit, QPushButton,
    QLabel, QHBoxLayout, QMessageBox, QComboBox, QCheckBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QGuiApplication
import webbrowser # لفتح المتصفح
from urllib.parse import quote_plus # لتحويل النص لشكل يفهمه الرابط (URL)

# الدالة التي تبني تبويب "الآراء والاقتراحات"
def create_feedback_tab(parent, _):
    tab = QWidget()
    layout = QVBoxLayout(tab)
    layout.setAlignment(Qt.AlignTop)

    # --- 1. قسم تقييم النجوم ---
    rating_group = QGroupBox(_("Rate Helwan Linux Distribution"))
    rating_layout = QHBoxLayout()
    rating_combo = QComboBox()
    # إضافة النجوم كخيارات في القائمة المنسدلة
    rating_combo.addItems(["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"])
    rating_layout.addWidget(QLabel(_("Select rating:")))
    rating_layout.addWidget(rating_combo)
    rating_group.setLayout(rating_layout)
    layout.addWidget(rating_group)

    # --- 2. قسم كتابة التعليقات ---
    comments_group = QGroupBox(_("Suggestions / Comments"))
    comments_layout = QVBoxLayout()
    comments_text = QTextEdit() # صندوق نص كبير للكتابة
    comments_text.setPlaceholderText(_("Tell us your opinion about the system, performance, or any issues you faced......")) # نص توضيحي يختفي عند الكتابة
    comments_layout.addWidget(comments_text)
    comments_group.setLayout(comments_layout)
    layout.addWidget(comments_group)

    # --- 3. خيارات الإرسال (جيت هاب أو إيميل) ---
    send_group = QGroupBox(_("Send Options"))
    send_layout = QHBoxLayout()
    chk_github = QCheckBox(_("GitHub")) # زر اختيار لجيت هاب
    chk_email = QCheckBox(_("Email"))   # زر اختيار للإيميل
    send_layout.addWidget(chk_github)
    send_layout.addWidget(chk_email)
    send_group.setLayout(send_layout)
    layout.addWidget(send_group)

    # الدالة التي تنفذ عملية الإرسال الفعلي
    def submit_feedback():
        rating = rating_combo.currentText() # الحصول على التقييم المختار
        comments = comments_text.toPlainText().strip() # الحصول على النص المكتوب

        # التأكد أن المستخدم كتب شيئاً قبل الإرسال
        if not comments:
            QMessageBox.warning(parent, _("Empty feedback"), _("Please write something first."))
            return

        # إذا اختار المستخدم إرسال عبر جيت هاب
        if chk_github.isChecked():
            # بناء رابط يفتح صفحة "Issue" جديدة في مستودع حلوان مع وضع النص تلقائياً
            url = f"https://github.com/helwan-linux/helwan-feedback/issues/new?title=Feedback&body={quote_plus(comments)}"
            webbrowser.open(url)

        # إذا اختار المستخدم إرسال عبر البريد الإلكتروني
        if chk_email.isChecked():
            # فتح برنامج الإيميل الافتراضي مع تجهيز العنوان والموضوع والنص
            webbrowser.open(f"mailto:helwanlinux@gmail.com?subject=Feedback&body={quote_plus(comments)}")

        # إظهار رسالة شكر للمستخدم وتفريغ صندوق النص
        QMessageBox.information(parent, _("Thank you"), _("Feedback sent!"))
        comments_text.clear()

    # زر "إرسال" النهائي
    btn_submit = QPushButton(_("Submit Feedback"))
    btn_submit.clicked.connect(submit_feedback) # ربط الزر بدالة الإرسال
    layout.addWidget(btn_submit)
    
    layout.addStretch(1) # دفع العناصر للأعلى
    return tab
