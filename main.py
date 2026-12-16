from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class YaseenEditorLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=24, spacing=16, **kwargs)
        self.status_label = Label(
            text="YASEEN AI VIDEO EDITOR\nReady on Android",
            halign="center",
            valign="middle",
            font_size="22sp",
        )
        self.add_widget(self.status_label)

        start_btn = Button(
            text="Check Engine",
            size_hint_y=None,
            height=120,
            font_size="18sp",
        )
        start_btn.bind(on_press=self.on_check_engine)
        self.add_widget(start_btn)

    def on_check_engine(self, instance):
        self.status_label.text = "Core modules ready:\nprep, inspect, generate, upload"


class YaseenAIVideoEditorApp(App):
    def build(self):
        return YaseenEditorLayout()


if __name__ == "__main__":
    YaseenAIVideoEditorApp().run()
