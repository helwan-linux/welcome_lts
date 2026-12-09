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

    # --- 1. Distribution Critique Section ---
    critique_group = QGroupBox(_("Distribution Critique"))
    critique_layout = QHBoxLayout()
    
    # القائمة الجديدة التي تحتوي على أنواع النقد بدلاً من النجوم
    type_combo = QComboBox()
    # النص المعروض مترجم، لكن القيمة الأصلية (userData) بتفضل إنجليزي عشان عنوان الإرسال
    for label in ("General Critique", "Feature Request", "Performance Issue", "Bug Report"):
        type_combo.addItem(_(label), label)
    
    critique_layout.addWidget(QLabel(_("Critique Type:")))
    critique_layout.addWidget(type_combo)
    critique_group.setLayout(critique_layout)
    layout.addWidget(critique_group)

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
        feedback_type = type_combo.currentData() or type_combo.currentText()
        comments = comments_text.toPlainText().strip()

        if not comments:
            QMessageBox.warning(parent, _("Empty feedback"), _("Please write something first."))
            return

        # Subject for GitHub and Email
        subject = f"Helwan Linux Critique: {feedback_type}"
        
        if chk_github.isChecked():
            url = f"https://github.com/helwan-linux/helwan-feedback/issues/new?title={quote_plus(subject)}&body={quote_plus(comments)}"
            webbrowser.open(url)

        if chk_email.isChecked():
            webbrowser.open(f"mailto:helwanlinux@gmail.com?subject={quote_plus(subject)}&body={quote_plus(comments)}")

        QMessageBox.information(parent, _("Thank you"), _("Your critique has been sent!"))
        comments_text.clear()

    # زر "إرسال" النهائي
    btn_submit = QPushButton(_("Submit Feedback"))
    btn_submit.clicked.connect(submit_feedback) # ربط الزر بدالة الإرسال
    layout.addWidget(btn_submit)
    
    layout.addStretch(1) # دفع العناصر للأعلى
    return tab
