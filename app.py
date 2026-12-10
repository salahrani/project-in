import os
import subprocess
import gradio as gr

# التأكد من ترجمة كود C++ تلقائياً عند التشغيل
if not os.path.exists('converter'):
    os.system('g++ converter.cpp -o converter')

# هنا نضع نفس التصميم الاحترافي والـ CSS والمنطق الذي استخدمناه في المفكرة
