#!/usr/bin/env python3
# CREATED BY Saeed Badrelden - Helwan Linux Project
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QGroupBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

def helwan_tools(parent, _):
    """
    دالة لإنشاء تبويب الأدوات التشخيصية داخل Helwan Welcome App
    parent: هو الكلاس الأساسي WelcomeApp عشان نستخدم دواله
    _: دالة الترجمة
    """
    # إنشاء الـ Widget الرئيسي للتبويب
    tab = QWidget()
    
    # ستايل هادي يتماشى مع واجهة النظام (بدون ألوان فاقعة)
    tab.setStyleSheet("""
        QGroupBox { 
            border: 1px solid #ccc; 
            border-radius: 5px; 
            margin-top: 15px; 
            padding: 10px; 
            font-weight: bold; 
        }
        QLabel { color: #555; font-size: 12px; }
        QPushButton { 
            padding: 8px; 
            border-radius: 3px; 
            border: 1px solid #999; 
            background-color: #f0f0f0;
            margin-top: 5px;
            font-size: 11px;
        }
        QPushButton:hover { background-color: #e0e0e0; }
    """)

    layout = QVBoxLayout(tab)
    layout.setContentsMargins(20, 20, 20, 20)

    # العنوان الداخلي للتبويب
    header = QLabel(_("Helwan System Diagnostics"))
    header.setFont(QFont("Arial", 14, QFont.Bold))
    header.setAlignment(Qt.AlignCenter)
    header.setStyleSheet("color: #333; margin-bottom: 10px;")
    layout.addWidget(header)

    # --- 1. Momo ---
    momo_group = QGroupBox(_("System Doctor (Momo)"))
    m_layout = QVBoxLayout()
    m_layout.addWidget(QLabel(_("Hardware health and system checkup.")))
    m_btn = QPushButton(_("Run Momo"))
    # بننادي على دالة run_terminal_cmd المعرفة في ملفك الرئيسي (parent)
    m_btn.clicked.connect(lambda: parent.run_terminal_cmd("momo"))
    m_layout.addWidget(m_btn)
    momo_group.setLayout(m_layout)
    layout.addWidget(momo_group)

    # --- 2. Process Manager ---
    pm_group = QGroupBox(_("Process Manager (GUI)"))
    pm_layout = QVBoxLayout()
    pm_layout.addWidget(QLabel(_("Manage CPU affinity, I/O, and network.")))
    pm_btn = QPushButton(_("Launch Manager"))
    pm_btn.clicked.connect(lambda: parent.run_terminal_cmd("hel-process"))
    pm_layout.addWidget(pm_btn)
    pm_group.setLayout(pm_layout)
    layout.addWidget(pm_group)

    # --- 3. Hel-bootfix ---
    trace_group = QGroupBox(_("Performance Tracer (Boot Fixer)"))
    t_layout = QVBoxLayout()
    t_layout.addWidget(QLabel(_("Fix you boot in live ISO")))
    t_btn = QPushButton(_("hel-bootfix"))
    t_btn.clicked.connect(lambda: parent.run_terminal_cmd("hel-bootfix"))
    t_layout.addWidget(t_btn)
    trace_group.setLayout(t_layout)
    layout.addWidget(trace_group)


	 # --- 4. hel-netfix ---
    trace_group = QGroupBox(_("Performance Tracer (Net Fixer)"))
    t_layout = QVBoxLayout()
    t_layout.addWidget(QLabel(_("fix the update and install probleames")))
    t_btn = QPushButton(_("hel-netfix"))
    t_btn.clicked.connect(lambda: parent.run_terminal_cmd("hel-netfix"))
    t_layout.addWidget(t_btn)
    trace_group.setLayout(t_layout)
    layout.addWidget(trace_group)
    
    
     # # --- 5. hel-store ---
    # trace_group = QGroupBox(_("Apps handler (helwan store)"))
    # t_layout = QVBoxLayout()
    # t_layout.addWidget(QLabel(_("install and remove apps in ease.")))
    # t_btn = QPushButton(_("hel-store"))
    # t_btn.clicked.connect(lambda: parent.run_terminal_cmd("hel-store"))
    # t_layout.addWidget(t_btn)
    # trace_group.setLayout(t_layout)
    # layout.addWidget(trace_group)
    
    layout.addStretch(1)
    
    return tab
