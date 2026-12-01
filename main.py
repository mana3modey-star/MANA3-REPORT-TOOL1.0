import json
import os
from datetime import datetime
from urllib.parse import quote

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.utils import platform


class Mana3App(App):

    def build(self):
        self.title = "MANA3 REPORT TOOL"

        root = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        root.add_widget(Label(
            text="[b]MANA3 REPORT TOOL[/b]",
            markup=True,
            font_size=25,
            size_hint_y=None,
            height=60
        ))

        self.phone = TextInput(
            hint_text="رقم الهاتف محل البلاغ",
            multiline=False,
            size_hint_y=None,
            height=50
        )

        self.category = Spinner(
            text="اختر نوع المشكلة",
            values=(
                "حساب مخترق",
                "رسائل مزعجة",
                "انتحال شخصية",
                "مشكلة أخرى"
            ),
            size_hint_y=None,
            height=50
        )

        self.details = TextInput(
            hint_text="اكتب تفاصيل البلاغ",
            multiline=True
        )

        root.add_widget(self.phone)
        root.add_widget(self.category)
        root.add_widget(self.details)

        send = Button(
            text="مراجعة وإرسال البلاغ",
            size_hint_y=None,
            height=55
        )
        send.bind(on_press=self.prepare_report)
        root.add_widget(send)

        self.status = Label(
            text="جاهز لتجهيز البلاغات"
        )
        root.add_widget(self.status)

        return root

    def prepare_report(self, instance):

        phone = self.phone.text.strip()
        details = self.details.text.strip()

        if not phone or not details:
            self.status.text = "أكمل البيانات أولا"
            return

        if self.category.text == "اختر نوع المشكلة":
            self.status.text = "اختر نوع المشكلة"
            return

        report = {
            "phone": phone,
            "category": self.category.text,
            "details": details,
            "date": datetime.now().isoformat(),
            "status": "جاهز للمراجعة"
        }

        path = os.path.join(
            self.user_data_dir,
            "reports.json"
        )

        reports = []

        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as file:
                reports = json.load(file)

        reports.append(report)

        with open(path, "w", encoding="utf-8") as file:
            json.dump(
                reports,
                file,
                ensure_ascii=False,
                indent=4
            )

        self.status.text = "تم حفظ البلاغ وتجهيزه"

        self.open_support()

    def open_support(self):

        if platform == "android":
            from jnius import autoclass

            Intent = autoclass("android.content.Intent")
            Uri = autoclass("android.net.Uri")
            PythonActivity = autoclass(
                "org.kivy.android.PythonActivity"
            )

            intent = Intent(
                Intent.ACTION_VIEW,
                Uri.parse("https://www.whatsapp.com/contact/")
            )

            PythonActivity.mActivity.startActivity(intent)

        else:
            import webbrowser
            webbrowser.open(
                "https://www.whatsapp.com/contact/"
            )


if __name__ == "__main__":
    Mana3App().run()
