import asyncio
import edge_tts
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.audio import SoundLoader

class HonTruyenApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.text_input = TextInput(
            hint_text='Dán chương truyện vào đây...',
            size_hint=(1, 0.8),
            font_size='18sp'
        )
        btn = Button(
            text='CẤT TIẾNG HỒN TRUYỆN (VIP)',
            size_hint=(1, 0.2),
            background_color=(0, 0.6, 0, 1),
            font_size='20sp'
        )
        btn.bind(on_press=self.start_reading)
        layout.add_widget(self.text_input)
        layout.add_widget(btn)
        return layout

    def start_reading(self, instance):
        text = self.text_input.text
        if text.strip():
            asyncio.run(self.speak(text))

    async def speak(self, text):
        communicate = edge_tts.Communicate(text, "vi-VN-HoaiMyNeural", rate="-10%", pitch="-5Hz")
        await communicate.save("output.mp3")
        sound = SoundLoader.load("output.mp3")
        if sound:
            sound.play()

if __name__ == '__main__':
    HonTruyenApp().run()

