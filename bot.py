import os
import random
import unicodedata
import discord
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")

INTENTS = discord.Intents.default()
INTENTS.guilds = True
INTENTS.message_content = True

client = discord.Client(intents=INTENTS)

def normalize_name(text):
    text = unicodedata.normalize('NFKD', text)
    return ''.join(ch for ch in text.lower() if ch.isalnum())

IMAGE_URL = "https://upload.wikimedia.org/wikipedia/commons/thumb/5/59/Christianity_symbol.svg/1200px-Christianity_symbol.svg.png"

# Each saint dictionary can include an "image" field with a public image URL.
# To use your own image for a saint, replace the "image" value below with your URL.
# Example: "image": "https://example.com/your-image.jpg"
SAINTS = [
    {
        "name": "Francis of Assisi",
        "feast_day": "October 4",
        "description": "Known for his love of nature, poverty, and care for the poor, Saint Francis is a beloved model of humility and service.",
        "patronage": "Animals, ecology, merchants",
        "link": "https://en.wikipedia.org/wiki/Francis_of_Assisi",
        "birth_year": "1181",
        "death_year": "1226",
        "fact": "He preached to birds and created the first Nativity scene.",
        "image": "https://www.museothyssen.org/sites/default/files/styles/16x9_social_share/public/imagen/2023-10/PIRRI%2C%20Antonio_San%20Francisco%20recibiendo%20los%20estigmas_322%20%281977.24%29_1.jpg?h=25ba5fca"
    },
    {
        "name": "Teresa of Ávila",
        "feast_day": "October 15",
        "description": "A Spanish mystic and reformer, Saint Teresa wrote deeply about prayer and spiritual growth.",
        "patronage": "Headaches, Spain, writers",
        "link": "https://en.wikipedia.org/wiki/Teresa_of_Ávila",
        "birth_year": "1515",
        "death_year": "1582",
        "fact": "She reformed the Carmelite order and wrote the spiritual classic 'The Interior Castle'.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/2/20/Santa_Teresa_de_Jes%C3%BAs_%28Museo_del_Prado%29.jpg"
    },
    {
        "name": "Catherine of Siena",
        "feast_day": "April 29",
        "description": "Saint Catherine was a Dominican mystic and doctor of the Church who encouraged peace and justice.",
        "patronage": "Europe, nurses, Italy",
        "link": "https://en.wikipedia.org/wiki/Catherine_of_Siena",
        "birth_year": "1347",
        "death_year": "1380",
        "fact": "She helped negotiate peace in Italy and was declared a Doctor of the Church.",
        "image": "https://d3d00swyhr67nd.cloudfront.net/w1200h1200/collection/GMI/TORO/GMI_TORO_1233-001.jpg"
    },
    {
        "name": "Joan of Arc",
        "feast_day": "May 30",
        "description": "A courageous young woman who helped France in the Hundred Years' War and remained steadfast in her faith.",
        "patronage": "France, soldiers, captives",
        "link": "https://en.wikipedia.org/wiki/Joan_of_Arc",
        "birth_year": "1412",
        "death_year": "1431",
        "fact": "She claimed to hear saints' voices and led French troops to several victories.",
        "image": "https://www.dailyartmagazine.com/wp-content/uploads/2021/10/tumblr_m2h2wvYhJl1rq5o2oo1_1280.jpg"
    },
    {
        "name": "Peter",
        "feast_day": "June 29",
        "description": "One of Jesus' apostles and the first pope, Saint Peter is remembered for his leadership and courage.",
        "patronage": "Fishermen, Rome, popes",
        "link": "https://en.wikipedia.org/wiki/Peter",
        "birth_year": "c. AD 1",
        "death_year": "c. AD 64",
        "fact": "Jesus called him the rock on which he would build his Church.",
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTCcR3gBVEvNBIhp_iRr8SHp-ChGIuJKyz1dFo-kbChYptwYB-Zg-doXz_u&s=10"
    },
    {
        "name": "Mary Magdalene",
        "feast_day": "July 22",
        "description": "A devoted follower of Christ who witnessed the resurrection and became a symbol of repentance and hope.",
        "patronage": "Penitents, converts, pilgrims",
        "link": "https://en.wikipedia.org/wiki/Mary_Magdalene",
        "birth_year": "1st century",
        "death_year": "1st century",
        "fact": "She was the first person to see the risen Christ and announce it to the apostles.",
        "image": "https://magdalenepublishing.org/wp-content/uploads/2014/05/MaryMagdaleneintheCave-1868-by-Hugues-Merle1.jpg"
    },
    {
        "name": "Theotokos",
        "feast_day": "January 1",
        "description": "The title Theotokos honors Mary as Mother of God, the Blessed Virgin who bore Jesus Christ.",
        "patronage": "The Church, mothers, families",
        "link": "https://www.vatican.va/content/catechism/en/part_one/section_two/chapter_three/article_9/paragraph_6_mary_-_mother_of_christ,_mother_of_the_church.html",
        "birth_year": "c. 20 BC",
        "assumption": "Assumed into heaven",
        "fact": "Theotokos is a Greek title meaning 'God-bearer' and is central to the Church's doctrine of Mary.",
        "image": "https://www.arthistoryproject.com/site/assets/files/28867/diego_velazquez-coronation_of_the_virgin-1636-trivium-art-history-1.webp"
    },
    {
        "name": "Jesus",
        "feast_day": "December 25",
        "description": "Jesus Christ is the true God and true man, eternal Son of God, Savior and Redeemer, born of the Virgin Mary. He died and resurrected in AD 33, then ascended into heaven.",
        "patronage": "All humanity, peace, redemption",
        "link": "https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_con_cfaith_doc_20000806_dominus-iesus_en.html",
        "birth_year": "c. 4 BC",
        "death_year": "c. AD 33",
        "ascension": "Ascended into heaven",
        "fact": "Jesus' life, death, resurrection, and ascension are the heart of the Catholic faith.",
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTrwREiFLFhDFA7B9jKEfi8PRL3j4DyPAm9wVcCCLopHg&s=10"
    },
    {
        "name": "Patrick",
        "feast_day": "March 17",
        "description": "The patron saint of Ireland, Saint Patrick is celebrated for bringing Christianity to the island.",
        "patronage": "Ireland, engineers, travelers",
        "link": "https://en.wikipedia.org/wiki/Patrick_of_Ireland",
        "birth_year": "c. 385",
        "death_year": "c. 461",
        "fact": "Legend says he used the shamrock to explain the Trinity.",
        "image": "https://onlinecollection.hughlane.ie/internal/media/dispatcher/19670/full"
    },
    {
        "name": "Benedict",
        "feast_day": "July 11",
        "description": "Saint Benedict founded a monastic rule that shaped Christian life and learning for centuries.",
        "patronage": "Europe, students, monks",
        "link": "https://en.wikipedia.org/wiki/Benedict_of_Nursia",
        "birth_year": "c. 480",
        "death_year": "c. 547",
        "fact": "His Rule became the foundation for Western monastic life.",
        "image": "https://images.fineartamerica.com/images/artworkimages/mediumlarge/2/saint-benedict-destroying-idols-before-1662-oil-on-canvas-fray-juan-andres-rizi-juan-andres-rizi.jpg",
    },
    {
        "name": "Thomas Aquinas",
        "feast_day": "January 28",
        "description": "A Dominican friar and theologian whose work shaped Catholic doctrine and philosophy, especially in theology and ethics.",
        "patronage": "Students, universities, philosophers",
        "link": "https://en.wikipedia.org/wiki/Thomas_Aquinas",
        "birth_year": "1225",
        "death_year": "1274",
        "fact": "He wrote the 'Summa Theologica', one of the most influential works in Western theology.",
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRNH4xz0EfEJ7kUnpaaZHqVO_XR26RKaKnP8ZVm2_BTQQ&s=10"
    },
    {
        "name": "Augustine of Hippo",
        "feast_day": "August 28",
        "description": "A bishop, theologian, and Doctor of the Church whose writings on grace and the church shaped Western Christianity.",
        "patronage": "Theologians, philosophers, brewers",
        "link": "https://en.wikipedia.org/wiki/Augustine_of_Hippo",
        "birth_year": "354",
        "death_year": "430",
        "fact": "His book 'Confessions' is one of the earliest autobiographies in Western literature.",
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ4bUaf1dWu3gtwfKZobRRvxJvpoWrwjlvsSc1cuodLdw&s=10"
    },
    {
        "name": "Thérèse of Lisieux",
        "feast_day": "October 1",
        "description": "Known as the Little Flower, Saint Thérèse taught that simple love and trust in God can be powerful.",
        "patronage": "Missionaries, florists, France",
        "link": "https://en.wikipedia.org/wiki/Th%C3%A9r%C3%A8se_of_Lisieux",
        "birth_year": "1873",
        "death_year": "1897",
        "fact": "She taught the 'Little Way' of holiness through small acts done with love.",
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRXc9o1BsCizxnz4K5KILR8alprilsM5qQbZXF04Gm2NbdZU9z1yDGsA1SW&s=10"
    },
    {
        "name": "Joseph",
        "feast_day": "March 19",
        "description": "The foster father of Jesus, Saint Joseph is a model of quiet strength, obedience, and protection.",
        "patronage": "Workers, fathers, carpenters",
        "link": "https://en.wikipedia.org/wiki/Joseph",
        "birth_year": "1st century BC",
        "death_year": "1st century AD",
        "fact": "He is the patron saint of workers and a trusted protector of the Holy Family.",
        "image": "https://images.fineartamerica.com/images/artworkimages/mediumlarge/1/2-the-dream-of-saint-joseph-philippe-de-champaigne.jpg"
    }
]

def build_lookup():
    lookup = {}
    for saint in SAINTS:
        name_key = normalize_name(saint["name"])
        lookup[name_key] = saint

        without_saint = name_key.replace("saint", "")
        if without_saint:
            lookup[without_saint] = saint

        parts = name_key.replace("saint", "").split()
        for part in parts:
            if part:
                lookup[part] = saint

        alias = name_key.replace("of", "")
        alias = alias.replace("the", "")
        alias = ''.join(alias.split())
        if alias != name_key:
            lookup[alias] = saint

    return lookup

SAINT_LOOKUP = build_lookup()
SAINT_LOOKUP["mary"] = next(saint for saint in SAINTS if saint["name"] == "Theotokos")

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
 
@client.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    content = message.content.strip()
    content_lower = content.lower()
    if not content_lower.startswith("!"):
        return

    if content_lower == "!saint" or content_lower == "!st":
        query = ""
    elif content_lower.startswith("!saint"):
        query = content[6:].strip()
    elif content_lower.startswith("!st"):
        query = content[3:].strip()
    else:
        query = content[1:].strip()

    normalized = normalize_name(query)

    saint = None
    if normalized:
        saint = SAINT_LOOKUP.get(normalized)

    if normalized == "help":
        names = ", ".join(saint["name"] for saint in SAINTS)
        help_embed = discord.Embed(
            title="SaintBot Help",
            description="Use `!Saint` or `!St` for a random saint, or `!Saint<Name>` / `!St<Name>` for a lookup.",
            color=0xC9A227,
        )
        help_embed.add_field(name="Available saints", value=names, inline=False)
        help_embed.add_field(name="Examples", value="`!SaintPeter`, `!StTheresa`, `!Theotokos`, `!StMary`, `!StThomasAquinas`, `!StAugustineOfHippo`", inline=False)
        help_embed.add_field(name="Shortcut", value="Use `!St` instead of `!Saint`.", inline=False)
        help_embed.set_footer(text="SaintBot • Help")
        await message.channel.send(embed=help_embed)
        return

    if saint is None:
        choices = [s for s in SAINTS if s.get('name') != "Jesus"]
        if not choices:
            # fallback if dataset unexpectedly contains only Jesus
            choices = SAINTS
        saint = random.choice(choices)
        footer_text = "SaintBot • Random Catholic saint"
    else:
        footer_text = "SaintBot • Specific saint lookup"

    title_text = saint['name']
    if saint['name'] not in {"Jesus", "Theotokos"}:
        title_text = f"Saint {saint['name']}"

    embed = discord.Embed(
        title=title_text,
        description=saint['description'],
        color=0xC9A227,
    )
    image_url = saint.get("image", IMAGE_URL)

    # If `image` is a local filesystem path, send it as an attachment so Discord can display it.
    is_local_image = False
    if image_url and not image_url.lower().startswith("http"):
        try:
            is_local_image = os.path.exists(image_url)
        except Exception:
            is_local_image = False

    if is_local_image:
        filename = os.path.basename(image_url)
        embed.set_thumbnail(url=f"attachment://{filename}")
        embed.set_image(url=f"attachment://{filename}")
    else:
        embed.set_thumbnail(url=image_url)
        embed.set_image(url=image_url)

    if saint['name'] != "Jesus":
        embed.add_field(name="Feast Day", value=saint['feast_day'], inline=True)
        embed.add_field(name="Patronage", value=saint['patronage'], inline=True)

    birth_year = saint.get("birth_year")
    death_year = saint.get("death_year")
    assumption = saint.get("assumption")
    if birth_year and death_year:
        embed.add_field(name="Birth/Death", value=f"{birth_year} – {death_year}", inline=False)
    elif birth_year and assumption:
        embed.add_field(name="Birth/Assumption", value=f"{birth_year} – {assumption}", inline=False)
    elif assumption:
        embed.add_field(name="Assumption", value=assumption, inline=False)

    fact = saint.get("fact")
    if fact:
        embed.add_field(name="Fun Fact", value=fact, inline=False)

    embed.add_field(name="More Info", value=saint['link'], inline=False)
    embed.set_footer(text=footer_text)

    # Send the embed. If image was a local file, attach the file so the embed can reference it.
    if is_local_image:
        await message.channel.send(file=discord.File(image_url), embed=embed)
    else:
        await message.channel.send(embed=embed)

if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("Missing DISCORD_TOKEN in your environment variables.")
    client.run(TOKEN)
