#system_utils.py

import os
import subprocess
import platform

def is_live_system():
    """
    يكشف بدقة أكبر لو النظام Live ISO أو مثبت.
    طريقة مشابهة لتوزيعات مثل EndeavourOS و Garuda.
    """
    # المسار الأكثر موثوقية لتوزيعات Arch-based
    archiso_path = "/run/archiso"
    
    # إضافة تحقق من /proc/cmdline يمكن أن يظهر كلمة "archiso"
    try:
        with open("/proc/cmdline", "r") as f:
            cmdline = f.read()
    except Exception:
        cmdline = ""

    # Live إذا وجدنا مسار archiso أو كلمة archiso في cmdline
    return os.path.exists(archiso_path) or "archiso" in cmdline

def run_on_live_only(func):
    """
    Decorator لتشغيل دالة فقط إذا كان النظام Live ISO
    """
    def wrapper(*args, **kwargs):
        if is_live_system():
            return func(*args, **kwargs)
        return None
    return wrapper
