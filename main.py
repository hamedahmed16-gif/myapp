from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical')

        self.text = Label(text="Hello Kivy APK")
        btn = Button(text="اضغط هنا للتجربة")

        btn.bind(on_press=self.change_text)

        layout.add_widget(self.text)
        layout.add_widget(btn)

        return layout

    def change_text(self, instance):
        self.text.text = "اشتغل ✔"

MyApp().run()
