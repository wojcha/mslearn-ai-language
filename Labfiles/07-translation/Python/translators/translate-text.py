from dotenv import load_dotenv
import os

# import namespaces
from azure.identity import DefaultAzureCredential
from azure.ai.translation.text import *
from azure.ai.translation.text.models import InputTextItem



def main():
    try:
        # Clear the console 
        os.system('cls' if os.name == 'nt' else 'clear')

        # Get Configuration Settings
        load_dotenv()
        foundry_endpoint = os.getenv('FOUNDRY_ENDPOINT1')
        print("Using endpoint: {}".format(foundry_endpoint))

        # Create client using endpoint and credential
        credential = DefaultAzureCredential()
        client = TextTranslationClient(credential=credential, endpoint=foundry_endpoint)
        


        ## Choose target language
        languageResponse = client.get_supported_languages(scope="translation")
        print("{} languages are supported for translation.".format(len(languageResponse.translation)))
        print("Enter a target language code for translation (e.g. 'en' for English, 'fr' for French, etc.)")
        targetLanguage = "xx"
        supportedLanguage = False
        while supportedLanguage == False:
            targetLanguage = input()
            if targetLanguage in languageResponse.translation.keys():
                supportedLanguage = True
            else:
                print("{} is not a supported language. Please enter a supported language code.".format(targetLanguage))



        # Translate text
        inputText = ""
        while inputText.lower() != "quit":
            inputText = input("Enter text to translate (or 'quit' to exit): ")
            if inputText != "quit":
                input_text_elements = [InputTextItem(text=inputText)]
                translationResponse = client.translate(body=input_text_elements, to_language=[targetLanguage])
                translation = translationResponse[0] if translationResponse else None
                if translation:
                    sourceLanguage = translation.detected_language
                    for translated_text in translation.translations:
                        print(f"'{inputText}' was translated from {sourceLanguage} to {translated_text.to} as '{translated_text.text}'.")



    except Exception as ex:
        print(ex)


if __name__ == "__main__":
    main()