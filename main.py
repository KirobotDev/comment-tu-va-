from openai import OpenAI

client = OpenAI(
    api_key="", # ici on mais votre api -> https://api.groq.com
    base_url="https://api.groq.com/openai/v1",
)

vas = input("salut, tu va : ").lower() # .lower() sert a dire qu'on prend en compte les lettre maj & min

# la partie input=[] les instruction ia on etais donnez par chatgpt car je ne sais pas encore comment on fais dans la docs https://groq.com il y a rien.
response = client.responses.create(
    model="llama-3.3-70b-versatile",
    input=[
        {
            "role": "system",
            "content": "Tu es une IA empathique. Tu réponds avec 1 à 2 phrases maximum. Tu es chaleureux et rassurant. Emojis autorisés."
        },
        {
            "role": "user",
            "content": vas
        }
    ],
    max_output_tokens=80
)


if vas == "bien":
    print("Alors si tu va bien moi aussi")
elif vas == "mal":
    print("Alors si tu vas mal, parle-en ❤️")
    print("Tu peux appeler le 3114 (aide psychologique 24h/24, gratuit).")
    print("Ou Fil Santé Jeunes : 0 800 235 236")
else:
    print(response.output_text)
