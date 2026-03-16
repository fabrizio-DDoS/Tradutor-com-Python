from translate import Translator

translator = (Translator(to_lang="zh"))
with open('filetotranslate.txt', mode  = 'r') as my_page:
    text = my_page.read()
    print(translator.translate(text))