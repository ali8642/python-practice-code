from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.gridlayout import GridLayout
import numpy as np

class CalculatorApp(App):
    def build(self):
        self.operators = ['+', '-', '*', '/']
        self.last_was_operator = None
        self.last_button = None

        layout = BoxLayout(orientation='vertical')

        self.text_input = TextInput(font_size=32, multiline=False, readonly=True, halign='right', padding=[10, 10])

        button_layout = GridLayout(cols=4, spacing=3)

        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]

        for button_text in buttons:
            button = Button(text=button_text, on_press=self.on_button_press)
            button_layout.add_widget(button)

        layout.add_widget(self.text_input)
        layout.add_widget(button_layout)

        return layout

    def on_button_press(self, instance):
        current_text = self.text_input.text
        button_text = instance.text

        if button_text == 'C':
            self.text_input.text = ''
            self.last_was_operator = None
        elif button_text == '=':
            try:
                result = str(eval(current_text))
                self.text_input.text = result
            except Exception as e:
                self.text_input.text = 'Error'
        elif button_text in self.operators:
            if self.last_was_operator:
                # Replace the last operator with the current one
                current_text = current_text[:-1] + button_text
            else:
                self.last_was_operator = True
                current_text += button_text
        else:
            if self.last_button == '=':
                # Start a new calculation after pressing '='
                self.text_input.text = ''
            self.last_was_operator = False
            current_text += button_text

        self.text_input.text = current_text
        self.last_button = button_text

if __name__ == '__main__':
    CalculatorApp().run()
