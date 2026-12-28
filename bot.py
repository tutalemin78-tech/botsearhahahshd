# pip install aiogram telethon
# Запуск: python bot.py
import asyncio
import random
import re

import aiohttp
from telethon import TelegramClient, errors, functions
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message, InlineKeyboardButton as Btn, InlineKeyboardMarkup as Kb

TOKEN = "9294345644:AAE2ozX-bd5C4ntImKAWWITUxxsmRfRb6oY"
OWNER_ID = 7383168722
API_ID = 0       # взять на https://my.telegram.org -> API development tools
API_HASH = ""    # там же
WANT = 5         # сколько свободных искать
BATCH = 8        # сколько юзов одновременно отсеивать через t.me
API_DELAY = 2.0  # пауза между точными проверками, меньше не ставь: лимиты Telegram

WORDS = """
vexlorn morvane ghastly nocturn duskborn grivell zavriel kryvane sombrex raventh voidmere drayven skelter velmora
noxwell grimvex ashborne virello drevant malvory gloamish nyxvale corvane wraiths dreaden vexmoor hollowe sableon
grimlow vortane blvckout nervosa cravenn mourned sickboy deadzone lostwave greyveil lowborn darkroom coldcase
withered fadedout ghosted grimside voidwalk blackice slowburn dimlight sadworld roughcut outcast miseryx scarred
lonerboy ashfall dirtwave gloomy unfound forsaken grimace sorrowx deadbolt warborn numbness coldwave graveboy
vileborn noctvale duskfall vexshade mournful grimveil ravager hazeform voidling darkened greyborn lostsoul
bleakest dreadful sickmode lowkeyed unspoken nightowl dirtbag slowfade ghostly blackout deadrose noxious shiverx
wretched unloved frostbit vandalx lurkmore morgue morguex mortal morbid morvex morrow mourn noctis noctra noctyx
nyxian nyxora nyxen vanta ravyn raven dread drear dregg draven dray drift driftx drifter drippy dusk dusky dusken
duskor duskyn dusked gloom gloam gloomer gloamy glooms grim grimy grimer grimor grimix grimo grimly grimm grimme
ghoul ghouly ghoulex ghost ghostx ghosta ghosti ghostr hollow hollowx hollown hollis hollor hollux sable sablix
sabler sablon sablum sablux sorrow sorrel slum slummy slumer slumor slumix slumon slumly slumex slumby slumv
void voided voider voidix voiden voidor voidly voidum voidex voidyn numb number numbed numbly numbor numbix
numbex numbyn numbra faded fader fadeout fading fadely fadex fadyn fadrix fadeon fayden ash ashen ashley ashborn
ashford ashvale ashvex ashlyn ashwin grave graver graven gravix gravyn gravon gravex gravell gravem gravey slate
slater slatix slatyn slavex slavik slavon slavem slayen slayor sick sicker sickly sickvex sickwave scar scarix
scaryn scaron scarvex scarven scarlet scars wraith wraithx wraiven wraitor wraithy wraivex wraivyn lurk lurker
lurking lurkin lurix lurian vile viler vilest vilex vilen vilor vilyn virex virel viren savage savix savren
savorn savryn savven savell savion savora savrax mire mired mirex miren miror miryn kaivon raevyn zayro kairo
vaylen drovik sairen rovane kavell zaiven maevor ryven dravon sovair kaizen vayro lorven zayven kryden ravell
daziel sairon vexley kaviro rovaine zaviel maiven drevon kaevor sylven ruxley zorian kavren dazlow sorell ravion
veyron lorain kaelor zaylen mavrik drevyn sorven vireon kairen roven zavren maelor dravis sylor vayden kavion
raelor zeyro drovyn velrik kaevyn ravero zavion mavren dazven sovren krylo vayron raevor zayric drelow sylair
morvyn vexaro kaivor rovael zavero drevell sairvo mavelo kryven vayric raevon lorvik zeyven drovell soviel ravik
maevyn zairon dazric kavelo vaylore rovenn dravell kaivex dirtrose wasteboy lostveil grimwave soulburn lowmour
rotted sickroom dustborn nightrot sadvice voidborn sourmood wornskin slowdeath soulvoid lowgrave ashworld badomen
sickmind warcry deadstar dustclub grimlove sourface greyarea wasteful voidline dreadboy souljunk dirtlife warpath
deadend coldroom sickmade darkside wornout dustveil nightkid greyzone soulrot deadluv warbaby lostboy sourboy
lowlife ashtray voidclub sickluv darkwave warzone deadbeat soulless losttime coldskin dustyboy sadangel voidtalk
deadeyes lowkeyy sickdays warlock ashmouth dreaded flacko skeezy thraxx kashout drayco dazey krowley grimmy
shiest rueclout blayze sickoza vexxed drowzy murkky saintrvn cruely lazlow koldcase ghxstly rottwave grimclub
mourner yungbane kashkari dazemore blvdfame vandalou grimshaw hexboy squalid unperson dismayed misprint straydog
malaise sordid pariah grifter wayward morose scuffed deviant vagrant obscura muzzle rancour blight ennui dormant
malice sublime fervor lucent cinder umbra vesper sonder eulogy relic errant gentry riddle famine grudge throne
cryptic hostile feral shiver rueful squalor blasphe illusive deprave severed harlot lethargy torment anguish
futile bleaker remorse absent exile burden forlorn dismal sinister geeked geeky opiume fawked luvscum bimbx
whoria vampyr blvssed crvsh m0rph h3r0in xanluv percyd toxica slvtty fentyn nvrmnd g4ngly bbygrl d3votch skanq
h0llow dvlly s1nner gloopy m4lice v1cious sl1ck cr4zed bxtchx n0ctis s3duce wh1m sultry b4byfx v3n0m d3v1l
gr1mmy m0ody s0ulx k4ndy bl4zey x0xotic f4tal v1per m1sery dr3amy g0thgirl l0stluv s1ckboy d3adluv n1ghted
v4nity m0rally b4dnews h3llcat r4tgirl b4bydoll d0llface s4dluv m1dnight h4rtless v0idgirl g1rlrot b4dhabit
s1nful cr4shout n0loved d1rtyluv f4lling h3xgirl r4venous m4donna v3xation s4tanic b4dkarma h4zey n0irboy
m0thgirl d3adrose s1ckmind l0stboy v4mpgirl d4rkluv r4wangel g1rlfiend m4dluv d3vilish x4nax p3rky k3tamine
c0caine h4z3d r4ckstar b4dtrip s0ulburn v4mpkiss d0llrot m4dflame h3artrot r4reform s1ckstar n0sleep f4keheart
g0reluv s4distic v1olence m4lboro r4z0r d3adbeat b4dcharm s0ulmate h4lfdead f4llout b4byhate v4mpire d4rling
g1rlhood m0onrot h3llborn b4domen r4wkiss d3adgirl v0idluv m4dworld s1ckluv f4dedboy n0irluv x0xgirl b4dfaith
d3adstar m1ssfit r4tboy s4dface g0thluv v4mpy m0rbid n1ghtluv b4byvamp s1nister geekluv freaked freaky sleazee
sleazey hoeish wh0re bbyrot bimboy bimb0 th0tboy thotluv thotiana glamrot dollface dollz dollie babylon vampette
vampish vampire sugarrot sugarkid sugarx
vlaren dravio zayven orvane kavero sorvian veltrix drevano averno malvero zervan kavari vaylorn rovenza dazari
elvoro varnix sovari azvero ravelo nyvero davren lorvane zeravi vioren kavion mavero sylvar orvian vazari dravenn
zovari velaro arvello savrien rovian kazero virello dazven mavren zarevo avrynn voreno elzari ravion soreno vaylore
dravik zerano vareno kavren zavero lorvex orvello daviro vazeno sylvero marvian azrien velvorn raveon zayro vireon
savero dovari arvane kryven zorell vayren morvian elvaro ravenn zavien sorvello drevian kavell vazriel zarell vorian
malvex dravero viorra sazven velzari dazriel ravero zovian sylvane vayron mavion zerell avriel lorven dovren varion
aurevan zervio dravell vayzen lorvian sorevan dazorin velrian zayric virelan savrion darevo zelvian rovell avzaro
kervan vazelle sorvex elvian drevon vayro morvane ravelle azrion velnaro sylvren zovelle dravian mirevon lorenzo
vaylen arvion sazriel dovaren zavrio malvian orvex dazelle avreno zayvorn mavello vazren elzaro vorvian zorevan
virel dazario zavren maviro velvian kervio azravel zayron vazario avryon zervell sovario velzaro ravien azvello
sylvaro
"""

# семейства: префикс + окончания
GROUPS = {
    "geek": "mode up wave lord star shit core mind vibe life zone club",
    "vex": "ed or in on is ar al el um yn",
    "rav": "ix ox or in ik is el on",
    "sorv": "ox ex en in yn an ax ix",
    "cold": " er ly en ix or yn vex born",
    "bleak": " ly ix en or yn",
    "bleav": "ex en on",
    "dim": " ly mer it ora vex vyn vale born wave",
    "haz": "e er ed ing el ex yn ven vex ora",
    "mist": " er y ix or yn vale born wave fall",
    "dust": " y ed er ix or yn vale born wave",
    "dirt": " y ed ix or yn born fall veil",
    "rust": " y ed ix or yn vale born wave fall",
    "mire": "vale born wave fall",
    "silt": " y ed er ix or en",
    "silv": "ex yn ale",
    "grit": " ty er ix or ven vex lyn wave born",
    "murk": " y ed ix or yn vale born wave fall",
    "dank": " er ly ix or yn vale born wave fall",
    "bleed": " y x r en or yn",
    "lurv": "ex yn en ox",
    "luv": "junk rot sick slut ache scar void riot glam dead",
}

LUV_EXTRA = """drunk fiend crack saint ghost angel blind drain grave spell stain crave venom fever shade decay curse
chaos habit mania drama scene night dirty toxic whore devil gloss cruel delir bliss wrong error mercy venge
haunt bleak paris miami"""

NAME_RE = re.compile(r"^(?!.*__)[a-z][a-z0-9_]{3,30}[a-z0-9]$")


def build_names() -> set:
    names = set(WORDS.split())
    for prefix, ends in GROUPS.items():
        if ends.startswith(" "):
            names.add(prefix)
        names.update(prefix + e for e in ends.split())
    names.update("luv" + e for e in LUV_EXTRA.split())
    return {n for n in names if NAME_RE.match(n) and len(n) <= 8}


NAMES = build_names()
checked: set = set()          # уже проверенные в этом запуске
length = {"value": 0}         # 0 = любая 5-8
stop = asyncio.Event()
lock = asyncio.Lock()
dp = Dispatcher()
# аккаунт, через который идёт точная проверка (боту этот метод недоступен)
user = TelegramClient("checker", API_ID, API_HASH, flood_sleep_threshold=0)
flood = {"until": 0.0}        # до какого времени Telegram просил подождать
dp.message.filter(F.from_user.id == OWNER_ID)
dp.callback_query.filter(F.from_user.id == OWNER_ID)


def pool() -> list:
    n = length["value"]
    return [x for x in NAMES - checked if not n or len(x) == n]


def menu() -> Kb:
    cur = length["value"]
    row = [Btn(text=("✅ " if cur == i else "") + str(i), callback_data=f"len:{i}") for i in (5, 6, 7, 8)]
    return Kb(inline_keyboard=[
        row,
        [Btn(text=("✅ " if cur == 0 else "") + "Любая 5-8", callback_data="len:0")],
        [Btn(text=f"🔎 Найти {WANT}", callback_data="find"), Btn(text="⏹ Стоп", callback_data="stop")],
        [Btn(text="♻️ Проверять заново", callback_data="reset")],
    ])


def status_text() -> str:
    return f"Выбери длину и жми «Найти».\nОсталось непроверенных: {len(pool())}"


async def maybe_free(http: aiohttp.ClientSession, name: str):
    """Быстрый отсев. False = точно занят, True = надо проверить точно, None = ошибка сети."""
    try:
        async with http.get(f"https://t.me/{name}") as r:
            if r.status != 200:
                return None
            page = await r.text()
    except (aiohttp.ClientError, asyncio.TimeoutError):
        return None
    if "tgme_page_title" in page:
        return False
    return True if "tgme_page" in page else None


async def can_set(name: str) -> bool:
    """Точная проверка: True только если юз реально можно поставить."""
    try:
        return await user(functions.account.CheckUsernameRequest(name))
    except errors.BadRequestError:
        # занят, запрещён или продаётся на Fragment
        return False


@dp.message(Command("start"))
async def start(m: Message):
    await m.answer(status_text(), reply_markup=menu())


@dp.message(F.text)
async def add_names(m: Message):
    new = {w.lower().lstrip("@") for w in re.split(r"[\s,;]+", m.text)}
    new = {w for w in new if NAME_RE.match(w) and len(w) <= 8} - NAMES
    NAMES.update(new)
    await m.answer(f"Добавил новых: {len(new)} (до перезапуска)", reply_markup=menu())


@dp.callback_query(F.data.startswith("len:"))
async def set_length(c: CallbackQuery):
    new = int(c.data.split(":")[1])
    changed = new != length["value"]
    length["value"] = new
    await c.answer()
    if changed:
        await c.message.edit_text(status_text(), reply_markup=menu())


@dp.callback_query(F.data == "stop")
async def stop_search(c: CallbackQuery):
    stop.set()
    await c.answer("Останавливаю")


@dp.callback_query(F.data == "reset")
async def reset(c: CallbackQuery):
    checked.clear()
    await c.answer("Список сброшен")


@dp.callback_query(F.data == "find")
async def find(c: CallbackQuery):
    if lock.locked():
        await c.answer("Поиск уже идёт")
        return
    async with lock:
        await c.answer()
        loop = asyncio.get_running_loop()
        left = int(flood["until"] - loop.time())
        if left > 0:
            await c.message.answer(f"⏳ Telegram просит подождать ещё {left // 60 + 1} мин.")
            return
        stop.clear()
        msg = await c.message.answer("🔎 Ищу...")
        candidates = pool()
        random.shuffle(candidates)
        found, done, bad_batches, note = [], 0, 0, ""
        timeout = aiohttp.ClientTimeout(total=15)
        async with aiohttp.ClientSession(timeout=timeout, headers={"User-Agent": "Mozilla/5.0"}) as http:
            for i in range(0, len(candidates), BATCH):
                if stop.is_set() or len(found) >= WANT or note:
                    break
                batch = candidates[i:i + BATCH]
                results = await asyncio.gather(*(maybe_free(http, n) for n in batch))

                if all(r is None for r in results):
                    bad_batches += 1
                    if bad_batches >= 3:
                        note = "⚠️ t.me не отвечает или ограничил запросы. Попробуй позже."
                    await asyncio.sleep(5)
                    continue
                bad_batches = 0

                for name, result in zip(batch, results):
                    if stop.is_set() or len(found) >= WANT:
                        break
                    if result is None:
                        continue
                    if result:
                        try:
                            free = await can_set(name)
                        except errors.FloodWaitError as e:
                            flood["until"] = loop.time() + e.seconds
                            note = f"⏳ Лимит Telegram: подожди {e.seconds // 60 + 1} мин."
                            break
                        except Exception as e:
                            print("Ошибка проверки:", e)
                            note = "⚠️ Ошибка проверки, подробности в консоли."
                            break
                        if free:
                            found.append(name)
                        await asyncio.sleep(API_DELAY)
                    checked.add(name)
                    done += 1

                try:
                    await msg.edit_text(f"🔎 Проверено {done}, найдено {len(found)}/{WANT}")
                except Exception:
                    pass
                await asyncio.sleep(0.5)

        text = "\n".join(f"✅ @{n}" for n in found) or "Свободных не нашёл."
        if note:
            text += "\n" + note
        await msg.edit_text(f"{text}\n\nПроверено: {done}")
        await c.message.answer(status_text(), reply_markup=menu())


async def main():
    print(f"Юзернеймов в базе: {len(NAMES)}")
    await user.start()  # при первом запуске спросит номер и код в консоли
    await dp.start_polling(Bot(TOKEN))


if __name__ == "__main__":
    asyncio.run(main())
