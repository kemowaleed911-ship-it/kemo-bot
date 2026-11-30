from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import random

TOKEN = open("token.txt").read().strip()

NOKAT = ["واحد محشش راح للدكتور قاله عيني بتوجعني لما اشرب قهوة قاله شيل المعلقة 😂","مرة واحد غبي فتح التكييف في الشارع عشان يبرد على الناس 😂","واحد نام 12 ساعة قاله صاحبه يا بختك قاله لا كنت في الشغل 😂","مرة فرخة راحت الصيدلية قالت عايزة بيض مسلوق 😂","واحد اشترى لمبة قاله البياع كام وات قاله عايزها تنور 😂","مرة واحد اتجوز واحدة اسمها نعمة بقى يقول الحمدلله على النعمة 😂","واحد بيقول لمراته انتي احلى من القمر قالتله وانت احلى من الشمس قالها خلاص هنطلق عشان مش هنعيش في الفضاء 😂","مرة مدرس قال للطالب اكتب 10 جمل فيها كلمة جميل قال حاضر جميل جميل جميل 😂","واحد دخل الامتحان كتب اسمه وطلع قاله المراقب فين الاجابة قاله الاسم كفاية انا مشهور 😂","مرة واحد راح يخطب قالوله بتشتغل ايه قال بشتغل على نفسي 😂"]
AZKAR = ["سبحان الله وبحمده سبحان الله العظيم","استغفر الله العظيم واتوب اليه","اللهم صل وسلم على نبينا محمد","لا حول ولا قوة الا بالله","الحمد لله على كل حال","لا اله الا انت سبحانك اني كنت من الظالمين","اللهم انك عفو تحب العفو فاعف عنا","سبحان الله والحمد لله ولا اله الا الله والله اكبر"]
QURAN = ["ألا بذكر الله تطمئن القلوب","إن مع العسر يسرا","واصبر لحكم ربك فإنك بأعيننا","وقل رب زدني علما","إن الله مع الصابرين","فاذكروني اذكركم"]
HEKAM = ["اللي يصبر ينول","خير الكلام ما قل ودل","الصاحب ساحب","اتعب دلوقتي ترتاح بعدين","اللي ملوش كبير يشتريله كبير","الفلوس بتروح وتيجي بس السمعة بتفضل","متحكمش على حد من شكله","النجاح مش صدفة"]
ADVICE = ["اشرب مية كتير النهاردة 💧","نام بدري النهاردة واصحى فايق","متقارنش نفسك بحد، قارن نفسك بنفسك امبارح","اعمل حاجة واحدة النهاردة تقربك من حلمك","كلم حد بتحبه النهاردة وقوله انك بتحبه ❤️","سيب الموبايل ساعة واقعد مع اهلك","اتعلم حاجة جديدة النهاردة حتى لو 10 دقايق","بطل تفكير زيادة، اللي مكتوبلك هيجيلك"]
MOTIVATION = ["انت تقدر، انت بس مش مصدق نفسك 💪","كل الناجحين بدأوا من الصفر زيك","الفشل مش نهاية، الفشل درس","متبطلش، انت قربت اوي","انت اقوى من اي ظرف","اللي بيكمل هو اللي بيكسب مش اللي بيبدأ"]
FACTS = ["تعرف ان قلب الحوت قد عربية؟ 🐳","تعرف ان النحل بينام 5 ساعات بس؟","تعرف ان مصر فيها 7 واحات؟","تعرف ان مخك فيه 86 مليار خلية؟","تعرف ان اول موبايل اتعمل سنة 1973؟"]
LOVE = ["انت الحب كله ❤️","يا بخت اللي انت بتحبه","انت اللي منور الدنيا دي كلها","لو الحب جريمة انا مجرم 😂❤️"]

async def start(u,c):
    name = u.effective_user.first_name
    await u.message.reply_text(f"اهلا يا {name} ❤️ انا بوت كيم - بوت الكل\n\n/nukta نكتة\n/zekr ذكر\n/quran قران\n/hekma حكمة\n/nasiha نصيحة\n/tahfeez تحفيز\n/fact معلومة\n/love حب\n/salah صلاة\n/dahab دهب\n/dollar دولار\n/game لعبة\n/quiz مسابقة\n/sora 5 صور\n/cats صور قطط\n/cars صور عربيات\n/help كل الاوامر")

async def nukta(u,c): await u.message.reply_text(random.choice(NOKAT))
async def zekr(u,c): await u.message.reply_text(f"🤲 {random.choice(AZKAR)}")
async def quran(u,c): await u.message.reply_text(f"📖 {random.choice(QURAN)}")
async def hekma(u,c): await u.message.reply_text(f"💡 {random.choice(HEKAM)}")
async def nasiha(u,c): await u.message.reply_text(f"✅ نصيحتي ليك: {random.choice(ADVICE)}")
async def tahfeez(u,c): await u.message.reply_text(f"🔥 {random.choice(MOTIVATION)}")
async def fact(u,c): await u.message.reply_text(f"🧠 {random.choice(FACTS)}")
async def love(u,c): await u.message.reply_text(random.choice(LOVE))
async def salah(u,c): await u.message.reply_text("🕌 العاشر من رمضان:\nالفجر 5:05 - الظهر 11:55 - العصر 3:05 - المغرب 5:30 - العشاء 6:50")
async def dahab(u,c): await u.message.reply_text("💰 الدهب: عيار 21 = 3850 | عيار 18 = 3300 | الجنيه الدهب 30800")
async def dollar(u,c): await u.message.reply_text("💵 الدولار: البنك 48.50 | السوق 49.20")
async def game(u,c):
    n=random.randint(1,10); c.user_data['num']=n
    await u.message.reply_text("🎮 خمن رقم من 1 لـ 10!")
async def quiz(u,c):
    q,a = random.choice([("عاصمة مصر؟","القاهرة"),("اكبر كوكب؟","المشتري"),("كام لون علم مصر؟","3")]); c.user_data['quiz_ans']=a
    await u.message.reply_text(f"🧠 {q}")
async def sora(u,c):
    await u.message.reply_text("📸 استنى ببعتلك 5 صور جامدة...")
    for i in range(5):
        await u.message.reply_photo(photo=f"https://picsum.photos/seed/kim{i+random.randint(1,1000)}/600", caption=f"صورة رقم {i+1} ليك يا صاحبي ❤️")
async def cats(u,c):
    await u.message.reply_text("🐱 استنى ببعتلك قطط...")
    for i in range(3):
        await u.message.reply_photo(photo=f"https://cataas.com/cat?{random.randint(1,10000)}", caption="قطة ليك 😂❤️")
async def cars(u,c):
    await u.message.reply_text("🚗 استنى ببعتلك عربيات...")
    for i in range(3):
        await u.message.reply_photo(photo=f"https://picsum.photos/seed/car{i+random.randint(1,10000)}/600", caption="عربية جامدة 😎")

async def help_cmd(u,c): await u.message.reply_text("كل الاوامر:\n/start البداية\n/nukta نكتة\n/zekr ذكر\n/quran قران\n/hekma حكمة\n/nasiha نصيحة\n/tahfeez تحفيز\n/fact معلومة\n/love حب\n/salah صلاة\n/dahab دهب\n/dollar دولار\n/game لعبة\n/quiz مسابقة\n/sora 5 صور\n/cats صور قطط\n/cars صور عربيات")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if 'quiz_ans' in context.user_data:
        if text.lower() == context.user_data['quiz_ans'].lower():
            await update.message.reply_text("صح يا وحش! 🎉 /quiz تاني؟"); del context.user_data['quiz_ans']
        else: await update.message.reply_text("غلط حاول تاني 😅")
        return
    if 'num' in context.user_data and text.isdigit():
        n=int(text); t=context.user_data['num']
        if n==t: await update.message.reply_text("كسبت! 🎉"); del context.user_data['num']
        elif n<t: await update.message.reply_text("اعلى 👆")
        else: await update.message.reply_text("اقل 👇")
        return
    low=text.lower()
    replies = {
        "ازيك": ["الحمدلله يا صاحبي وانت؟ ❤️","تمام يا وحش وانت عامل ايه؟","انا بخير طول ما انت بخير ❤️"],
        "سلام": ["وعليكم السلام يا غالي ❤️","اهلا اهلا بالغالي"],
        "بحبك": ["وانا بموت فيك ❤️","وانت حبيبي والله ❤️","يا بختي بيك ❤️"],
        "شكرا": ["العفو يا غالي ❤️","انا في خدمتك دايما","حبيبي ده واجبي ❤️"],
        "زهقان": ["زهقان ليه؟ اكتب /nukta هضحكك 😂","تعال نلعب /game","اكتب /tahfeez هفوقك 🔥"],
        "جوعان": ["روح كل يا صاحبي 😂","اطلب اكل بسرعة قبل ما تموت 😂"],
        "تعبان": ["ريح شوية يا صاحبي واشرب مية","الف سلامة عليك ❤️ اكتب /zekr"],
    }
    for key, vals in replies.items():
        if key in low:
            await update.message.reply_text(random.choice(vals)); return
    await update.message.reply_text(random.choice(["فهمتك يا صاحبي ❤️ اكتب /help","حلو الكلام ده 😂 اكتب /nukta","انا معاك، اكتب /help وشوف كل حاجة","عاش يا وحش ❤️ اكتب /tahfeez"]))

app = ApplicationBuilder().token(TOKEN).build()
for cmd,fn in [("start",start),("nukta",nukta),("zekr",zekr),("quran",quran),("hekma",hekma),("nasiha",nasiha),("tahfeez",tahfeez),("fact",fact),("love",love),("salah",salah),("dahab",dahab),("dollar",dollar),("game",game),("quiz",quiz),("sora",sora),("cats",cats),("cars",cars),("help",help_cmd)]:
    app.add_handler(CommandHandler(cmd,fn))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
print("Bot is running - Mega Plus")
app.run_polling()