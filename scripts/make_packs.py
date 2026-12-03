# Génère les chapitres (packs) de Bùbùgāo.
# Item : "id | caractères | pinyin (mots séparés par espace, syllabes par -) | tons | tons prononcés (ou vide) | français"
import json, os, re

OUT_PUB = '../packs'
OUT_QUEUE = '../a-publier'

def items(spec, st=0):
    out = []
    for line in spec.strip().splitlines():
        f = [x.strip() for x in line.split('|')]
        it = {'id': f[0], 'h': f[1], 'p': f[2], 't': [int(x) for x in f[3].split()], 'fr': f[5], 'st': st}
        if f[4]: it['s'] = [int(x) for x in f[4].split()]
        if len(f) > 6 and f[6]: it['m'] = f[6]
        out.append(it)
    return out

def pair(a, b):
    def one(x):
        h, p, t, fr = x
        return {'h': h, 'p': p, 't': t, 'fr': fr}
    return [one(a), one(b)]

def chars(spec):
    out = []
    for line in spec.strip().splitlines():
        c, p, m, r, rm = [x.strip() for x in line.split('|')]
        out.append({'c': c, 'p': p, 'm': m, 'r': r, 'rm': rm})
    return out

def ex(h, p, fr): return {'h': h, 'p': p, 'fr': fr}
def o(h, p, fr, ok=False, n=None, fix=None):
    d = {'h': h, 'p': p, 'fr': fr}
    if ok: d['ok'] = 1; d['n'] = n
    else: d['fix'] = fix
    return d
def node(h, p, fr, opts=None, end=False, coach=None):
    d = {'h': h, 'p': p, 'fr': fr}
    if end: d['end'] = 1
    else: d['o'] = opts
    if coach: d['coach'] = coach
    return d
def conv(id, title, who, whoFr, intro, nodes, st=0):
    return {'id': id, 'st': st, 'title': title, 'who': who, 'whoFr': whoFr, 'intro': intro, 'start': 'a', 'nodes': nodes}

PACKS = []

# ---------------- HSK 1 · 1 ----------------
PACKS.append(dict(id='hsk1-01', file='hsk1-01-presenter.json', branch='hsk', level=1, publish=True,
 title='HSK 1 · 1 — Se présenter',
 desc='Dire qui tu es, demander le nom de quelqu’un, d’où il vient. 15 mots de la liste officielle HSK 1 et 14 phrases pour t’en servir.',
 grammar={'title': 'Être : 是, et la négation 不',
  'explain': 'Pour dire « je suis… », on met 是 (shì) entre la personne et ce qu’elle est. Pour dire « ne… pas », on met 不 (bù) juste avant le verbe. Le verbe ne change jamais : 我是, 你是, 他是.',
  'examples': [ex('我是老师。', 'Wǒ shì lǎoshī.', 'Je suis enseignante.'), ex('我不是老师。', 'Wǒ bú shì lǎoshī.', 'Je ne suis pas enseignante.'), ex('他是中国人。', 'Tā shì Zhōngguó rén.', 'Il est chinois.'), ex('她不是中国人。', 'Tā bú shì Zhōngguó rén.', 'Elle n’est pas chinoise.')],
  'tip': '不 se prononce bú devant un 4e ton : 不是 bú shì.'},
 items=items('''
k01_wo | 我 | wo | 3 | | Je, moi
k01_ni | 你 | ni | 3 | | Tu, toi
k01_ta | 他 | ta | 1 | | Il, lui
k01_ta2 | 她 | ta | 1 | | Elle
k01_women | 我们 | wo-men | 3 0 | | Nous
k01_shi | 是 | shi | 4 | | Être, c’est
k01_bu | 不 | bu | 4 | | Ne… pas, non
k01_jiao | 叫 | jiao | 4 | | S’appeler
k01_mingzi | 名字 | ming-zi | 2 0 | | Nom, prénom
k01_ren | 人 | ren | 2 | | Personne
k01_zhongguo | 中国 | Zhong-guo | 1 2 | | Chine
k01_renshi | 认识 | ren-shi | 4 0 | | Connaître (quelqu’un)
k01_gaoxing | 高兴 | gao-xing | 1 4 | | Content, heureux
k01_shenme | 什么 | shen-me | 2 0 | | Quoi, quel
k01_shei | 谁 | shei | 2 | | Qui
k01_s_mingzi | 你叫什么名字 | ni jiao shen-me ming-zi | 3 4 2 0 2 0 | | Comment tu t’appelles ? | Demande son prénom à un collègue que tu ne connais pas bien : 你叫什么名字？
k01_s_duoge | 我是多哥人 | wo shi Duo-ge ren | 3 4 1 1 2 | | Je suis Togolaise | Quand un collègue chinois te parle, présente-toi : 我是多哥人。
k01_s_gaoxing | 认识你很高兴 | ren-shi ni hen gao-xing | 4 0 3 3 1 4 | 4 0 2 3 1 4 | Enchantée
k01_s_nishishei | 你是谁 | ni shi shei | 3 4 2 | | Tu es qui ?
k01_s_tashishei | 他是谁 | ta shi shei | 1 4 2 | | Qui est-ce ? (lui)
k01_s_shiwo | 是我 | shi wo | 4 3 | | C’est moi
k01_s_tazhongguo | 她是中国人 | ta shi Zhong-guo ren | 1 4 1 2 2 | | Elle est chinoise
k01_s_bushizhongguo | 我不是中国人 | wo bu shi Zhong-guo ren | 3 2 4 1 2 2 | | Je ne suis pas chinoise
k01_s_shibushi | 你是不是中国人 | ni shi bu shi Zhong-guo ren | 3 4 0 4 1 2 2 | | Tu es chinois ou pas ?
k01_s_tajiao | 他叫什么名字 | ta jiao shen-me ming-zi | 1 4 2 0 2 0 | | Comment il s’appelle ?
k01_s_renshita | 我认识她 | wo ren-shi ta | 3 4 0 1 | | Je la connais
k01_s_burenshi | 我不认识他 | wo bu ren-shi ta | 3 2 4 0 1 | | Je ne le connais pas
k01_s_tongshi | 我们是同事 | wo-men shi tong-shi | 3 0 4 2 4 | | Nous sommes collègues | Dis à une collègue chinoise de ton atelier : 我们是同事。
k01_s_hengaoxing | 我很高兴 | wo hen gao-xing | 3 3 1 4 | 2 3 1 4 | Je suis contente
'''),
 pairs=[pair(('人', 'ren', 2, 'personne'), ('认', 'ren', 4, 'reconnaître'))],
 chars=chars('''
我 | wǒ | je | 戈 | hallebarde
你 | nǐ | tu | 亻 | personne
他 | tā | il | 亻 | personne
她 | tā | elle | 女 | femme
是 | shì | être | 日 | soleil
不 | bù | ne… pas | 一 | un
人 | rén | personne | 人 | personne
国 | guó | pays | 囗 | enclos
'''),
 convs=[conv('hsk1-presenter', 'Une nouvelle collègue', '新同事', 'Nouvelle collègue', 'Une nouvelle employée chinoise arrive dans ton atelier.', {
  'a': node('你好！你叫什么名字？', 'Nǐ hǎo! Nǐ jiào shénme míngzi?', 'Bonjour ! Comment tu t’appelles ?', [
     o('我叫{name}。你呢？', 'Wǒ jiào {name}. Nǐ ne?', 'Je m’appelle {name}. Et toi ?', True, 'b'),
     o('我是中国人。', 'Wǒ shì Zhōngguó rén.', 'Je suis chinoise.', fix='Elle demande ton nom : réponds « 我叫… ». Et tu n’es pas chinoise !')]),
  'b': node('我叫王丽。你是哪国人？', 'Wǒ jiào Wáng Lì. Nǐ shì nǎ guó rén?', 'Je m’appelle Wang Li. Tu viens de quel pays ?', [
     o('我是多哥人。', 'Wǒ shì Duōgē rén.', 'Je suis Togolaise.', True, 'end'),
     o('我不是。', 'Wǒ bú shì.', 'Je ne suis pas.', fix='哪国人 = de quel pays. Réponds « 我是多哥人 ».')]),
  'end': node('认识你很高兴！', 'Rènshi nǐ hěn gāoxìng!', 'Enchantée !', end=True)})],
 bonus=[{'h': '幸会', 'p': 'xìnghuì', 'fr': 'Ravie de vous rencontrer (poli)', 'note': 'Version très polie de 认识你很高兴, pour un patron ou un client.'}]))

# ---------------- HSK 1 · 2 ----------------
PACKS.append(dict(id='hsk1-02', file='hsk1-02-nombres.json', branch='hsk', level=1, publish=True,
 title='HSK 1 · 2 — Les nombres',
 desc='Compter de 1 à 99, demander combien, dire son âge. 15 mots HSK 1 et 13 phrases pour t’en servir.',
 grammar={'title': '几 ou 多少 : « combien ? »',
  'explain': 'Les nombres chinois se construisent comme des briques : 十一 = 10+1 = 11, 二十 = 2×10 = 20, 二十三 = 23. Pour demander « combien », 几 (jǐ) sert pour un petit nombre (moins de 10) et doit être suivi d’un classificateur comme 个. 多少 (duōshao) sert pour un nombre grand ou inconnu.',
  'examples': [ex('你有几个朋友？', 'Nǐ yǒu jǐ ge péngyou?', 'Tu as combien d’amis ?'), ex('多少钱？', 'Duōshao qián?', 'Combien ça coûte ?'), ex('三十五', 'sānshíwǔ', '35 (3×10+5)'), ex('你女儿几岁？', 'Nǐ nǚ’ér jǐ suì?', 'Ta fille a quel âge ?')],
  'tip': 'Après 几, mets toujours un classificateur (个, 岁, 点…). Après 多少, ce n’est pas obligatoire.'},
 items=items('''
k02_yi | 一 | yi | 1 | | Un (1)
k02_er | 二 | er | 4 | | Deux (2)
k02_san | 三 | san | 1 | | Trois (3)
k02_si | 四 | si | 4 | | Quatre (4)
k02_wu | 五 | wu | 3 | | Cinq (5)
k02_liu | 六 | liu | 4 | | Six (6)
k02_qi | 七 | qi | 1 | | Sept (7)
k02_ba | 八 | ba | 1 | | Huit (8)
k02_jiu | 九 | jiu | 3 | | Neuf (9)
k02_shi | 十 | shi | 2 | | Dix (10)
k02_ji | 几 | ji | 3 | | Combien (petit nombre)
k02_duoshao | 多少 | duo-shao | 1 0 | | Combien
k02_ge | 个 | ge | 4 | | Classificateur courant (un, une)
k02_sui | 岁 | sui | 4 | | An (âge)
k02_nian | 年 | nian | 2 | | Année
k02_s_jisui | 你几岁 | ni ji sui | 3 3 4 | 2 3 4 | Tu as quel âge ? (à un enfant)
k02_s_ershisan | 我二十三岁 | wo er-shi-san sui | 3 4 2 1 4 | | J’ai vingt-trois ans | Dis ton âge à une collègue en chinois : 我…岁。
k02_s_shiyi | 十一 | shi-yi | 2 1 | | Onze (11)
k02_s_ershi | 二十 | er-shi | 4 2 | | Vingt (20)
k02_s_liushi | 六十 | liu-shi | 4 2 | | Soixante (60)
k02_s_bashiba | 八十八 | ba-shi-ba | 1 2 1 | | Quatre-vingt-huit (88, porte-bonheur)
k02_s_jiushijiu | 九十九 | jiu-shi-jiu | 3 2 3 | | Quatre-vingt-dix-neuf (99)
k02_s_yigeren | 一个人 | yi ge ren | 2 0 2 | | Une personne, toute seule
k02_s_sangeren | 三个人 | san ge ren | 1 0 2 | | Trois personnes
k02_s_jigeren | 几个人 | ji ge ren | 3 0 2 | | Combien de personnes ? | Le matin, demande à ton chef d’équipe : 今天几个人？
k02_s_duoshaoren | 多少人 | duo-shao ren | 1 0 2 | | Combien de gens ?
k02_s_yinian | 一年 | yi nian | 4 2 | | Un an, une année
k02_s_shiwusui | 他十五岁 | ta shi-wu sui | 1 2 3 4 | | Il a quinze ans
'''),
 pairs=[pair(('八', 'ba', 1, 'huit'), ('爸', 'ba', 4, 'papa')), pair(('七', 'qi', 1, 'sept'), ('起', 'qi', 3, 'se lever'))],
 chars=chars('''
一 | yī | un | 一 | un
二 | èr | deux | 二 | deux
三 | sān | trois | 一 | un
十 | shí | dix | 十 | dix
个 | gè | unité | 人 | personne
岁 | suì | an (âge) | 山 | montagne
年 | nián | année | 干 | sec, tige
多 | duō | beaucoup | 夕 | soir
'''),
 convs=[conv('hsk1-nombres', 'Combien sur la ligne ?', '组长', 'Chef d’équipe', 'Ton chef d’équipe fait le point avant le début du poste.', {
  'a': node('这里有几个人？', 'Zhèlǐ yǒu jǐ ge rén?', 'Il y a combien de personnes ici ?', [
     o('有八个人。', 'Yǒu bā ge rén.', 'Il y a huit personnes.', True, 'b'),
     o('八岁。', 'Bā suì.', 'Huit ans.', fix='岁 sert pour l’âge. Pour compter des personnes : « 八个人 ».')]),
  'b': node('好。你今年多少岁？', 'Hǎo. Nǐ jīnnián duōshao suì?', 'Bien. Tu as quel âge cette année ?', [
     o('我二十三岁。', 'Wǒ èrshísān suì.', 'J’ai vingt-trois ans.', True, 'end'),
     o('二十三个。', 'Èrshísān ge.', 'Vingt-trois (objets).', fix='Pour l’âge, on utilise 岁 : « 我二十三岁 ».')]),
  'end': node('我也二十三岁！', 'Wǒ yě èrshísān suì!', 'Moi aussi, j’ai vingt-trois ans !', end=True)})]))

# ---------------- HSK 1 · 3 ----------------
PACKS.append(dict(id='hsk1-03', file='hsk1-03-famille.json', branch='hsk', level=1, publish=True,
 title='HSK 1 · 3 — Famille et entourage',
 desc='Parler de ta famille, de tes amis, des gens autour de toi. 15 mots HSK 1 et 13 phrases pour t’en servir.',
 grammar={'title': '有 / 没有, et 的 pour « de »',
  'explain': '有 (yǒu) veut dire « avoir » ou « il y a ». Sa négation est toujours 没有 (méiyǒu), jamais 不有. 的 (de) relie celui qui possède et ce qui est possédé, dans cet ordre : 我的妈妈 = « ma mère » (mot à mot « moi-de mère »).',
  'examples': [ex('我有一个朋友。', 'Wǒ yǒu yí ge péngyou.', 'J’ai un ami.'), ex('我没有电脑。', 'Wǒ méiyǒu diànnǎo.', 'Je n’ai pas d’ordinateur.'), ex('这是我的老师。', 'Zhè shì wǒ de lǎoshī.', 'C’est mon professeur.'), ex('妈妈的家', 'māma de jiā', 'la maison de maman')],
  'tip': 'Pour la famille proche, on peut enlever 的 : 我妈妈, 我家.'},
 items=items('''
k03_baba | 爸爸 | ba-ba | 4 0 | | Papa
k03_mama | 妈妈 | ma-ma | 1 0 | | Maman
k03_erzi | 儿子 | er-zi | 2 0 | | Fils
k03_nver | 女儿 | nv-er | 3 2 | | Fille (enfant)
k03_pengyou | 朋友 | peng-you | 2 0 | | Ami, amie
k03_tongxue | 同学 | tong-xue | 2 2 | | Camarade de classe
k03_laoshi | 老师 | lao-shi | 3 1 | | Professeur
k03_xuesheng | 学生 | xue-sheng | 2 0 | | Élève, étudiant
k03_yisheng | 医生 | yi-sheng | 1 1 | | Médecin
k03_xiansheng | 先生 | xian-sheng | 1 0 | | Monsieur
k03_xiaojie | 小姐 | xiao-jie | 3 3 | 2 3 | Mademoiselle
k03_jia | 家 | jia | 1 | | Maison, famille
k03_you | 有 | you | 3 | | Avoir, il y a
k03_meiyou | 没有 | mei-you | 2 3 | | Ne pas avoir
k03_de | 的 | de | 0 | | De (possession)
k03_s_pengyou | 这是我的朋友 | zhe shi wo de peng-you | 4 4 3 0 2 0 | | C’est mon amie | Présente une amie ou un proche à un collègue chinois : 这是我的…
k03_s_erzi | 我有一个儿子 | wo you yi ge er-zi | 3 3 2 0 2 0 | 2 3 2 0 2 0 | J’ai un fils
k03_s_baba | 我爸爸是医生 | wo ba-ba shi yi-sheng | 3 4 0 4 1 1 | | Mon père est médecin
k03_s_mama | 我妈妈是老师 | wo ma-ma shi lao-shi | 3 1 0 4 3 1 | | Ma mère est enseignante
k03_s_nver | 她是我女儿 | ta shi wo nv-er | 1 4 3 3 2 | 1 4 2 3 2 | C’est ma fille
k03_s_meiyounver | 我没有女儿 | wo mei-you nv-er | 3 2 3 3 2 | 3 2 2 3 2 | Je n’ai pas de fille
k03_s_tongxue | 他是我的同学 | ta shi wo de tong-xue | 1 4 3 0 2 2 | | C’est mon camarade de classe
k03_s_shuide | 她是谁的朋友 | ta shi shei de peng-you | 1 4 2 0 2 0 | | C’est l’amie de qui ?
k03_s_zhongguopengyou | 我有中国朋友 | wo you Zhong-guo peng-you | 3 3 1 2 2 0 | 2 3 1 2 2 0 | J’ai des amis chinois
k03_s_xuesheng | 我不是学生 | wo bu shi xue-sheng | 3 2 4 2 0 | | Je ne suis pas étudiante
k03_s_womenjia | 我们家 | wo-men jia | 3 0 1 | | Chez nous, notre famille
k03_s_xiansheng | 王先生 | Wang xian-sheng | 2 1 0 | | Monsieur Wang | Pour appeler poliment un chef chinois, dis son nom de famille + 先生 : 王先生！
k03_s_xiaojie | 张小姐 | Zhang xiao-jie | 1 3 3 | 1 2 3 | Mademoiselle Zhang
'''),
 pairs=[pair(('有', 'you', 3, 'avoir'), ('又', 'you', 4, 'encore, de nouveau'))],
 chars=chars('''
爸 | bà | papa | 父 | père
妈 | mā | maman | 女 | femme
子 | zǐ | enfant | 子 | enfant
女 | nǚ | femme | 女 | femme
朋 | péng | ami | 月 | lune
友 | yǒu | ami | 又 | main
家 | jiā | maison | 宀 | toit
有 | yǒu | avoir | 月 | lune
'''),
 convs=[conv('hsk1-famille', 'Les photos de famille', '同事', 'Collègue', 'À la pause, une collègue regarde les photos sur ton téléphone.', {
  'a': node('这是谁？', 'Zhè shì shéi?', 'C’est qui ?', [
     o('这是我的妈妈。', 'Zhè shì wǒ de māma.', 'C’est ma maman.', True, 'b'),
     o('这是我的。', 'Zhè shì wǒ de.', 'C’est à moi.', fix='Elle demande qui c’est : précise « 我的妈妈 » (ma maman), « 我的朋友 »…')]),
  'b': node('你妈妈很漂亮！你有儿子吗？', 'Nǐ māma hěn piàoliang! Nǐ yǒu érzi ma?', 'Ta maman est très belle ! Tu as un fils ?', [
     o('没有，我没有儿子。', 'Méiyǒu, wǒ méiyǒu érzi.', 'Non, je n’ai pas de fils.', True, 'end'),
     o('有，我有一个儿子。', 'Yǒu, wǒ yǒu yí ge érzi.', 'Oui, j’ai un fils.', True, 'end'),
     o('我不有儿子。', 'Wǒ bù yǒu érzi.', '(erreur de grammaire)', fix='有 ne se nie jamais avec 不 : on dit « 没有 ».')]),
  'end': node('你的家很好！', 'Nǐ de jiā hěn hǎo!', 'Tu as une belle famille !', end=True)})]))

# ---------------- HSK 1 · 4 ----------------
PACKS.append(dict(id='hsk1-04', file='hsk1-04-temps.json', branch='hsk', level=1, publish=False,
 title='HSK 1 · 4 — L’heure et la date',
 desc='Dire l’heure, la date, les moments de la journée. 13 mots HSK 1 et 14 phrases pour t’en servir.',
 grammar={'title': 'La date et l’heure : du plus grand au plus petit',
  'explain': 'En chinois, on part toujours du plus grand vers le plus petit : année, mois, jour, moment, heure. 十月二号 = « le 2 octobre » (mot à mot « 10e mois, 2e jour »). Et le moment se place avant le verbe : 我明天去, pas 我去明天.',
  'examples': [ex('今天十月二号。', 'Jīntiān shí yuè èr hào.', 'Aujourd’hui, c’est le 2 octobre.'), ex('星期一上午九点', 'xīngqīyī shàngwǔ jiǔ diǎn', 'lundi à 9 h du matin'), ex('我明天下午去。', 'Wǒ míngtiān xiàwǔ qù.', 'J’y vais demain après-midi.'), ex('你什么时候去？', 'Nǐ shénme shíhou qù?', 'Tu y vas quand ?')],
  'tip': 'Les jours de la semaine sont des nombres : 星期一 = lundi, 星期二 = mardi… 星期六 = samedi. Seul dimanche est spécial : 星期天.'},
 items=items('''
k04_jintian | 今天 | jin-tian | 1 1 | | Aujourd’hui
k04_mingtian | 明天 | ming-tian | 2 1 | | Demain
k04_zuotian | 昨天 | zuo-tian | 2 1 | | Hier
k04_xianzai | 现在 | xian-zai | 4 4 | | Maintenant
k04_dian | 点 | dian | 3 | | Heure (8 点 = 8 h)
k04_fenzhong | 分钟 | fen-zhong | 1 1 | | Minute
k04_shangwu | 上午 | shang-wu | 4 3 | | Le matin
k04_zhongwu | 中午 | zhong-wu | 1 3 | | Midi
k04_xiawu | 下午 | xia-wu | 4 3 | | L’après-midi
k04_xingqi | 星期 | xing-qi | 1 1 | | Semaine
k04_yue | 月 | yue | 4 | | Mois
k04_hao | 号 | hao | 4 | | Jour du mois (date)
k04_shihou | 时候 | shi-hou | 2 0 | | Moment
k04_s_jidian | 现在几点 | xian-zai ji dian | 4 4 3 3 | 4 4 2 3 | Quelle heure est-il ? | Demande l’heure à un collègue chinois : 现在几点？
k04_s_jihao | 今天几月几号 | jin-tian ji yue ji hao | 1 1 3 4 3 4 | | On est quel jour aujourd’hui ?
k04_s_shenmeshihou | 你什么时候下班 | ni shen-me shi-hou xia-ban | 3 2 0 2 0 4 1 | | Tu finis quand ? | Demande à un collègue : 你什么时候下班？
k04_s_badian | 八点 | ba dian | 1 3 | | Huit heures
k04_s_sandian | 现在三点 | xian-zai san dian | 4 4 1 3 | | Il est trois heures
k04_s_jiudianshifen | 九点十分 | jiu dian shi fen | 3 3 2 1 | 2 3 2 1 | Neuf heures dix
k04_s_shifenzhong | 十分钟 | shi fen-zhong | 2 1 1 | | Dix minutes
k04_s_mingtianshangwu | 明天上午 | ming-tian shang-wu | 2 1 4 3 | | Demain matin
k04_s_liudianxiaban | 下午六点下班 | xia-wu liu dian xia-ban | 4 3 4 3 4 1 | | Je finis à six heures du soir
k04_s_xingqiyi | 星期一 | xing-qi-yi | 1 1 1 | | Lundi
k04_s_xingqiliu | 星期六 | xing-qi-liu | 1 1 4 | | Samedi
k04_s_xingqitian | 星期天 | xing-qi-tian | 1 1 1 | | Dimanche
k04_s_xingqiji | 今天星期几 | jin-tian xing-qi ji | 1 1 1 1 3 | | On est quel jour de la semaine ? | Le matin, demande à une collègue : 今天星期几？
k04_s_yihao | 十月一号 | shi yue yi hao | 2 4 1 4 | | Le 1er octobre
'''),
 pairs=[pair(('天', 'tian', 1, 'jour, ciel'), ('甜', 'tian', 2, 'sucré'))],
 chars=chars('''
今 | jīn | maintenant | 人 | personne
明 | míng | clair, demain | 日 | soleil
天 | tiān | jour, ciel | 大 | grand
午 | wǔ | midi | 十 | dix
上 | shàng | dessus | 一 | un
下 | xià | dessous | 一 | un
月 | yuè | mois, lune | 月 | lune
星 | xīng | étoile | 日 | soleil
'''),
 convs=[conv('hsk1-temps', 'Quelle heure, quel jour ?', '同事', 'Collègue', 'Ton téléphone n’a plus de batterie. Tu demandes à une collègue.', {
  'a': node('现在几点？', 'Xiànzài jǐ diǎn?', 'Il est quelle heure ?', [
     o('现在十点。', 'Xiànzài shí diǎn.', 'Il est dix heures.', True, 'b'),
     o('现在星期一。', 'Xiànzài xīngqīyī.', 'C’est lundi.', fix='几点 = quelle heure : réponds « 十点 ».')], coach='Ta collègue te retourne la question pour vérifier que tu sais lire l’heure.'),
  'b': node('今天几号？', 'Jīntiān jǐ hào?', 'On est le combien aujourd’hui ?', [
     o('今天十月二号。', 'Jīntiān shí yuè èr hào.', 'Nous sommes le 2 octobre.', True, 'end'),
     o('今天下午。', 'Jīntiān xiàwǔ.', 'Cet après-midi.', fix='几号 = quel jour du mois : « 十月二号 » (2 octobre).')]),
  'end': node('谢谢！明天见！', 'Xièxie! Míngtiān jiàn!', 'Merci ! À demain !', end=True)})]))

# ---------------- HSK 1 · 5 ----------------
PACKS.append(dict(id='hsk1-05', file='hsk1-05-manger.json', branch='hsk', level=1, publish=False,
 title='HSK 1 · 5 — Manger et boire',
 desc='Commander au restaurant, dire ce que tu aimes et ce que tu veux. 14 mots HSK 1 et 13 phrases pour t’en servir.',
 grammar={'title': '想 et 喜欢 + verbe',
  'explain': '想 (xiǎng) = « vouloir, avoir envie » maintenant. 喜欢 (xǐhuan) = « aimer » en général. Les deux se placent devant un autre verbe : 我想喝水 (j’ai envie de boire de l’eau), 我喜欢吃苹果 (j’aime manger des pommes).',
  'examples': [ex('我想喝水。', 'Wǒ xiǎng hē shuǐ.', 'Je veux boire de l’eau.'), ex('我喜欢吃米饭。', 'Wǒ xǐhuan chī mǐfàn.', 'J’aime manger du riz.'), ex('你想去饭店吗？', 'Nǐ xiǎng qù fàndiàn ma?', 'Tu veux aller au restaurant ?'), ex('我不喜欢喝茶。', 'Wǒ bù xǐhuan hē chá.', 'Je n’aime pas boire du thé.')],
  'tip': '吃 = manger (le solide), 喝 = boire (le liquide). On dit 喝茶, jamais 吃茶.'},
 items=items('''
k05_chi | 吃 | chi | 1 | | Manger
k05_he | 喝 | he | 1 | | Boire
k05_mifan | 米饭 | mi-fan | 3 4 | | Riz (cuit)
k05_cai | 菜 | cai | 4 | | Plat, légume
k05_cha | 茶 | cha | 2 | | Thé
k05_shui | 水 | shui | 3 | | Eau
k05_shuiguo | 水果 | shui-guo | 3 3 | 2 3 | Fruit
k05_pingguo | 苹果 | ping-guo | 2 3 | | Pomme
k05_beizi | 杯子 | bei-zi | 1 0 | | Verre, tasse
k05_fandian | 饭店 | fan-dian | 4 4 | | Restaurant
k05_xihuan | 喜欢 | xi-huan | 3 0 | | Aimer (bien)
k05_xiang | 想 | xiang | 3 | | Vouloir, penser
k05_ai | 爱 | ai | 4 | | Aimer (fort)
k05_qing | 请 | qing | 3 | | S’il vous plaît, inviter
k05_s_xiangchi | 你想吃什么 | ni xiang chi shen-me | 3 3 1 2 0 | 2 3 1 2 0 | Tu veux manger quoi ? | À la pause repas, demande à un collègue : 你想吃什么？
k05_s_hecha | 我喜欢喝茶 | wo xi-huan he cha | 3 3 0 1 2 | 2 3 0 1 2 | J’aime boire du thé
k05_s_chifan | 吃饭 | chi fan | 1 4 | | Manger (un repas)
k05_s_chilema | 你吃饭了吗 | ni chi fan le ma | 3 1 4 0 0 | | Tu as mangé ? (salut amical) | À la pause de midi, demande à un collègue chinois : 你吃饭了吗？
k05_s_heshui | 我想喝水 | wo xiang he shui | 3 3 1 3 | 2 3 1 3 | J’ai envie de boire de l’eau
k05_s_qinghecha | 请喝茶 | qing he cha | 3 1 2 | | Prends du thé, je t’en prie
k05_s_yibeicha | 一杯茶 | yi bei cha | 4 1 2 | | Une tasse de thé
k05_s_yigepingguo | 一个苹果 | yi ge ping-guo | 2 0 2 3 | | Une pomme
k05_s_zhongguocai | 中国菜 | Zhong-guo cai | 1 2 4 | | La cuisine chinoise
k05_s_xihuanmifan | 我喜欢吃米饭 | wo xi-huan chi mi-fan | 3 3 0 1 3 4 | 2 3 0 1 3 4 | J’aime manger du riz
k05_s_aishuiguo | 我爱吃水果 | wo ai chi shui-guo | 3 4 1 3 3 | 3 4 1 2 3 | J’adore les fruits
k05_s_buxiangchi | 我不想吃 | wo bu xiang chi | 3 4 3 1 | | Je n’ai pas envie de manger
k05_s_shenmecai | 你喜欢什么菜 | ni xi-huan shen-me cai | 3 3 0 2 0 4 | 2 3 0 2 0 4 | Quels plats tu aimes ?
'''),
 pairs=[pair(('吃', 'chi', 1, 'manger'), ('迟', 'chi', 2, 'en retard'))],
 chars=chars('''
吃 | chī | manger | 口 | bouche
喝 | hē | boire | 口 | bouche
米 | mǐ | riz | 米 | riz
饭 | fàn | repas | 饣 | nourriture
茶 | chá | thé | 艹 | herbe
水 | shuǐ | eau | 水 | eau
果 | guǒ | fruit | 木 | arbre
想 | xiǎng | vouloir, penser | 心 | cœur
'''),
 convs=[conv('hsk1-restaurant', 'Au restaurant chinois', '服务员', 'Serveur', 'Tu déjeunes dans un petit restaurant chinois près de l’usine.', {
  'a': node('你好！你想吃什么？', 'Nǐ hǎo! Nǐ xiǎng chī shénme?', 'Bonjour ! Qu’est-ce que tu veux manger ?', [
     o('我想吃米饭和菜。', 'Wǒ xiǎng chī mǐfàn hé cài.', 'Je voudrais du riz et un plat.', True, 'b'),
     o('我想睡觉。', 'Wǒ xiǎng shuìjiào.', 'Je veux dormir.', fix='吃 = manger. Réponds « 我想吃… ».')]),
  'b': node('你想喝什么？', 'Nǐ xiǎng hē shénme?', 'Et à boire ?', [
     o('请给我一杯茶。', 'Qǐng gěi wǒ yì bēi chá.', 'Un thé, s’il vous plaît.', True, 'end'),
     o('我喜欢喝水。', 'Wǒ xǐhuan hē shuǐ.', 'J’aime l’eau.', True, 'end'),
     o('我想吃茶。', 'Wǒ xiǎng chī chá.', '(erreur)', fix='Le thé se boit : 喝茶, pas 吃茶.')]),
  'end': node('好的，请等一下。', 'Hǎo de, qǐng děng yíxià.', 'Très bien, un instant.', end=True)})]))

# ---------------- HSK 1 · 6 ----------------
PACKS.append(dict(id='hsk1-06', file='hsk1-06-acheter.json', branch='hsk', level=1, publish=False,
 title='HSK 1 · 6 — Acheter',
 desc='Faire des achats, demander le prix, dire que c’est trop. 12 mots HSK 1 et 14 phrases pour t’en servir.',
 grammar={'title': '太 … 了 : « trop » et les exclamations',
  'explain': '太 (tài) + adjectif + 了 (le) veut dire « trop… » : 太多了 = c’est trop. La même forme sert aussi à s’enthousiasmer : 太好了 ! = génial !',
  'examples': [ex('太多了！', 'Tài duō le!', 'C’est trop !'), ex('这个太小了。', 'Zhège tài xiǎo le.', 'Celui-ci est trop petit.'), ex('太漂亮了！', 'Tài piàoliang le!', 'Trop beau !'), ex('这个多少钱？', 'Zhège duōshao qián?', 'Combien coûte celui-ci ?')],
  'tip': 'À l’oral, on dit 块 (kuài) pour le yuan : 十块 = 10 yuans.'},
 items=items('''
k06_mai | 买 | mai | 3 | | Acheter
k06_qian | 钱 | qian | 2 | | Argent
k06_kuai | 块 | kuai | 4 | | Yuan (à l’oral), morceau
k06_dongxi | 东西 | dong-xi | 1 0 | | Chose, affaires
k06_shangdian | 商店 | shang-dian | 1 4 | | Magasin
k06_yifu | 衣服 | yi-fu | 1 0 | | Vêtement
k06_duo | 多 | duo | 1 | | Beaucoup
k06_shao | 少 | shao | 3 | | Peu
k06_tai | 太 | tai | 4 | | Trop
k06_yidianr | 一点儿 | yi-dian-r | 4 3 0 | | Un peu
k06_xie | 些 | xie | 1 | | Quelques
k06_piaoliang | 漂亮 | piao-liang | 4 0 | | Joli, beau
k06_s_duoshaoqian | 这个多少钱 | zhe-ge duo-shao qian | 4 0 1 0 2 | | Combien coûte celui-ci ? | Dans un magasin chinois, demande un prix : 这个多少钱？
k06_s_taiduole | 太多了 | tai duo le | 4 1 0 | | C’est trop
k06_s_maidongxi | 我想买一些东西 | wo xiang mai yi-xie dong-xi | 3 3 3 4 1 1 0 | 2 2 3 4 1 1 0 | Je voudrais acheter quelques affaires
k06_s_sankuai | 三块钱 | san kuai qian | 1 4 2 | | Trois yuans
k06_s_ershiwukuai | 二十五块 | er-shi-wu kuai | 4 2 3 4 | | Vingt-cinq yuans
k06_s_maishenme | 你买什么 | ni mai shen-me | 3 3 2 0 | 2 3 2 0 | Tu achètes quoi ?
k06_s_maiyifu | 我想买衣服 | wo xiang mai yi-fu | 3 3 3 1 0 | 2 2 3 1 0 | J’ai envie d’acheter des vêtements
k06_s_piaoliang | 你的衣服很漂亮 | ni de yi-fu hen piao-liang | 3 0 1 0 3 4 0 | | Tes vêtements sont très beaux
k06_s_taishao | 太少了 | tai shao le | 4 3 0 | | C’est trop peu
k06_s_duoyidianr | 多一点儿 | duo yi-dian-r | 1 4 3 0 | | Un peu plus
k06_s_shaoyidianr | 少一点儿 | shao yi-dian-r | 3 4 3 0 | | Un peu moins
k06_s_meiqian | 我没有钱 | wo mei-you qian | 3 2 3 2 | | Je n’ai pas d’argent
k06_s_shuiguo | 买一些水果 | mai yi-xie shui-guo | 3 4 1 3 3 | 3 4 1 2 3 | Acheter quelques fruits
k06_s_shangdian | 中国商店 | Zhong-guo shang-dian | 1 2 1 4 | | Une boutique chinoise
'''),
 pairs=[pair(('少', 'shao', 3, 'peu'), ('烧', 'shao', 1, 'brûler'))],
 chars=chars('''
钱 | qián | argent | 钅 | métal
块 | kuài | morceau, yuan | 土 | terre
店 | diàn | boutique | 广 | abri
衣 | yī | vêtement | 衣 | vêtement
服 | fú | vêtement | 月 | lune
少 | shǎo | peu | 小 | petit
太 | tài | trop | 大 | grand
东 | dōng | est | 一 | un
'''),
 convs=[conv('hsk1-acheter', 'Une robe au magasin', '店员', 'Vendeuse', 'Tu cherches une tenue dans un magasin tenu par une commerçante chinoise.', {
  'a': node('你想买什么？', 'Nǐ xiǎng mǎi shénme?', 'Tu veux acheter quoi ?', [
     o('我想买衣服。', 'Wǒ xiǎng mǎi yīfu.', 'Je voudrais acheter des vêtements.', True, 'b'),
     o('我想卖衣服。', 'Wǒ xiǎng mài yīfu.', 'Je veux vendre des vêtements.', fix='卖 mài = vendre, 买 mǎi = acheter. Seul le ton change !')]),
  'b': node('这个很漂亮，一百块。', 'Zhège hěn piàoliang, yìbǎi kuài.', 'Celle-ci est très jolie, cent yuans.', [
     o('太多了！少一点儿，可以吗？', 'Tài duō le! Shǎo yìdiǎnr, kěyǐ ma?', 'C’est trop ! Un peu moins, c’est possible ?', True, 'c'),
     o('好，我买。', 'Hǎo, wǒ mǎi.', 'D’accord, je la prends.', True, 'end')]),
  'c': node('好吧，八十块。', 'Hǎo ba, bāshí kuài.', 'Bon, quatre-vingts yuans.', [
     o('好，谢谢！', 'Hǎo, xièxie!', 'D’accord, merci !', True, 'end')]),
  'end': node('谢谢，再见！', 'Xièxie, zàijiàn!', 'Merci, au revoir !', end=True)})]))

# ---------------- HSK 1 · 7 ----------------
PACKS.append(dict(id='hsk1-07', file='hsk1-07-lieux.json', branch='hsk', level=1, publish=False,
 title='HSK 1 · 7 — Où ? Les lieux',
 desc='Dire où tu habites, où se trouve quelque chose, devant, derrière. 14 mots HSK 1 et 13 phrases pour t’en servir.',
 grammar={'title': '在 : être à (un endroit)',
  'explain': '在 (zài) + lieu = « être à ». 我在家 = je suis à la maison. Pour demander où, remplace le lieu par 哪儿 (nǎr) : 你在哪儿 ? Le chinois ne change pas l’ordre des mots pour poser une question.',
  'examples': [ex('我在家。', 'Wǒ zài jiā.', 'Je suis à la maison.'), ex('学校在哪儿？', 'Xuéxiào zài nǎr?', 'Où est l’école ?'), ex('医院在学校后面。', 'Yīyuàn zài xuéxiào hòumiàn.', 'L’hôpital est derrière l’école.'), ex('我住在北京。', 'Wǒ zhù zài Běijīng.', 'J’habite à Pékin.')],
  'tip': '这 (zhè) = ce…ci, près de toi. 那 (nà) = ce…là, plus loin.'},
 items=items('''
k07_zai | 在 | zai | 4 | | Être à, se trouver
k07_na | 哪 | na | 3 | | Quel, lequel
k07_nar | 哪儿 | na-r | 3 0 | | Où
k07_zhe | 这 | zhe | 4 | | Ce, ceci
k07_na2 | 那 | na | 4 | | Ce…là, cela
k07_li | 里 | li | 3 | | Dedans
k07_shang | 上 | shang | 4 | | Sur, dessus
k07_xia | 下 | xia | 4 | | Sous, dessous
k07_qianmian | 前面 | qian-mian | 2 4 | | Devant
k07_houmian | 后面 | hou-mian | 4 4 | | Derrière
k07_zhu | 住 | zhu | 4 | | Habiter
k07_xuexiao | 学校 | xue-xiao | 2 4 | | École
k07_yiyuan | 医院 | yi-yuan | 1 4 | | Hôpital
k07_beijing | 北京 | Bei-jing | 3 1 | | Pékin
k07_s_zhuzai | 你住在哪儿 | ni zhu zai na-r | 3 4 4 3 0 | | Tu habites où ? | Demande à un collègue chinois où il habite : 你住在哪儿？
k07_s_yiyuan | 医院在学校后面 | yi-yuan zai xue-xiao hou-mian | 1 4 4 2 4 4 4 | | L’hôpital est derrière l’école
k07_s_lome | 我住在洛美 | wo zhu zai Luo-mei | 3 4 4 4 3 | | J’habite à Lomé | Quand un collègue chinois te demande où tu habites, réponds : 我住在洛美。
k07_s_nizainar | 你在哪儿 | ni zai na-r | 3 4 3 0 | | Tu es où ?
k07_s_zher | 我在这儿 | wo zai zhe-r | 3 4 4 0 | | Je suis ici
k07_s_zainar | 在那儿 | zai na-r | 4 4 0 | | Là-bas
k07_s_zheshinar | 这是哪儿 | zhe shi na-r | 4 4 3 0 | | On est où, ici ?
k07_s_yiyuanzainar | 医院在哪儿 | yi-yuan zai na-r | 1 4 4 3 0 | | Où est l’hôpital ?
k07_s_jiali | 在家里 | zai jia li | 4 1 3 | | À la maison
k07_s_qianmian | 在前面 | zai qian-mian | 4 2 4 | | C’est devant
k07_s_houmian | 他在我后面 | ta zai wo hou-mian | 1 4 3 4 4 | | Il est derrière moi
k07_s_nageren | 那个人是谁 | na-ge ren shi shei | 4 0 2 4 2 | | Qui est cette personne ?
k07_s_beijingren | 他是北京人 | ta shi Bei-jing ren | 1 4 3 1 2 | | Il vient de Pékin
'''),
 pairs=[pair(('住', 'zhu', 4, 'habiter'), ('猪', 'zhu', 1, 'cochon'))],
 chars=chars('''
在 | zài | être à | 土 | terre
哪 | nǎ | quel | 口 | bouche
这 | zhè | ce, ceci | 辶 | marche
那 | nà | cela | 阝 | ville
住 | zhù | habiter | 亻 | personne
校 | xiào | école | 木 | arbre
医 | yī | médecine | 匚 | coffre
院 | yuàn | cour, institution | 阝 | ville
'''),
 convs=[conv('hsk1-lieux', 'Où habites-tu ?', '同事', 'Collègue', 'Un collègue veut organiser un covoiturage.', {
  'a': node('你住在哪儿？', 'Nǐ zhù zài nǎr?', 'Tu habites où ?', [
     o('我住在学校后面。', 'Wǒ zhù zài xuéxiào hòumiàn.', 'J’habite derrière l’école.', True, 'b'),
     o('我在工作。', 'Wǒ zài gōngzuò.', 'Je suis en train de travailler.', fix='住在哪儿 = tu habites où. Réponds « 我住在… ».')]),
  'b': node('医院在哪儿？', 'Yīyuàn zài nǎr?', 'Et l’hôpital, il est où ?', [
     o('医院在商店前面。', 'Yīyuàn zài shāngdiàn qiánmiàn.', 'L’hôpital est devant le magasin.', True, 'end'),
     o('我去医院。', 'Wǒ qù yīyuàn.', 'Je vais à l’hôpital.', fix='Il demande où se trouve l’hôpital : « 医院在… ».')]),
  'end': node('好，谢谢你！', 'Hǎo, xièxie nǐ!', 'Bien, merci !', end=True)})]))

# ---------------- HSK 1 · 8 ----------------
PACKS.append(dict(id='hsk1-08', file='hsk1-08-deplacements.json', branch='hsk', level=1, publish=False,
 title='HSK 1 · 8 — Se déplacer et téléphoner',
 desc='Aller, venir, rentrer, prendre un taxi, passer un appel. 13 mots HSK 1 et 14 phrases pour t’en servir.',
 grammar={'title': '去, 来, 回 et 坐 (prendre un transport)',
  'explain': '去 (qù) = aller là-bas, 来 (lái) = venir ici, 回 (huí) = rentrer. Pour dire comment on se déplace, on met 坐 + transport avant le verbe : 坐出租车去 = y aller en taxi.',
  'examples': [ex('我去医院。', 'Wǒ qù yīyuàn.', 'Je vais à l’hôpital.'), ex('你来我家吗？', 'Nǐ lái wǒ jiā ma?', 'Tu viens chez moi ?'), ex('我坐出租车回家。', 'Wǒ zuò chūzūchē huí jiā.', 'Je rentre en taxi.'), ex('他坐飞机去北京。', 'Tā zuò fēijī qù Běijīng.', 'Il va à Pékin en avion.')],
  'tip': '会 (huì) = savoir faire (appris), 能 (néng) = pouvoir (avoir la possibilité).'},
 items=items('''
k08_qu | 去 | qu | 4 | | Aller
k08_lai | 来 | lai | 2 | | Venir
k08_hui | 回 | hui | 2 | | Revenir, rentrer
k08_zuo | 坐 | zuo | 4 | | S’asseoir, prendre (un transport)
k08_chuzuche | 出租车 | chu-zu-che | 1 1 1 | | Taxi
k08_feiji | 飞机 | fei-ji | 1 1 | | Avion
k08_kai | 开 | kai | 1 | | Ouvrir, conduire
k08_dadianhua | 打电话 | da dian-hua | 3 4 4 | | Téléphoner
k08_wei | 喂 | wei | 4 | | Allô
k08_zaijian | 再见 | zai-jian | 4 4 | | Au revoir
k08_neng | 能 | neng | 2 | | Pouvoir
k08_hui2 | 会 | hui | 4 | | Savoir (faire)
k08_zenme | 怎么 | zen-me | 3 0 | | Comment
k08_s_chuzuche | 我坐出租车去医院 | wo zuo chu-zu-che qu yi-yuan | 3 4 1 1 1 4 1 4 | | Je vais à l’hôpital en taxi
k08_s_zenme | 你怎么回家 | ni zen-me hui jia | 3 3 0 2 1 | 2 3 0 2 1 | Tu rentres comment ? | Après le poste, demande à un collègue : 你怎么回家？
k08_s_huijia | 我回家 | wo hui jia | 3 2 1 | | Je rentre à la maison
k08_s_qushangban | 去上班 | qu shang-ban | 4 4 1 | | Aller au travail
k08_s_zenmequ | 怎么去 | zen-me qu | 3 0 4 | | Comment on y va ?
k08_s_feiji | 坐飞机去中国 | zuo fei-ji qu Zhong-guo | 4 1 1 4 1 2 | | Aller en Chine en avion
k08_s_shihoulai | 你什么时候来 | ni shen-me shi-hou lai | 3 2 0 2 0 2 | | Tu viens quand ?
k08_s_nenglai | 你能来吗 | ni neng lai ma | 3 2 2 0 | | Tu peux venir ?
k08_s_bunengqu | 我不能去 | wo bu neng qu | 3 4 2 4 | | Je ne peux pas y aller
k08_s_kaiche | 他会开车 | ta hui kai che | 1 4 1 1 | | Il sait conduire
k08_s_dadianhua | 我能打电话吗 | wo neng da dian-hua ma | 3 2 3 4 4 0 | | Je peux passer un coup de fil ?
k08_s_weinihao | 喂，你好 | wei ni hao | 4 3 3 | 4 2 3 | Allô, bonjour
k08_s_qingzuo | 请坐 | qing zuo | 3 4 | | Assieds-toi, je t’en prie
k08_s_mingtianjian | 明天见 | ming-tian jian | 2 1 4 | | À demain | En partant du travail, dis à tes collègues : 明天见！
'''),
 pairs=[pair(('坐', 'zuo', 4, 's’asseoir'), ('左', 'zuo', 3, 'gauche'))],
 chars=chars('''
去 | qù | aller | 土 | terre
来 | lái | venir | 木 | arbre
回 | huí | revenir | 囗 | enclos
坐 | zuò | s’asseoir | 土 | terre
车 | chē | voiture | 车 | voiture
机 | jī | machine | 木 | arbre
电 | diàn | électricité | 田 | champ
话 | huà | parole | 讠 | parole
'''),
 convs=[conv('hsk1-telephone', 'Un appel d’une amie', '朋友', 'Amie', 'Ton téléphone sonne : c’est une amie chinoise.', {
  'a': node('喂，你好！你在哪儿？', 'Wèi, nǐ hǎo! Nǐ zài nǎr?', 'Allô, bonjour ! Tu es où ?', [
     o('我在家。你呢？', 'Wǒ zài jiā. Nǐ ne?', 'Je suis à la maison. Et toi ?', True, 'b'),
     o('我很好。', 'Wǒ hěn hǎo.', 'Je vais bien.', fix='你在哪儿 = où es-tu ? Réponds « 我在家 ».')]),
  'b': node('我在学校。你明天来学校吗？', 'Wǒ zài xuéxiào. Nǐ míngtiān lái xuéxiào ma?', 'Je suis à l’école. Tu viens à l’école demain ?', [
     o('来，我坐出租车来。', 'Lái, wǒ zuò chūzūchē lái.', 'Oui, je viens en taxi.', True, 'end'),
     o('不来，明天我工作。', 'Bù lái, míngtiān wǒ gōngzuò.', 'Non, demain je travaille.', True, 'end'),
     o('我坐飞机。', 'Wǒ zuò fēijī.', 'Je prends l’avion.', fix='Elle demande si tu viens : réponds 来 (oui) ou 不来 (non).')]),
  'end': node('好的，再见！', 'Hǎo de, zàijiàn!', 'D’accord, au revoir !', end=True)})]))

# ---------------- HSK 1 · 9 ----------------
PACKS.append(dict(id='hsk1-09', file='hsk1-09-activites.json', branch='hsk', level=1, publish=False,
 title='HSK 1 · 9 — Ce qu’on fait',
 desc='Regarder, écouter, lire, écrire, travailler, étudier le chinois. 18 mots HSK 1 et 10 phrases pour t’en servir.',
 grammar={'title': '了 : l’action est faite',
  'explain': '了 (le) après un verbe indique que l’action est terminée : 我吃了 = j’ai mangé. Pour dire qu’on ne l’a pas fait, on utilise 没 devant le verbe, sans 了 : 我没吃.',
  'examples': [ex('我吃了。', 'Wǒ chī le.', 'J’ai mangé.'), ex('我买了一本书。', 'Wǒ mǎi le yì běn shū.', 'J’ai acheté un livre.'), ex('你看了吗？', 'Nǐ kàn le ma?', 'Tu l’as vu ?'), ex('我没看。', 'Wǒ méi kàn.', 'Je ne l’ai pas vu.')],
  'tip': '在 + verbe = « en train de » : 我在学习汉语 = je suis en train d’apprendre le chinois.'},
 items=items('''
k09_kan | 看 | kan | 4 | | Regarder, lire
k09_kanjian | 看见 | kan-jian | 4 4 | | Voir
k09_ting | 听 | ting | 1 | | Écouter
k09_shuo | 说 | shuo | 1 | | Parler, dire
k09_du | 读 | du | 2 | | Lire (à voix haute)
k09_xie | 写 | xie | 3 | | Écrire
k09_zi | 字 | zi | 4 | | Caractère
k09_shu | 书 | shu | 1 | | Livre
k09_ben | 本 | ben | 3 | | Classificateur des livres
k09_xuexi | 学习 | xue-xi | 2 2 | | Étudier
k09_hanyu | 汉语 | Han-yu | 4 3 | | Langue chinoise
k09_gongzuo | 工作 | gong-zuo | 1 4 | | Travailler, travail
k09_zuo | 做 | zuo | 4 | | Faire
k09_shuijiao | 睡觉 | shui-jiao | 4 4 | | Dormir
k09_diannao | 电脑 | dian-nao | 4 3 | | Ordinateur
k09_dianshi | 电视 | dian-shi | 4 4 | | Télévision
k09_dianying | 电影 | dian-ying | 4 3 | | Film
k09_le | 了 | le | 0 | | Action terminée
k09_s_xuexi | 我在学习汉语 | wo zai xue-xi Han-yu | 3 4 2 2 4 3 | | J’apprends le chinois | Dis à un collègue chinois que tu apprends sa langue : 我在学习汉语。
k09_s_dianying | 我看了一个电影 | wo kan le yi ge dian-ying | 3 4 0 2 0 4 3 | | J’ai regardé un film
k09_s_shuohanyu | 你会说汉语吗 | ni hui shuo Han-yu ma | 3 4 1 4 3 0 | | Tu parles chinois ?
k09_s_yidianr | 我会说一点儿汉语 | wo hui shuo yi-dian-r Han-yu | 3 4 1 4 3 0 4 3 | | Je parle un peu chinois | Quand un collègue chinois s’étonne que tu le comprennes, dis-lui : 我会说一点儿汉语。
k09_s_zenmexie | 这个字怎么写 | zhe-ge zi zen-me xie | 4 0 4 3 0 3 | | Comment s’écrit ce caractère ?
k09_s_zenmedu | 这个字怎么读 | zhe-ge zi zen-me du | 4 0 4 3 0 2 | | Comment se lit ce caractère ?
k09_s_gongzuo | 你做什么工作 | ni zuo shen-me gong-zuo | 3 4 2 0 1 4 | | Tu fais quel travail ?
k09_s_kandianshi | 看电视 | kan dian-shi | 4 4 4 | | Regarder la télé
k09_s_yibenshu | 一本书 | yi ben shu | 4 3 1 | | Un livre
k09_s_shuijiao | 我想睡觉 | wo xiang shui-jiao | 3 3 4 4 | 2 3 4 4 | J’ai envie de dormir
'''),
 pairs=[pair(('书', 'shu', 1, 'livre'), ('树', 'shu', 4, 'arbre'))],
 chars=chars('''
看 | kàn | regarder | 目 | œil
听 | tīng | écouter | 口 | bouche
说 | shuō | parler | 讠 | parole
读 | dú | lire | 讠 | parole
写 | xiě | écrire | 冖 | couvercle
字 | zì | caractère | 子 | enfant
学 | xué | étudier | 子 | enfant
做 | zuò | faire | 亻 | personne
'''),
 convs=[conv('hsk1-activites', 'Ton week-end', '同事', 'Collègue', 'Lundi matin, un collègue te demande ce que tu as fait.', {
  'a': node('昨天你做什么了？', 'Zuótiān nǐ zuò shénme le?', 'Qu’est-ce que tu as fait hier ?', [
     o('我看了一个电影。', 'Wǒ kàn le yí ge diànyǐng.', 'J’ai regardé un film.', True, 'b'),
     o('我明天看电影。', 'Wǒ míngtiān kàn diànyǐng.', 'Demain je regarde un film.', fix='Il parle d’hier (昨天) : utilise 了 : « 我看了一个电影 ».')]),
  'b': node('你会说汉语吗？', 'Nǐ huì shuō Hànyǔ ma?', 'Tu parles chinois ?', [
     o('会一点儿，我在学习。', 'Huì yìdiǎnr, wǒ zài xuéxí.', 'Un peu, je suis en train d’apprendre.', True, 'end'),
     o('我在睡觉。', 'Wǒ zài shuìjiào.', 'Je suis en train de dormir.', fix='Il demande si tu parles chinois : « 会一点儿 » (un peu).')]),
  'end': node('你说得很好！', 'Nǐ shuō de hěn hǎo!', 'Tu le parles très bien !', end=True)})]))

# ---------------- HSK 1 · 10 ----------------
PACKS.append(dict(id='hsk1-10', file='hsk1-10-meteo-politesse.json', branch='hsk', level=1, publish=False,
 title='HSK 1 · 10 — Météo, humeur et politesse',
 desc='Le temps qu’il fait, décrire, remercier, s’excuser, poser des questions. 19 mots HSK 1 et 8 phrases pour t’en servir : le HSK 1 est complet !',
 grammar={'title': '很 + adjectif, et les questions avec 吗 / 呢',
  'explain': 'Devant un adjectif, on met presque toujours 很 (hěn) : 我很好. On n’utilise pas 是 avec un adjectif. Pour poser une question oui/non, on ajoute 吗 (ma) à la fin. Pour renvoyer la question (« et toi ? »), on ajoute 呢 (ne).',
  'examples': [ex('天气很好。', 'Tiānqì hěn hǎo.', 'Il fait beau.'), ex('你好吗？', 'Nǐ hǎo ma?', 'Tu vas bien ?'), ex('我很好，你呢？', 'Wǒ hěn hǎo, nǐ ne?', 'Je vais bien, et toi ?'), ex('我们都很高兴。', 'Wǒmen dōu hěn gāoxìng.', 'Nous sommes tous contents.')],
  'tip': 'Avec 很, ne mets pas 是 : 我很高兴, jamais 我是高兴.'},
 items=items('''
k10_tianqi | 天气 | tian-qi | 1 4 | | Temps (météo)
k10_leng | 冷 | leng | 3 | | Froid
k10_re | 热 | re | 4 | | Chaud
k10_xiayu | 下雨 | xia-yu | 4 3 | | Pleuvoir
k10_da | 大 | da | 4 | | Grand
k10_xiao | 小 | xiao | 3 | | Petit
k10_hen | 很 | hen | 3 | | Très
k10_hao | 好 | hao | 3 | | Bien, bon
k10_zenmeyang | 怎么样 | zen-me-yang | 3 0 4 | | Comment ça ? Ça va ?
k10_gou | 狗 | gou | 3 | | Chien
k10_mao | 猫 | mao | 1 | | Chat
k10_dou | 都 | dou | 1 | | Tous
k10_he | 和 | he | 2 | | Et (entre deux noms)
k10_ma | 吗 | ma | 0 | | Particule de question
k10_ne | 呢 | ne | 0 | | Et… ? (renvoyer la question)
k10_bukeqi | 不客气 | bu ke-qi | 2 4 0 | | De rien
k10_meiguanxi | 没关系 | mei guan-xi | 2 1 0 | | Ce n’est pas grave
k10_yizi | 椅子 | yi-zi | 3 0 | | Chaise
k10_zhuozi | 桌子 | zhuo-zi | 1 0 | | Table
k10_s_tianqi | 今天天气怎么样 | jin-tian tian-qi zen-me-yang | 1 1 1 4 3 0 4 | | Quel temps fait-il aujourd’hui ? | Le matin, lance la conversation : 今天天气怎么样？
k10_s_nine | 我很好，你呢 | wo hen hao ni ne | 3 3 3 3 0 | 2 2 3 3 0 | Je vais bien, et toi ?
k10_s_nihaoma | 你好吗 | ni hao ma | 3 3 0 | 2 3 0 | Tu vas bien ?
k10_s_zenmeyang | 你怎么样 | ni zen-me-yang | 3 3 0 4 | 2 3 0 4 | Et toi, comment ça va ?
k10_s_douhao | 我们都很好 | wo-men dou hen hao | 3 0 1 3 3 | 3 0 1 2 3 | Nous allons tous bien
k10_s_henre | 今天很热 | jin-tian hen re | 1 1 3 4 | | Il fait très chaud aujourd’hui
k10_s_tailengle | 太冷了 | tai leng le | 4 3 0 | | Il fait trop froid
k10_s_xiayule | 下雨了 | xia-yu le | 4 3 0 | | Il pleut | Quand il commence à pleuvoir, dis à un collègue : 下雨了！
'''),
 pairs=[pair(('猫', 'mao', 1, 'chat'), ('毛', 'mao', 2, 'poil'))],
 chars=chars('''
冷 | lěng | froid | 冫 | glace
热 | rè | chaud | 灬 | feu
雨 | yǔ | pluie | 雨 | pluie
大 | dà | grand | 大 | grand
小 | xiǎo | petit | 小 | petit
好 | hǎo | bien | 女 | femme
狗 | gǒu | chien | 犭 | animal
猫 | māo | chat | 犭 | animal
'''),
 convs=[conv('hsk1-meteo', 'Il fait chaud !', '同事', 'Collègue', 'Il fait très chaud dans l’atelier. Une collègue engage la conversation.', {
  'a': node('今天天气怎么样？', 'Jīntiān tiānqì zěnmeyàng?', 'Quel temps fait-il aujourd’hui ?', [
     o('今天很热。', 'Jīntiān hěn rè.', 'Il fait très chaud.', True, 'b'),
     o('今天星期五。', 'Jīntiān xīngqīwǔ.', 'Aujourd’hui c’est vendredi.', fix='天气 = le temps qu’il fait : « 很热 » (chaud), « 很冷 » (froid).')]),
  'b': node('北京很冷，下雨了。你喜欢下雨吗？', 'Běijīng hěn lěng, xià yǔ le. Nǐ xǐhuan xià yǔ ma?', 'À Pékin il fait froid, il pleut. Tu aimes la pluie ?', [
     o('不喜欢。你呢？', 'Bù xǐhuan. Nǐ ne?', 'Non. Et toi ?', True, 'end'),
     o('喜欢！', 'Xǐhuan!', 'Oui, j’aime !', True, 'end'),
     o('我是下雨。', 'Wǒ shì xià yǔ.', '(phrase incorrecte)', fix='Réponds avec 喜欢 (j’aime) ou 不喜欢 (je n’aime pas).')]),
  'end': node('哈哈，好的！', 'Hāhā, hǎo de!', 'Haha, d’accord !', end=True)})],
 bonus=[{'h': '恭喜', 'p': 'gōngxǐ', 'fr': 'Félicitations !', 'note': 'Tu as terminé le vocabulaire du HSK 1. 恭喜！'}]))

# ---------------- HSK 2 · 1 ----------------
PACKS.append(dict(id='hsk2-01', file='hsk2-01-famille.json', branch='hsk', level=2, publish=False,
 title='HSK 2 · 1 — Frères, sœurs et présentations',
 desc='Parler de tes frères et sœurs, de ton mari ou de ta femme, et te présenter poliment. 16 mots HSK 2 et 12 phrases pour t’en servir.',
 grammar={'title': '也 : « aussi »',
  'explain': '也 (yě) veut dire « aussi ». Il se place toujours juste avant le verbe (ou avant 很 + adjectif), jamais au début ni à la fin de la phrase. Pour dire « moi aussi », on dit 我也是 (mot à mot « moi aussi suis »).',
  'examples': [ex('我也是多哥人。', 'Wǒ yě shì Duōgē rén.', 'Je suis Togolaise aussi.'), ex('她也有一个哥哥。', 'Tā yě yǒu yí ge gēge.', 'Elle aussi a un grand frère.'), ex('我们也很高兴。', 'Wǒmen yě hěn gāoxìng.', 'Nous aussi, nous sommes contents.'), ex('——我很忙。——我也是。', '— Wǒ hěn máng. — Wǒ yě shì.', '— Je suis très occupée. — Moi aussi.')],
  'tip': 'Ne dis jamais 也我 : la personne vient d’abord, puis 也, puis le verbe. 我也去 = moi aussi j’y vais.'},
 items=items('''
h201_gege | 哥哥 | ge-ge | 1 0 | | Grand frère
h201_jiejie | 姐姐 | jie-jie | 3 0 | | Grande sœur
h201_didi | 弟弟 | di-di | 4 0 | | Petit frère
h201_meimei | 妹妹 | mei-mei | 4 0 | | Petite sœur
h201_zhangfu | 丈夫 | zhang-fu | 4 0 | | Mari
h201_qizi | 妻子 | qi-zi | 1 0 | | Épouse
h201_haizi | 孩子 | hai-zi | 2 0 | | Enfant
h201_nanren | 男人 | nan-ren | 2 2 | | Homme
h201_nvren | 女人 | nv-ren | 3 2 | | Femme
h201_nin | 您 | nin | 2 | | Vous (poli, à une seule personne)
h201_xing | 姓 | xing | 4 | | Avoir pour nom de famille
h201_jieshao | 介绍 | jie-shao | 4 4 | | Présenter
h201_dajia | 大家 | da-jia | 4 1 | | Tout le monde
h201_ye | 也 | ye | 3 | | Aussi
h201_shengri | 生日 | sheng-ri | 1 4 | | Anniversaire
h201_kuaile | 快乐 | kuai-le | 4 4 | | Joyeux, heureux
h201_s_guixing | 您贵姓 | nin gui xing | 2 4 4 | | Quel est votre nom de famille ? (poli) | Demande poliment son nom de famille à un chef chinois que tu ne connais pas : 您贵姓？
h201_s_jieshao | 我来介绍一下 | wo lai jie-shao yi-xia | 3 2 4 4 2 4 | | Je vous présente…
h201_s_shengri | 生日快乐 | sheng-ri kuai-le | 1 4 4 4 | | Joyeux anniversaire ! | Le jour de l’anniversaire d’une collègue, dis-lui : 生日快乐！
h201_s_yeshi | 我也是 | wo ye shi | 3 3 4 | 2 3 4 | Moi aussi
h201_s_ninhao | 您好 | nin hao | 2 3 | | Bonjour (poli) | Salue poliment le patron ou un client : 您好！
h201_s_dajiahao | 大家好 | da-jia hao | 4 1 3 | | Bonjour tout le monde | En arrivant à l’atelier le matin, dis : 大家好！
h201_s_xingwang | 他姓王 | ta xing Wang | 1 4 2 | | Son nom de famille est Wang
h201_s_gege | 我有一个哥哥 | wo you yi ge ge-ge | 3 3 2 0 1 0 | 2 3 2 0 1 0 | J’ai un grand frère
h201_s_jiejie | 这是我姐姐 | zhe shi wo jie-jie | 4 4 3 3 0 | 4 4 2 3 0 | C’est ma grande sœur
h201_s_meimei | 我妹妹是学生 | wo mei-mei shi xue-sheng | 3 4 0 4 2 0 | | Ma petite sœur est étudiante
h201_s_haizi | 她有两个孩子 | ta you liang ge hai-zi | 1 3 3 0 2 0 | 1 2 3 0 2 0 | Elle a deux enfants
h201_s_zhangfu | 你丈夫做什么工作 | ni zhang-fu zuo shen-me gong-zuo | 3 4 0 4 2 0 1 4 | | Que fait ton mari ?
'''),
 pairs=[pair(('妹', 'mei', 4, 'petite sœur'), ('没', 'mei', 2, 'ne… pas (avoir)')), pair(('姐', 'jie', 3, 'grande sœur'), ('介', 'jie', 4, 'présenter'))],
 chars=chars('''
哥 | gē | grand frère | 口 | bouche
姐 | jiě | grande sœur | 女 | femme
弟 | dì | petit frère | 弓 | arc
妹 | mèi | petite sœur | 女 | femme
孩 | hái | enfant | 子 | enfant
男 | nán | homme | 田 | champ
您 | nín | vous (poli) | 心 | cœur
姓 | xìng | nom de famille | 女 | femme
'''),
 convs=[conv('hsk2-famille', 'Le nouveau chef d’équipe', '新组长', 'Nouveau chef d’équipe', 'Un nouveau chef d’équipe chinois arrive. Il veut connaître tout le monde.', {
  'a': node('大家好！我姓李。你叫什么名字？', 'Dàjiā hǎo! Wǒ xìng Lǐ. Nǐ jiào shénme míngzi?', 'Bonjour à tous ! Je m’appelle Li (nom de famille). Comment tu t’appelles ?', [
     o('您好，李组长！我叫{name}。', 'Nín hǎo, Lǐ zǔzhǎng! Wǒ jiào {name}.', 'Bonjour, chef Li ! Je m’appelle {name}.', True, 'b'),
     o('我姓多哥。', 'Wǒ xìng Duōgē.', 'Mon nom de famille est Togo.', fix='姓 = le nom de famille, et 多哥 c’est ton pays ! Réponds « 我叫{name} ».')]),
  'b': node('你有孩子吗？', 'Nǐ yǒu háizi ma?', 'Tu as des enfants ?', [
     o('有，我有一个儿子。', 'Yǒu, wǒ yǒu yí ge érzi.', 'Oui, j’ai un fils.', True, 'c'),
     o('没有，我没有孩子。', 'Méiyǒu, wǒ méiyǒu háizi.', 'Non, je n’ai pas d’enfant.', True, 'c'),
     o('我是孩子。', 'Wǒ shì háizi.', 'Je suis une enfant.', fix='Il demande si tu AS des enfants : réponds avec 有 ou 没有.')]),
  'c': node('我也有一个孩子。你有哥哥姐姐吗？', 'Wǒ yě yǒu yí ge háizi. Nǐ yǒu gēge jiějie ma?', 'Moi aussi, j’ai un enfant. Tu as des grands frères ou des grandes sœurs ?', [
     o('我有一个哥哥，也有一个妹妹。', 'Wǒ yǒu yí ge gēge, yě yǒu yí ge mèimei.', 'J’ai un grand frère, et aussi une petite sœur.', True, 'end'),
     o('我有一个哥哥，我有也一个妹妹。', 'Wǒ yǒu yí ge gēge, wǒ yǒu yě yí ge mèimei.', '(erreur de place)', fix='也 se met juste AVANT le verbe : « 我也有一个妹妹 ».')]),
  'end': node('认识大家很高兴！', 'Rènshi dàjiā hěn gāoxìng!', 'Ravi de vous connaître tous !', end=True)})],
 bonus=[{'h': '兄弟姐妹', 'p': 'xiōngdì jiěmèi', 'fr': 'Frères et sœurs', 'note': 'Pour demander : 你有兄弟姐妹吗？ (Tu as des frères et sœurs ?)'}]))

# ---------------- HSK 2 · 2 ----------------
PACKS.append(dict(id='hsk2-02', file='hsk2-02-sante.json', branch='hsk', level=2, publish=False,
 title='HSK 2 · 2 — Ma journée et ma santé',
 desc='Dire quand tu te lèves, si tu es fatiguée ou malade, et expliquer pourquoi. 15 mots HSK 2 et 13 phrases pour t’en servir.',
 grammar={'title': '因为… 所以… : « parce que… donc… »',
  'explain': 'En chinois, on aime dire la cause d’abord : 因为 (yīnwèi) = parce que, puis la conséquence avec 所以 (suǒyǐ) = donc. On peut garder les deux mots dans la même phrase, ce qui est impossible en français.',
  'examples': [ex('因为我生病了，所以没去上班。', 'Yīnwèi wǒ shēngbìng le, suǒyǐ méi qù shàngbān.', 'Comme j’étais malade, je ne suis pas allée travailler.'), ex('因为很忙，所以我很累。', 'Yīnwèi hěn máng, suǒyǐ wǒ hěn lèi.', 'J’ai beaucoup de travail, donc je suis très fatiguée.'), ex('我今天很累，因为我早上五点起床。', 'Wǒ jīntiān hěn lèi, yīnwèi wǒ zǎoshang wǔ diǎn qǐchuáng.', 'Je suis fatiguée aujourd’hui, parce que je me suis levée à 5 h.')],
  'tip': 'Tu peux aussi n’utiliser qu’un seul des deux : « 因为… » tout seul, ou « …，所以… » tout seul.'},
 items=items('''
h202_qichuang | 起床 | qi-chuang | 3 2 | | Se lever (du lit)
h202_zaoshang | 早上 | zao-shang | 3 0 | | Le matin (tôt)
h202_wanshang | 晚上 | wan-shang | 3 0 | | Le soir
h202_xiaoshi | 小时 | xiao-shi | 3 2 | | Heure (durée)
h202_shijian | 时间 | shi-jian | 2 1 | | Temps, moment libre
h202_mang | 忙 | mang | 2 | | Occupé
h202_lei | 累 | lei | 4 | | Fatigué
h202_shenti | 身体 | shen-ti | 1 3 | | Corps, santé
h202_yanjing | 眼睛 | yan-jing | 3 0 | | Yeux
h202_shengbing | 生病 | sheng-bing | 1 4 | | Tomber malade
h202_yao | 药 | yao | 4 | | Médicament
h202_juede | 觉得 | jue-de | 2 0 | | Trouver, se sentir
h202_yijing | 已经 | yi-jing | 3 1 | | Déjà
h202_yinwei | 因为 | yin-wei | 1 4 | | Parce que
h202_suoyi | 所以 | suo-yi | 3 3 | 2 3 | Donc, c’est pourquoi
h202_s_lei | 我觉得很累 | wo jue-de hen lei | 3 2 0 3 4 | | Je me sens très fatiguée
h202_s_bingle | 我生病了 | wo sheng-bing le | 3 1 4 0 | | Je suis malade | Si un jour tu es malade, préviens ton chef par message : 我生病了，今天不能上班。
h202_s_shijian | 你有时间吗 | ni you shi-jian ma | 3 3 2 1 0 | 2 3 2 1 0 | Tu as un moment ? | Avant de poser une question à un collègue chinois, demande-lui d’abord : 你有时间吗？
h202_s_zaoshanghao | 早上好 | zao-shang hao | 3 0 3 | | Bonjour (le matin)
h202_s_wanshanghao | 晚上好 | wan-shang hao | 3 0 3 | | Bonsoir
h202_s_qichuang | 我早上六点起床 | wo zao-shang liu dian qi-chuang | 3 3 0 4 3 3 2 | 2 3 0 4 2 3 2 | Je me lève à six heures du matin
h202_s_henmang | 我今天很忙 | wo jin-tian hen mang | 3 1 1 3 2 | | Je suis très occupée aujourd’hui
h202_s_meishijian | 我没有时间 | wo mei-you shi-jian | 3 2 3 2 1 | | Je n’ai pas le temps
h202_s_bagexiaoshi | 八个小时 | ba ge xiao-shi | 1 0 3 2 | | Huit heures (de travail)
h202_s_yijing | 已经十点了 | yi-jing shi dian le | 3 1 2 3 0 | | Il est déjà dix heures
h202_s_shentihao | 你身体好吗 | ni shen-ti hao ma | 3 1 3 3 0 | 3 1 2 3 0 | Tu es en bonne santé ?
h202_s_yanjing | 我的眼睛很累 | wo de yan-jing hen lei | 3 0 3 0 3 4 | | J’ai les yeux fatigués
h202_s_chiyao | 吃药 | chi yao | 1 4 | | Prendre un médicament
'''),
 pairs=[pair(('时', 'shi', 2, 'moment'), ('是', 'shi', 4, 'être')), pair(('眼', 'yan', 3, 'œil'), ('颜', 'yan', 2, 'couleur'))],
 chars=chars('''
床 | chuáng | lit | 广 | abri
早 | zǎo | tôt | 日 | soleil
晚 | wǎn | soir, tard | 日 | soleil
忙 | máng | occupé | 忄 | cœur
累 | lèi | fatigué | 糸 | soie
体 | tǐ | corps | 亻 | personne
眼 | yǎn | œil | 目 | œil
药 | yào | médicament | 艹 | herbe
'''),
 convs=[conv('hsk2-sante', 'Pas en forme aujourd’hui', '组长', 'Chef d’équipe', 'Ce matin, ton chef d’équipe voit que tu n’as pas l’air bien.', {
  'a': node('你怎么了？身体不好吗？', 'Nǐ zěnme le? Shēntǐ bù hǎo ma?', 'Qu’est-ce qui ne va pas ? Tu ne te sens pas bien ?', [
     o('我生病了，觉得很累。', 'Wǒ shēngbìng le, juéde hěn lèi.', 'Je suis malade, je me sens très fatiguée.', True, 'b'),
     o('我很忙。', 'Wǒ hěn máng.', 'Je suis très occupée.', fix='Il demande si tu te sens mal. Si tu es malade, dis « 我生病了 ».')]),
  'b': node('你吃药了吗？', 'Nǐ chī yào le ma?', 'Tu as pris un médicament ?', [
     o('已经吃了。', 'Yǐjīng chī le.', 'Oui, déjà.', True, 'c'),
     o('还没有。', 'Hái méiyǒu.', 'Pas encore.', True, 'c'),
     o('我吃饭了。', 'Wǒ chī fàn le.', 'J’ai mangé.', fix='药 (yào) = médicament, 饭 (fàn) = repas. Réponds « 已经吃了 » (déjà pris).')]),
  'c': node('因为你生病了，所以今天下午休息吧。', 'Yīnwèi nǐ shēngbìng le, suǒyǐ jīntiān xiàwǔ xiūxi ba.', 'Comme tu es malade, repose-toi cet après-midi.', [
     o('谢谢组长！', 'Xièxie zǔzhǎng!', 'Merci, chef !', True, 'end'),
     o('不客气！', 'Bú kèqi!', 'De rien !', fix='C’est toi qui remercies : « 谢谢组长！ ». 不客气 = de rien.')]),
  'end': node('不客气，明天见！', 'Bú kèqi, míngtiān jiàn!', 'De rien, à demain !', end=True)})],
 bonus=[{'h': '多喝水', 'p': 'duō hē shuǐ', 'fr': 'Bois beaucoup d’eau', 'note': 'Le conseil que les Chinois donnent pour presque tous les petits problèmes de santé !'}]))

# ---------------- HSK 2 · 3 ----------------
PACKS.append(dict(id='hsk2-03', file='hsk2-03-comparer.json', branch='hsk', level=2, publish=False,
 title='HSK 2 · 3 — Prix, couleurs et comparaisons',
 desc='Vendre et acheter, dire les couleurs, les grands prix, et comparer deux choses. 16 mots HSK 2 et 12 phrases pour t’en servir.',
 grammar={'title': '比 : comparer deux choses',
  'explain': 'Pour dire « A est plus … que B », on dit : A 比 (bǐ) B + adjectif. 这双比那双贵 = celle-ci est plus chère que celle-là. L’adjectif ne change pas et se met tout à la fin.',
  'examples': [ex('这双鞋比那双贵。', 'Zhè shuāng xié bǐ nà shuāng guì.', 'Cette paire est plus chère que celle-là.'), ex('今天比昨天热。', 'Jīntiān bǐ zuótiān rè.', 'Aujourd’hui il fait plus chaud qu’hier.'), ex('他比我忙。', 'Tā bǐ wǒ máng.', 'Il est plus occupé que moi.'), ex('黑的比白的便宜多了。', 'Hēi de bǐ bái de piányi duō le.', 'Le noir est beaucoup moins cher que le blanc.')],
  'tip': 'Avec 比, ne mets jamais 很 : 他比我忙, pas 他比我很忙. Pour « beaucoup plus », ajoute 多了 à la fin.'},
 items=items('''
h203_mai | 卖 | mai | 4 | | Vendre
h203_gui | 贵 | gui | 4 | | Cher
h203_pianyi | 便宜 | pian-yi | 2 0 | | Pas cher, bon marché
h203_yuan | 元 | yuan | 2 | | Yuan (monnaie, à l’écrit)
h203_bai | 百 | bai | 3 | | Cent
h203_qian | 千 | qian | 1 | | Mille
h203_jian | 件 | jian | 4 | | Classificateur des vêtements et des affaires
h203_zhang | 张 | zhang | 1 | | Classificateur des choses plates (papier, billet)
h203_gongjin | 公斤 | gong-jin | 1 1 | | Kilo
h203_yanse | 颜色 | yan-se | 2 4 | | Couleur
h203_bai2 | 白 | bai | 2 | | Blanc
h203_hei | 黑 | hei | 1 | | Noir
h203_hong | 红 | hong | 2 | | Rouge
h203_xin | 新 | xin | 1 | | Neuf, nouveau
h203_chuan | 穿 | chuan | 1 | | Porter (vêtements, chaussures)
h203_bi | 比 | bi | 3 | | Plus… que (comparer)
h203_s_bi | 这件比那件便宜 | zhe jian bi na jian pian-yi | 4 4 3 4 4 2 0 | | Celui-ci est moins cher que celui-là
h203_s_heise | 有没有黑色的 | you mei you hei-se de | 3 2 3 1 4 0 | | Vous l’avez en noir ? | Dans une boutique, demande une autre couleur : 有没有黑色的？ (ou 红色的, 白色的)
h203_s_hao | 我穿三十八号 | wo chuan san-shi-ba hao | 3 1 1 2 1 4 | | Je chausse du 38 | Au magasin de chaussures, donne ta pointure en chinois : 我穿…号。
h203_s_yibaiyuan | 一百元 | yi-bai yuan | 4 3 2 | | Cent yuans
h203_s_yiqiankuai | 一千块 | yi-qian kuai | 4 1 4 | | Mille yuans
h203_s_zenmemai | 这个怎么卖 | zhe-ge zen-me mai | 4 0 3 0 4 | | Ça se vend comment ? (le prix) | Au marché, montre un produit et demande : 这个怎么卖？
h203_s_lianggongjin | 两公斤 | liang gong-jin | 3 1 1 | | Deux kilos
h203_s_shenmeyanse | 什么颜色 | shen-me yan-se | 2 0 2 4 | | Quelle couleur ?
h203_s_baise | 白色的鞋 | bai-se de xie | 2 4 0 2 | | Des chaussures blanches
h203_s_xinde | 这双鞋是新的 | zhe shuang xie shi xin de | 4 1 2 4 1 0 | | Cette paire est neuve
h203_s_zhuozi | 一张桌子 | yi zhang zhuo-zi | 4 1 1 0 | | Une table
h203_s_bizuotian | 今天比昨天热 | jin-tian bi zuo-tian re | 1 1 3 2 1 4 | | Aujourd’hui, il fait plus chaud qu’hier
'''),
 pairs=[pair(('买', 'mai', 3, 'acheter'), ('卖', 'mai', 4, 'vendre')), pair(('白', 'bai', 2, 'blanc'), ('百', 'bai', 3, 'cent'))],
 chars=chars('''
卖 | mài | vendre | 十 | dix
贵 | guì | cher | 贝 | coquillage
元 | yuán | yuan | 儿 | jambes
件 | jiàn | pièce, article | 亻 | personne
张 | zhāng | feuille | 弓 | arc
颜 | yán | couleur, visage | 页 | tête
黑 | hēi | noir | 黑 | noir
新 | xīn | nouveau | 斤 | hache
'''),
 convs=[conv('hsk2-comparer', 'Des chaussures pour toi', '店员', 'Vendeuse', 'Pour une fois, c’est toi qui achètes des chaussures, dans un magasin tenu par une Chinoise.', {
  'a': node('你好，你想买什么？', 'Nǐ hǎo, nǐ xiǎng mǎi shénme?', 'Bonjour, qu’est-ce que tu veux acheter ?', [
     o('我想买一双鞋。', 'Wǒ xiǎng mǎi yì shuāng xié.', 'Je voudrais acheter une paire de chaussures.', True, 'b'),
     o('我想卖一双鞋。', 'Wǒ xiǎng mài yì shuāng xié.', 'Je voudrais vendre une paire de chaussures.', fix='卖 (mài, 4e ton) = vendre. Acheter, c’est 买 (mǎi, 3e ton) : « 我想买一双鞋 ».')]),
  'b': node('你穿多少号？', 'Nǐ chuān duōshao hào?', 'Tu fais quelle pointure ?', [
     o('我穿三十八号。', 'Wǒ chuān sānshíbā hào.', 'Je chausse du 38.', True, 'c'),
     o('我三十八岁。', 'Wǒ sānshíbā suì.', 'J’ai 38 ans.', fix='号 = la pointure (ou la taille). 岁, c’est l’âge ! « 我穿三十八号 ».')]),
  'c': node('这双白的三百元，那双黑的两百元。', 'Zhè shuāng bái de sānbǎi yuán, nà shuāng hēi de liǎngbǎi yuán.', 'Celle-ci, la blanche, fait 300 yuans ; celle-là, la noire, 200 yuans.', [
     o('黑的比白的便宜，我要黑的。', 'Hēi de bǐ bái de piányi, wǒ yào hēi de.', 'La noire est moins chère que la blanche, je prends la noire.', True, 'end'),
     o('白的比黑的便宜。', 'Bái de bǐ hēi de piányi.', 'La blanche est moins chère que la noire.', fix='300 c’est plus que 200 : c’est la noire qui est moins chère. « 黑的比白的便宜 ».')]),
  'end': node('好的，这双是新的。给你！', 'Hǎo de, zhè shuāng shì xīn de. Gěi nǐ!', 'D’accord, celle-ci est neuve. Voilà !', end=True)})],
 bonus=[{'h': '物美价廉', 'p': 'wùměi jiàlián', 'fr': 'Bonne qualité, petit prix', 'note': 'Ce que tout le monde cherche au marché ! Les vendeurs l’écrivent souvent sur leurs pancartes.'}]))

# ---------------- HSK 2 · 4 ----------------
PACKS.append(dict(id='hsk2-04', file='hsk2-04-chemin.json', branch='hsk', level=2, publish=False,
 title='HSK 2 · 4 — Trouver son chemin',
 desc='Dire si c’est loin ou près, à gauche ou à droite, et expliquer un trajet. 16 mots HSK 2 et 11 phrases pour t’en servir.',
 grammar={'title': '离 et 从… 到… : la distance et le trajet',
  'explain': 'Pour la distance entre deux endroits, on dit : A 离 (lí) B 很远 / 很近. 我家离工厂很近 = ma maison est près de l’usine. Pour un trajet ou une durée, du début jusqu’à la fin, on dit : 从 (cóng) A 到 (dào) B.',
  'examples': [ex('我家离工厂很近。', 'Wǒ jiā lí gōngchǎng hěn jìn.', 'Ma maison est près de l’usine.'), ex('机场离这儿很远。', 'Jīchǎng lí zhèr hěn yuǎn.', 'L’aéroport est loin d’ici.'), ex('从我家到工厂走路十分钟。', 'Cóng wǒ jiā dào gōngchǎng zǒulù shí fēnzhōng.', 'De chez moi à l’usine, il faut dix minutes à pied.'), ex('我们从八点工作到五点。', 'Wǒmen cóng bā diǎn gōngzuò dào wǔ diǎn.', 'Nous travaillons de 8 h à 17 h.')],
  'tip': '离 = la distance, sans mouvement. 从…到… = un mouvement ou une durée, du départ à l’arrivée.'},
 items=items('''
h204_li | 离 | li | 2 | | À… de (distance)
h204_yuan | 远 | yuan | 3 | | Loin
h204_jin | 近 | jin | 4 | | Près
h204_lu | 路 | lu | 4 | | Route, chemin
h204_zou | 走 | zou | 3 | | Marcher, partir
h204_dao | 到 | dao | 4 | | Arriver ; jusqu’à
h204_cong | 从 | cong | 2 | | Depuis, à partir de
h204_zuobian | 左边 | zuo-bian | 3 1 | | À gauche
h204_youbian | 右边 | you-bian | 4 1 | | À droite
h204_pangbian | 旁边 | pang-bian | 2 1 | | À côté
h204_men | 门 | men | 2 | | Porte
h204_gongjiao | 公共汽车 | gong-gong qi-che | 1 4 4 1 | | Bus
h204_zixingche | 自行车 | zi-xing-che | 4 2 1 | | Vélo
h204_piao | 票 | piao | 4 | | Billet, ticket
h204_binguan | 宾馆 | bin-guan | 1 3 | | Hôtel
h204_fangjian | 房间 | fang-jian | 2 1 | | Chambre, pièce
h204_s_li | 你家离工厂远吗 | ni jia li gong-chang yuan ma | 3 1 2 1 3 3 0 | 3 1 2 1 2 3 0 | Ta maison est loin de l’usine ? | À la pause, demande à un collègue : 你家离工厂远吗？
h204_s_cong | 从家到工厂 | cong jia dao gong-chang | 2 1 4 1 3 | | De la maison jusqu’à l’usine
h204_s_zoulu | 走路十分钟 | zou-lu shi fen-zhong | 3 4 2 1 1 | | Dix minutes à pied | Explique à un collègue ton trajet du matin : 从家到工厂走路…分钟。
h204_s_buyuan | 不远，很近 | bu yuan hen jin | 4 3 3 4 | 4 2 3 4 | Pas loin, tout près
h204_s_zuobian | 在左边 | zai zuo-bian | 4 3 1 | | C’est à gauche
h204_s_youbian | 在右边 | zai you-bian | 4 4 1 | | C’est à droite
h204_s_pangbian | 在商店旁边 | zai shang-dian pang-bian | 4 1 4 2 1 | | À côté de la boutique
h204_s_zenmezou | 去医院怎么走 | qu yi-yuan zen-me zou | 4 1 4 3 0 3 | | Pour aller à l’hôpital, c’est par où ?
h204_s_gongjiao | 我坐公共汽车上班 | wo zuo gong-gong qi-che shang-ban | 3 4 1 4 4 1 4 1 | | Je vais au travail en bus
h204_s_maipiao | 买票 | mai piao | 3 4 | | Acheter un billet
h204_s_daole | 到了 | dao le | 4 0 | | On est arrivés
'''),
 pairs=[pair(('近', 'jin', 4, 'près'), ('今', 'jin', 1, 'aujourd’hui')), pair(('远', 'yuan', 3, 'loin'), ('元', 'yuan', 2, 'yuan'))],
 chars=chars('''
远 | yuǎn | loin | 辶 | marche
近 | jìn | près | 辶 | marche
路 | lù | route | 足 | pied
走 | zǒu | marcher | 走 | marcher
左 | zuǒ | gauche | 工 | travail
右 | yòu | droite | 口 | bouche
门 | mén | porte | 门 | porte
车 | chē | véhicule | 车 | char
'''),
 convs=[conv('hsk2-chemin', 'Le chemin de l’hôtel', '客人', 'Visiteur', 'Un visiteur chinois sort de l’usine. Il cherche son hôtel.', {
  'a': node('请问，宾馆离这儿远吗？', 'Qǐngwèn, bīnguǎn lí zhèr yuǎn ma?', 'Excuse-moi, l’hôtel est loin d’ici ?', [
     o('不远，很近。', 'Bù yuǎn, hěn jìn.', 'Non, c’est tout près.', True, 'b'),
     o('我不在宾馆。', 'Wǒ bú zài bīnguǎn.', 'Je ne suis pas à l’hôtel.', fix='Il demande si c’est loin : réponds « 很近 » (près) ou « 很远 » (loin).')]),
  'b': node('怎么走？', 'Zěnme zǒu?', 'Comment j’y vais ?', [
     o('宾馆在商店旁边。', 'Bīnguǎn zài shāngdiàn pángbiān.', 'L’hôtel est à côté du magasin.', True, 'c'),
     o('宾馆在左边。', 'Bīnguǎn zài zuǒbian.', 'L’hôtel est à gauche.', True, 'c'),
     o('我坐公共汽车。', 'Wǒ zuò gōnggòng qìchē.', 'Je prends le bus.', fix='Il demande le chemin vers l’hôtel : « 宾馆在商店旁边 » (à côté du magasin).')]),
  'c': node('走路要多长时间？', 'Zǒulù yào duō cháng shíjiān?', 'Ça prend combien de temps à pied ?', [
     o('走路五分钟。', 'Zǒulù wǔ fēnzhōng.', 'Cinq minutes à pied.', True, 'end'),
     o('五点。', 'Wǔ diǎn.', 'Cinq heures.', fix='Il demande une durée : « 五分钟 » (cinq minutes). 五点, c’est l’heure qu’il est.')]),
  'end': node('太好了，谢谢你！', 'Tài hǎo le, xièxie nǐ!', 'Super, merci !', end=True)})],
 bonus=[{'h': '一路平安', 'p': 'yílù píng’ān', 'fr': 'Bon voyage', 'note': 'Mot à mot « tout le chemin en paix ». À dire à quelqu’un qui part loin.'}]))

# ---------------- HSK 2 · 5 ----------------
PACKS.append(dict(id='hsk2-05', file='hsk2-05-comprendre.json', branch='hsk', level=2, publish=False,
 title='HSK 2 · 5 — Comprendre et s’entraider',
 desc='Demander, répondre, dire que tu as compris (ou pas), aider un collègue. 16 mots HSK 2 et 12 phrases pour t’en servir.',
 grammar={'title': '正在 : « être en train de »',
  'explain': 'Pour dire qu’une action se passe en ce moment, mets 正在 (zhèngzài) juste avant le verbe. On peut ajouter 呢 (ne) à la fin : c’est plus naturel à l’oral. 我正在工作 = je suis en train de travailler.',
  'examples': [ex('我正在工作。', 'Wǒ zhèngzài gōngzuò.', 'Je suis en train de travailler.'), ex('他正在吃饭呢。', 'Tā zhèngzài chī fàn ne.', 'Il est en train de manger.'), ex('你正在做什么？', 'Nǐ zhèngzài zuò shénme?', 'Qu’est-ce que tu es en train de faire ?'), ex('组长正在找你。', 'Zǔzhǎng zhèngzài zhǎo nǐ.', 'Le chef d’équipe te cherche.')],
  'tip': 'À l’oral, on dit souvent juste 在 : 我在工作 veut dire la même chose.'},
 items=items('''
h205_bangzhu | 帮助 | bang-zhu | 1 4 | | Aider, aide
h205_gaosu | 告诉 | gao-su | 4 0 | | Dire à, informer
h205_wen | 问 | wen | 4 | | Demander (poser une question)
h205_huida | 回答 | hui-da | 2 2 | | Répondre
h205_dong | 懂 | dong | 3 | | Comprendre
h205_zhidao | 知道 | zhi-dao | 1 4 | | Savoir
h205_yisi | 意思 | yi-si | 4 0 | | Sens, signification
h205_zhunbei | 准备 | zhun-bei | 3 4 | | Préparer
h205_kaishi | 开始 | kai-shi | 1 3 | | Commencer
h205_wan | 完 | wan | 2 | | Finir (après un verbe : 做完)
h205_deng | 等 | deng | 3 | | Attendre
h205_zhao | 找 | zhao | 3 | | Chercher
h205_gei | 给 | gei | 3 | | Donner ; à, pour (quelqu’un)
h205_zhengzai | 正在 | zheng-zai | 4 4 | | Être en train de
h205_shiqing | 事情 | shi-qing | 4 0 | | Affaire, chose à faire
h205_cuo | 错 | cuo | 4 | | Faux, erreur
h205_s_yisi | 这是什么意思 | zhe shi shen-me yi-si | 4 4 2 0 4 0 | | Qu’est-ce que ça veut dire ? | Quand un collègue dit un mot que tu ne connais pas, demande-lui : 这是什么意思？
h205_s_deng | 请等一下 | qing deng yi-xia | 3 3 2 4 | 2 3 2 4 | Attends un instant, s’il te plaît
h205_s_bang | 我来帮你 | wo lai bang ni | 3 2 1 3 | | Je vais t’aider | Quand une collègue a trop de travail, propose-lui : 我来帮你！
h205_s_tingbudong | 我听不懂 | wo ting bu dong | 3 1 0 3 | | Je ne comprends pas (ce que j’entends) | Si un collègue parle trop vite, dis-lui : 我听不懂，请再说一遍。
h205_s_dongle | 我懂了 | wo dong le | 3 3 0 | 2 3 0 | J’ai compris
h205_s_buzhidao | 我不知道 | wo bu zhi-dao | 3 4 1 4 | | Je ne sais pas
h205_s_gaosuwo | 请告诉我 | qing gao-su wo | 3 4 0 3 | | Dis-moi, s’il te plaît
h205_s_zhaoshei | 你找谁 | ni zhao shei | 3 3 2 | 2 3 2 | Tu cherches qui ?
h205_s_geini | 给你 | gei ni | 3 3 | 2 3 | Tiens, voilà
h205_s_kaishi | 开始工作 | kai-shi gong-zuo | 1 3 1 4 | | Commencer le travail
h205_s_zhunbeihao | 准备好了 | zhun-bei hao le | 3 4 3 0 | | C’est prêt
h205_s_cuole | 错了 | cuo le | 4 0 | | C’est faux
'''),
 pairs=[pair(('问', 'wen', 4, 'demander'), ('文', 'wen', 2, 'écriture')), pair(('懂', 'dong', 3, 'comprendre'), ('东', 'dong', 1, 'est'))],
 chars=chars('''
帮 | bāng | aider | 巾 | tissu
告 | gào | annoncer | 口 | bouche
问 | wèn | demander | 门 | porte
答 | dá | répondre | 竹 | bambou
懂 | dǒng | comprendre | 忄 | cœur
知 | zhī | savoir | 矢 | flèche
完 | wán | finir | 宀 | toit
错 | cuò | erreur | 钅 | métal
'''),
 convs=[conv('hsk2-comprendre', 'Une consigne pas claire', '组长', 'Chef d’équipe', 'Ton chef d’équipe passe à ton poste et te donne une consigne.', {
  'a': node('{name}，你正在做什么？', '{name}, nǐ zhèngzài zuò shénme?', '{name}, qu’est-ce que tu es en train de faire ?', [
     o('我正在检查鞋。', 'Wǒ zhèngzài jiǎnchá xié.', 'Je suis en train de contrôler les chaussures.', True, 'b'),
     o('我是检查。', 'Wǒ shì jiǎnchá.', '(phrase incorrecte)', fix='Pour dire ce que tu fais en ce moment : « 我正在 + verbe », par exemple « 我正在检查鞋 ».')]),
  'b': node('好。做完了告诉我。', 'Hǎo. Zuò wán le gàosu wǒ.', 'Bien. Quand tu as fini, dis-le-moi.', [
     o('好的，我知道了。', 'Hǎo de, wǒ zhīdào le.', 'D’accord, c’est noté.', True, 'c'),
     o('对不起，我不懂。“告诉”是什么意思？', 'Duìbuqǐ, wǒ bù dǒng. “Gàosu” shì shénme yìsi?', 'Pardon, je ne comprends pas. Que veut dire « gàosu » ?', True, 'b2')]),
  'b2': node('“告诉”就是“说”。做完了跟我说。', '“Gàosu” jiùshì “shuō”. Zuò wán le gēn wǒ shuō.', '« Gàosu », c’est comme « dire ». Quand tu as fini, tu me le dis.', [
     o('懂了，谢谢！', 'Dǒng le, xièxie!', 'Compris, merci !', True, 'c')], coach='Bravo : demander 什么意思 quand on ne comprend pas, c’est la meilleure façon d’apprendre.'),
  'c': node('还有一件事情：你帮我找一下胶水。', 'Hái yǒu yí jiàn shìqing: nǐ bāng wǒ zhǎo yíxià jiāoshuǐ.', 'Autre chose : aide-moi à trouver la colle.', [
     o('好，请等一下。', 'Hǎo, qǐng děng yíxià.', 'D’accord, un instant.', True, 'end'),
     o('好，请找一下。', 'Hǎo, qǐng zhǎo yíxià.', 'D’accord, cherche un peu.', fix='C’est toi qui vas chercher la colle : « 好，请等一下 » (un instant).')]),
  'end': node('谢谢你的帮助！', 'Xièxie nǐ de bāngzhù!', 'Merci pour ton aide !', end=True)})],
 bonus=[{'h': '不懂就问', 'p': 'bù dǒng jiù wèn', 'fr': 'Si tu ne comprends pas, demande', 'note': 'Une phrase que les chefs chinois aiment bien : poser des questions, c’est bien travailler.'}]))

# ---------------- HSK 2 · 6 ----------------
PACKS.append(dict(id='hsk2-06', file='hsk2-06-loisirs.json', branch='hsk', level=2, publish=False,
 title='HSK 2 · 6 — Sport et loisirs',
 desc='Dire ce que tu aimes faire, proposer une sortie, parler de tes rêves de voyage. 14 mots HSK 2 et 13 phrases pour t’en servir.',
 grammar={'title': '吧 : proposer ou demander l’accord',
  'explain': '吧 (ba) à la fin d’une phrase la rend plus douce : c’est une proposition, pas un ordre. 我们走吧 = « allons-y ! », 一起去吧 = « on y va ensemble ? ». Pour accepter, réponds 好啊 (hǎo a) ou 好吧 (hǎo ba).',
  'examples': [ex('我们一起去吧！', 'Wǒmen yìqǐ qù ba!', 'Allons-y ensemble !'), ex('星期六去玩吧。', 'Xīngqīliù qù wán ba.', 'Samedi, allons nous amuser.'), ex('你是多哥人吧？', 'Nǐ shì Duōgē rén ba?', 'Tu es Togolaise, je crois ?'), ex('好吧，我也去。', 'Hǎo ba, wǒ yě qù.', 'Bon, d’accord, j’y vais aussi.')],
  'tip': '一起 (ensemble) se place avant le verbe : 我们一起吃饭 = mangeons ensemble.'},
 items=items('''
h206_yundong | 运动 | yun-dong | 4 4 | | Faire du sport, sport
h206_paobu | 跑步 | pao-bu | 3 4 | | Courir, faire un footing
h206_youyong | 游泳 | you-yong | 2 3 | | Nager
h206_lanqiu | 打篮球 | da lan-qiu | 3 2 2 | | Jouer au basket
h206_zuqiu | 踢足球 | ti zu-qiu | 1 2 2 | | Jouer au foot
h206_changge | 唱歌 | chang-ge | 4 1 | | Chanter
h206_tiaowu | 跳舞 | tiao-wu | 4 3 | | Danser
h206_lvyou | 旅游 | lv-you | 3 2 | | Voyager (pour le plaisir)
h206_wan | 玩 | wan | 2 | | S’amuser, jouer
h206_yiqi | 一起 | yi-qi | 4 3 | | Ensemble
h206_ba | 吧 | ba | 0 | | (proposition : « …, d’accord ? »)
h206_xiwang | 希望 | xi-wang | 1 4 | | Espérer
h206_zui | 最 | zui | 4 | | Le plus
h206_feichang | 非常 | fei-chang | 1 2 | | Très, extrêmement
h206_s_yiqiqu | 我们一起去吧 | wo-men yi-qi qu ba | 3 0 4 3 4 0 | | Allons-y ensemble ! | Le samedi, propose à une collègue : 我们一起去吧！
h206_s_shenmeyundong | 你喜欢什么运动 | ni xi-huan shen-me yun-dong | 3 3 0 2 0 4 4 | 2 3 0 2 0 4 4 | Quel sport tu aimes ?
h206_s_paobu | 我喜欢跑步 | wo xi-huan pao-bu | 3 3 0 3 4 | 2 3 0 3 4 | J’aime courir
h206_s_huiyouyong | 你会游泳吗 | ni hui you-yong ma | 3 4 2 3 0 | | Tu sais nager ?
h206_s_buhuiyouyong | 我不会游泳 | wo bu hui you-yong | 3 2 4 2 3 | | Je ne sais pas nager
h206_s_tizuqiu | 我们去踢足球吧 | wo-men qu ti zu-qiu ba | 3 0 4 1 2 2 0 | | On va jouer au foot ?
h206_s_zuixihuan | 我最喜欢唱歌 | wo zui xi-huan chang-ge | 3 4 3 0 4 1 | | Ce que j’aime le plus, c’est chanter
h206_s_quwan | 星期六去玩吧 | xing-qi-liu qu wan ba | 1 1 4 4 2 0 | | Samedi, allons nous amuser
h206_s_feichanghao | 非常好 | fei-chang hao | 1 2 3 | | Très bien !
h206_s_lvyou | 我希望去中国旅游 | wo xi-wang qu Zhong-guo lv-you | 3 1 4 4 1 2 3 2 | | J’espère voyager en Chine
h206_s_yiqichifan | 一起吃饭吧 | yi-qi chi fan ba | 4 3 1 4 0 | | Mangeons ensemble
h206_s_lanqiulei | 打篮球很累 | da lan-qiu hen lei | 3 2 2 3 4 | | Le basket, c’est fatigant
h206_s_haoa | 好啊 | hao a | 3 0 | | Avec plaisir, d’accord !
'''),
 pairs=[pair(('歌', 'ge', 1, 'chanson'), ('个', 'ge', 4, 'classificateur (一个)')), pair(('玩', 'wan', 2, 's’amuser'), ('晚', 'wan', 3, 'soir, tard'))],
 chars=chars('''
运 | yùn | transporter, bouger | 辶 | marche
动 | dòng | bouger | 力 | force
跑 | pǎo | courir | 足 | pied
游 | yóu | nager, voyager | 氵 | eau
球 | qiú | ballon | 王 | jade
唱 | chàng | chanter | 口 | bouche
起 | qǐ | se lever | 走 | marcher
最 | zuì | le plus | 曰 | dire
'''),
 convs=[conv('hsk2-loisirs', 'Que fais-tu dimanche ?', '小陈', 'Collègue', 'Vendredi soir, à la sortie de l’usine. Une collègue chinoise te parle du week-end.', {
  'a': node('星期天你做什么？', 'Xīngqītiān nǐ zuò shénme?', 'Qu’est-ce que tu fais dimanche ?', [
     o('我想去跑步。你呢？', 'Wǒ xiǎng qù pǎobù. Nǐ ne?', 'J’ai envie d’aller courir. Et toi ?', True, 'b'),
     o('我是跑步。', 'Wǒ shì pǎobù.', '(phrase mal construite)', fix='Pas de 是 devant une action : « 我想去跑步 ».')]),
  'b': node('我喜欢游泳。我们一起去游泳吧！', 'Wǒ xǐhuan yóuyǒng. Wǒmen yìqǐ qù yóuyǒng ba!', 'Moi, j’aime nager. Allons nager ensemble !', [
     o('我不会游泳……我们去唱歌吧！', 'Wǒ bú huì yóuyǒng… Wǒmen qù chànggē ba!', 'Je ne sais pas nager… Allons chanter !', True, 'c'),
     o('好啊，一起去吧！', 'Hǎo a, yìqǐ qù ba!', 'Avec plaisir, allons-y ensemble !', True, 'c'),
     o('一起我们去吧。', 'Yìqǐ wǒmen qù ba.', '(phrase mal construite)', fix='一起 se place juste avant le verbe : « 我们一起去吧 ».')]),
  'c': node('好啊！我最喜欢唱歌。几点去？', 'Hǎo a! Wǒ zuì xǐhuan chànggē. Jǐ diǎn qù?', 'Super ! Chanter, c’est ce que je préfère. On y va à quelle heure ?', [
     o('下午三点吧。', 'Xiàwǔ sān diǎn ba.', 'Trois heures de l’après-midi, d’accord ?', True, 'end'),
     o('我最喜欢下午。', 'Wǒ zuì xǐhuan xiàwǔ.', 'Je préfère l’après-midi.', fix='Elle demande l’heure : réponds avec l’heure, « 下午三点吧 ».')]),
  'end': node('好，星期天见！', 'Hǎo, xīngqītiān jiàn!', 'D’accord, à dimanche !', end=True)})],
 bonus=[{'h': '生命在于运动', 'p': 'shēngmìng zàiyú yùndòng', 'fr': 'La vie, c’est le mouvement', 'note': 'Dicton chinois très connu pour encourager à faire du sport.'}]))

# ---------------- HSK 2 · 7 ----------------
PACKS.append(dict(id='hsk2-07', file='hsk2-07-temps-qui-passe.json', branch='hsk', level=2, publish=False,
 title='HSK 2 · 7 — Le temps qu’il fait, le temps qui passe',
 desc='Parler du beau temps et de la neige, dire « déjà une fois », « la première fois », « chaque jour ». 14 mots HSK 2 et 14 phrases pour t’en servir.',
 grammar={'title': '过 : « déjà… une fois » (l’expérience)',
  'explain': 'Pour dire qu’on a déjà vécu quelque chose, mets 过 (guo) juste après le verbe : 我去过中国 = je suis déjà allée en Chine. Pour dire « jamais », mets 没 (méi) devant le verbe, et garde 过 : 我没去过 = je n’y suis jamais allée.',
  'examples': [ex('我去过北京。', 'Wǒ qù guo Běijīng.', 'Je suis déjà allée à Pékin.'), ex('你吃过饺子吗？', 'Nǐ chī guo jiǎozi ma?', 'Tu as déjà mangé des raviolis chinois ?'), ex('我没见过雪。', 'Wǒ méi jiàn guo xuě.', 'Je n’ai jamais vu la neige.'), ex('这是我第一次来。', 'Zhè shì wǒ dì-yī cì lái.', 'C’est la première fois que je viens.')],
  'tip': 'Avec 过, on dit toujours 没, jamais 不 : 我没去过 (et pas 我不去过).'},
 items=items('''
h207_qing | 晴 | qing | 2 | | Ensoleillé, beau temps
h207_yin | 阴 | yin | 1 | | Couvert, nuageux
h207_xue | 雪 | xue | 3 | | Neige
h207_qunian | 去年 | qu-nian | 4 2 | | L’année dernière
h207_mei | 每 | mei | 3 | | Chaque
h207_ci | 次 | ci | 4 | | Fois
h207_diyi | 第一 | di-yi | 4 1 | | Premier, premièrement
h207_guo | 过 | guo | 0 | | (déjà fait, une fois : 去过)
h207_ling | 零 | ling | 2 | | Zéro
h207_zhen | 真 | zhen | 1 | | Vraiment
h207_chang | 长 | chang | 2 | | Long
h207_gao | 高 | gao | 1 | | Grand, haut
h207_kuai | 快 | kuai | 4 | | Rapide, vite
h207_man | 慢 | man | 4 | | Lent, lentement
h207_s_qingtian | 今天是晴天 | jin-tian shi qing-tian | 1 1 4 2 1 | | Aujourd’hui, il fait beau
h207_s_yintian | 明天是阴天 | ming-tian shi yin-tian | 2 1 4 1 1 | | Demain, le temps sera couvert
h207_s_jianguoxue | 你见过雪吗 | ni jian guo xue ma | 3 4 0 3 0 | | Tu as déjà vu la neige ?
h207_s_meijianguo | 我没见过雪 | wo mei jian guo xue | 3 2 4 0 3 | | Je n’ai jamais vu la neige
h207_s_quguo | 你去过中国吗 | ni qu guo Zhong-guo ma | 3 4 0 1 2 0 | | Tu es déjà allée en Chine ?
h207_s_meitian | 我每天六点起床 | wo mei-tian liu dian qi-chuang | 3 3 1 4 3 3 2 | 2 3 1 4 2 3 2 | Je me lève à six heures tous les jours
h207_s_sanci | 一个星期去三次 | yi ge xing-qi qu san ci | 2 0 1 1 4 1 4 | | Trois fois par semaine
h207_s_diyici | 第一次 | di-yi ci | 4 1 4 | | La première fois
h207_s_diyicilai | 这是我第一次来 | zhe shi wo di-yi ci lai | 4 4 3 4 1 4 2 | | C’est la première fois que je viens
h207_s_qunian | 我去年开始工作 | wo qu-nian kai-shi gong-zuo | 3 4 2 1 3 1 4 | | J’ai commencé à travailler l’année dernière
h207_s_yibailingwu | 一百零五 | yi-bai ling wu | 4 3 2 3 | | Cent cinq (105)
h207_s_nizhenhao | 你真好 | ni zhen hao | 3 1 3 | | Tu es vraiment gentille ! | Quand une collègue t’aide, dis-lui : 你真好！
h207_s_taimanle | 太慢了 | tai man le | 4 4 0 | | C’est trop lent
h207_s_tahengao | 他很高 | ta hen gao | 1 3 1 | | Il est grand
h207_s_taichang | 时间太长了 | shi-jian tai chang le | 2 1 4 2 0 | | C’est trop long
'''),
 pairs=[pair(('晴', 'qing', 2, 'beau temps'), ('请', 'qing', 3, 's’il te plaît')), pair(('雪', 'xue', 3, 'neige'), ('学', 'xue', 2, 'étudier'))],
 chars=chars('''
晴 | qíng | beau temps | 日 | soleil
阴 | yīn | couvert, ombre | 阝 | colline
雪 | xuě | neige | 雨 | pluie
零 | líng | zéro | 雨 | pluie
每 | měi | chaque | 母 | mère
次 | cì | fois | 欠 | bâiller
第 | dì | (rang : 第一) | 竹 | bambou
慢 | màn | lent | 忄 | cœur
'''),
 convs=[conv('hsk2-neige', 'La neige de Pékin', '组长', 'Chef d’équipe', 'Il fait très chaud à l’atelier. Ton chef d’équipe parle du temps qu’il fait chez lui, en Chine.', {
  'a': node('今天是晴天，真热！你去过中国吗？', 'Jīntiān shì qíngtiān, zhēn rè! Nǐ qù guo Zhōngguó ma?', 'Il fait beau aujourd’hui, vraiment chaud ! Tu es déjà allée en Chine ?', [
     o('没去过。中国冷吗？', 'Méi qù guo. Zhōngguó lěng ma?', 'Jamais. Il fait froid en Chine ?', True, 'b'),
     o('我不去过。', 'Wǒ bú qù guo.', '(phrase mal construite)', fix='Avec 过, on dit 没 et pas 不 : « 我没去过 ».')]),
  'b': node('北京十二月很冷，会下雪。你见过雪吗？', 'Běijīng shí’èr yuè hěn lěng, huì xià xuě. Nǐ jiàn guo xuě ma?', 'À Pékin, en décembre, il fait très froid, il neige. Tu as déjà vu la neige ?', [
     o('没见过，我很想看！', 'Méi jiàn guo, wǒ hěn xiǎng kàn!', 'Jamais, j’ai très envie de la voir !', True, 'c'),
     o('我没见雪过。', 'Wǒ méi jiàn xuě guo.', '(phrase mal construite)', fix='过 se colle juste après le verbe : « 我没见过雪 ».')]),
  'c': node('你可以来北京看雪！', 'Nǐ kěyǐ lái Běijīng kàn xuě!', 'Tu pourras venir voir la neige à Pékin !', [
     o('真的吗？太好了！', 'Zhēn de ma? Tài hǎo le!', 'Vraiment ? Super !', True, 'end'),
     o('真好吃！', 'Zhēn hǎochī!', 'C’est vraiment bon (à manger) !', fix='好吃 = bon à manger. Ici, dis plutôt « 真的吗？太好了！ ».')]),
  'end': node('真的！', 'Zhēn de!', 'Vraiment !', end=True)})],
 bonus=[{'h': '瑞雪兆丰年', 'p': 'ruìxuě zhào fēngnián', 'fr': 'Une bonne neige annonce une bonne récolte', 'note': 'Proverbe des paysans chinois : un hiver neigeux prépare une bonne année.'}]))

# ---------------- HSK 2 · 8 ----------------
PACKS.append(dict(id='hsk2-08', file='hsk2-08-a-table.json', branch='hsk', level=2, publish=False,
 title='HSK 2 · 8 — À table : encore, aussi, permis',
 desc='Dire que c’est bon, commander des nouilles ou un café, demander « encore » et « est-ce que je peux ? ». 12 mots HSK 2 et 16 phrases pour t’en servir.',
 grammar={'title': '还 et 再 : deux façons de dire « encore »',
  'explain': '还 (hái) = « encore, en plus » ou « toujours pas » : 我还要一个 = j’en veux encore un, 我还没吃饭 = je n’ai pas encore mangé. 再 (zài) = « de nouveau, plus tard » pour une action qui va se répéter : 明天再来 = reviens demain.',
  'examples': [ex('我还要一杯牛奶。', 'Wǒ hái yào yì bēi niúnǎi.', 'Je veux encore un verre de lait.'), ex('你还要什么？', 'Nǐ hái yào shénme?', 'Tu veux autre chose ?'), ex('请再说一遍。', 'Qǐng zài shuō yí biàn.', 'Redis-le, s’il te plaît.'), ex('先洗手，再吃饭。', 'Xiān xǐ shǒu, zài chī fàn.', 'D’abord on se lave les mains, ensuite on mange.')],
  'tip': '再 parle toujours de ce qui va arriver. Pour le passé, on ne l’utilise pas.'},
 items=items('''
h208_haochi | 好吃 | hao-chi | 3 1 | | Bon (à manger)
h208_miantiao | 面条 | mian-tiao | 4 2 | | Nouilles
h208_yangrou | 羊肉 | yang-rou | 2 4 | | Viande de mouton
h208_niunai | 牛奶 | niu-nai | 2 3 | | Lait
h208_kafei | 咖啡 | ka-fei | 1 1 | | Café
h208_xigua | 西瓜 | xi-gua | 1 1 | | Pastèque
h208_fuwuyuan | 服务员 | fu-wu-yuan | 2 4 2 | | Serveur, serveuse
h208_xi | 洗 | xi | 3 | | Laver
h208_yao | 要 | yao | 4 | | Vouloir ; il faut
h208_zai | 再 | zai | 4 | | De nouveau, encore (plus tard)
h208_hai | 还 | hai | 2 | | Encore, en plus ; toujours
h208_keyi | 可以 | ke-yi | 3 3 | 2 3 | Pouvoir (avoir le droit)
h208_s_haochi | 这个菜很好吃 | zhe-ge cai hen hao-chi | 4 0 4 3 3 1 | 4 0 4 2 3 1 | Ce plat est très bon | À la cantine, fais plaisir à la cuisinière : 这个菜很好吃！
h208_s_miantiao | 一碗面条 | yi wan mian-tiao | 4 3 4 2 | | Un bol de nouilles
h208_s_yangrou | 我不吃羊肉 | wo bu chi yang-rou | 3 4 1 2 4 | | Je ne mange pas de mouton
h208_s_niunai | 一杯牛奶 | yi bei niu-nai | 4 1 2 3 | | Un verre de lait
h208_s_kafei | 你喝咖啡吗 | ni he ka-fei ma | 3 1 1 1 0 | | Tu bois du café ?
h208_s_xigua | 西瓜很甜 | xi-gua hen tian | 1 1 3 2 | | La pastèque est très sucrée
h208_s_fuwuyuan | 服务员，有咖啡吗 | fu-wu-yuan you ka-fei ma | 2 4 2 3 1 1 0 | | S’il vous plaît, vous avez du café ?
h208_s_xishou | 洗手 | xi shou | 3 3 | 2 3 | Se laver les mains
h208_s_xianxishou | 先洗手再吃饭 | xian xi shou zai chi fan | 1 3 3 4 1 4 | 1 2 3 4 1 4 | D’abord se laver les mains, ensuite manger
h208_s_haiyao | 我还要一个 | wo hai yao yi ge | 3 2 4 2 0 | | J’en veux encore un
h208_s_haiyaoshenme | 你还要什么 | ni hai yao shen-me | 3 2 4 2 0 | | Tu veux autre chose ?
h208_s_keyizuo | 可以坐这儿吗 | ke-yi zuo zhe-r ma | 3 3 4 4 0 0 | 2 3 4 4 0 0 | Je peux m’asseoir ici ? | À la cantine, avant de t’asseoir à côté d’un collègue chinois, demande : 可以坐这儿吗？
h208_s_bukeyi | 不可以 | bu ke-yi | 4 3 3 | 4 2 3 | Non, ce n’est pas permis
h208_s_zailai | 明天再来 | ming-tian zai lai | 2 1 4 2 | | Reviens demain
h208_s_yaoheshenme | 你要喝什么 | ni yao he shen-me | 3 4 1 2 0 | | Qu’est-ce que tu veux boire ?
h208_s_haimeichi | 我还没吃饭 | wo hai mei chi fan | 3 2 2 1 4 | | Je n’ai pas encore mangé
'''),
 pairs=[pair(('洗', 'xi', 3, 'laver'), ('西', 'xi', 1, 'ouest')), pair(('羊', 'yang', 2, 'mouton'), ('样', 'yang', 4, 'manière (怎么样)'))],
 chars=chars('''
面 | miàn | nouilles, visage | 面 | visage
条 | tiáo | bande (pour les choses longues) | 木 | bois
羊 | yáng | mouton | 羊 | mouton
奶 | nǎi | lait | 女 | femme
瓜 | guā | melon | 瓜 | melon
洗 | xǐ | laver | 氵 | eau
还 | hái | encore | 辶 | marche
'''),
 convs=[conv('hsk2-nouilles', 'Au restaurant de nouilles', '服务员', 'Serveur', 'Tu vas manger des nouilles avec une collègue après le travail.', {
  'a': node('你好！请问吃什么？', 'Nǐ hǎo! Qǐngwèn chī shénme?', 'Bonjour ! Qu’est-ce que vous mangez ?', [
     o('一碗面条，不要羊肉。', 'Yì wǎn miàntiáo, bú yào yángròu.', 'Un bol de nouilles, sans mouton.', True, 'b'),
     o('我要服务员。', 'Wǒ yào fúwùyuán.', 'Je veux le serveur.', fix='Le serveur, c’est lui ! Dis ce que tu veux manger : « 一碗面条 ».')]),
  'b': node('好的。还要什么？', 'Hǎo de. Hái yào shénme?', 'Très bien. Autre chose ?', [
     o('还要一杯牛奶。', 'Hái yào yì bēi niúnǎi.', 'Un verre de lait aussi.', True, 'c'),
     o('不要了，谢谢。', 'Bú yào le, xièxie.', 'Ce sera tout, merci.', True, 'c'),
     o('一杯牛奶很好吃。', 'Yì bēi niúnǎi hěn hǎochī.', 'Un verre de lait très bon à manger.', fix='好吃 se dit pour ce qu’on mange. Pour commander, dis « 还要一杯牛奶 ».')]),
  'c': node('面条好吃吗？', 'Miàntiáo hǎochī ma?', 'Les nouilles sont bonnes ?', [
     o('非常好吃！我明天再来。', 'Fēicháng hǎochī! Wǒ míngtiān zài lái.', 'Délicieuses ! Je reviendrai demain.', True, 'end'),
     o('非常好吃！我昨天再来。', 'Fēicháng hǎochī! Wǒ zuótiān zài lái.', '(erreur de temps)', fix='再 parle du futur : « 我明天再来 » (demain), pas 昨天 (hier).')]),
  'end': node('欢迎再来！', 'Huānyíng zài lái!', 'Au plaisir de vous revoir !', end=True)})],
 bonus=[{'h': '民以食为天', 'p': 'mín yǐ shí wéi tiān', 'fr': 'Pour le peuple, manger passe avant tout', 'note': 'Proverbe ancien : en Chine, le repas est sacré. C’est pour ça qu’on se salue avec 你吃饭了吗？'}]))

# ---------------- HSK 2 · 9 ----------------
PACKS.append(dict(id='hsk2-09', file='hsk2-09-inviter.json', branch='hsk', level=2, publish=False,
 title='HSK 2 · 9 — Entrer, sortir, offrir',
 desc='Accueillir quelqu’un, offrir un cadeau, dire « ne fais pas ça », entrer et sortir. 15 mots HSK 2 et 13 phrases pour t’en servir.',
 grammar={'title': '别 : « ne… pas ! » (interdire gentiment)',
  'explain': 'Pour dire à quelqu’un de ne pas faire quelque chose, mets 别 (bié) devant le verbe : 别走 = ne pars pas. On ajoute souvent 了 à la fin pour adoucir : 别送了 = ne te dérange pas pour me raccompagner.',
  'examples': [ex('别笑！', 'Bié xiào!', 'Ne ris pas !'), ex('别担心。', 'Bié dānxīn.', 'Ne t’inquiète pas.'), ex('别送了，谢谢！', 'Bié sòng le, xièxie!', 'Ne me raccompagne pas, merci !'), ex('别在这儿吃饭。', 'Bié zài zhèr chī fàn.', 'Ne mange pas ici.')],
  'tip': '别 s’utilise pour parler à quelqu’un. Pour décrire (« il ne mange pas »), on garde 不.'},
 items=items('''
h209_shouji | 手机 | shou-ji | 3 1 | | Téléphone portable
h209_shoubiao | 手表 | shou-biao | 3 3 | 2 3 | Montre
h209_baozhi | 报纸 | bao-zhi | 4 3 | | Journal
h209_qianbi | 铅笔 | qian-bi | 1 3 | | Crayon
h209_song | 送 | song | 4 | | Offrir ; raccompagner
h209_ta | 它 | ta | 1 | | Il, elle (objet, animal)
h209_xiao | 笑 | xiao | 4 | | Rire, sourire
h209_huanying | 欢迎 | huan-ying | 1 2 | | Bienvenue, accueillir
h209_jin | 进 | jin | 4 | | Entrer
h209_chu | 出 | chu | 1 | | Sortir
h209_wai | 外 | wai | 4 | | Dehors, extérieur
h209_wang | 往 | wang | 3 | | Vers, en direction de
h209_rang | 让 | rang | 4 | | Laisser, faire faire
h209_bie | 别 | bie | 2 | | Ne… pas ! (défense)
h209_chuan | 船 | chuan | 2 | | Bateau
h209_s_huanying | 欢迎欢迎 | huan-ying huan-ying | 1 2 1 2 | | Bienvenue !
h209_s_qingjin | 请进 | qing jin | 3 4 | | Entre, je t’en prie | Quand quelqu’un frappe au bureau, dis : 请进！
h209_s_chuqu | 我出去一下 | wo chu-qu yi-xia | 3 1 0 2 4 | | Je sors un instant
h209_s_waimian | 在外面 | zai wai-mian | 4 4 0 | | Dehors
h209_s_wangyou | 往右走 | wang you zou | 3 4 3 | | Va vers la droite
h209_s_songni | 这是送你的 | zhe shi song ni de | 4 4 4 3 0 | | C’est pour toi (un cadeau)
h209_s_songnihuijia | 我送你回家 | wo song ni hui jia | 3 4 3 2 1 | | Je te raccompagne chez toi
h209_s_biexiao | 别笑 | bie xiao | 2 4 | | Ne ris pas !
h209_s_biedanxin | 别担心 | bie dan-xin | 2 1 1 | | Ne t’inquiète pas | Quand une collègue a fait une erreur, rassure-la : 别担心！
h209_s_biezou | 别走 | bie zou | 2 3 | | Ne pars pas !
h209_s_rangwokan | 让我看看 | rang wo kan-kan | 4 3 4 0 | | Laisse-moi voir
h209_s_shoujizainar | 我的手机在哪儿 | wo de shou-ji zai na-r | 3 0 3 1 4 3 0 | | Où est mon téléphone ?
h209_s_tazai | 它在桌子上 | ta zai zhuo-zi shang | 1 4 1 0 4 | | Il est sur la table
'''),
 pairs=[pair(('进', 'jin', 4, 'entrer'), ('今', 'jin', 1, 'aujourd’hui (今天)')), pair(('笑', 'xiao', 4, 'rire'), ('小', 'xiao', 3, 'petit'))],
 chars=chars('''
进 | jìn | entrer | 辶 | marche
出 | chū | sortir | 凵 | creux
外 | wài | dehors | 夕 | soir
送 | sòng | offrir | 辶 | marche
别 | bié | ne… pas ! | 刂 | couteau
笑 | xiào | rire | 竹 | bambou
船 | chuán | bateau | 舟 | barque
纸 | zhǐ | papier | 纟 | soie
'''),
 convs=[conv('hsk2-invitation', 'Invitée chez une collègue', '小王', 'Collègue', 'Une collègue chinoise t’invite chez elle. Tu arrives avec un petit cadeau.', {
  'a': node('欢迎欢迎！请进！', 'Huānyíng huānyíng! Qǐng jìn!', 'Bienvenue ! Entre, je t’en prie !', [
     o('谢谢！这是送你的。', 'Xièxie! Zhè shì sòng nǐ de.', 'Merci ! C’est pour toi.', True, 'b'),
     o('我出去一下。', 'Wǒ chūqu yíxià.', 'Je sors un instant.', fix='Tu viens d’arriver ! Dis merci et offre ton cadeau : « 这是送你的 ».')]),
  'b': node('太客气了！哇，一块手表！', 'Tài kèqi le! Wā, yí kuài shǒubiǎo!', 'Il ne fallait pas ! Oh, une montre !', [
     o('你喜欢吗？', 'Nǐ xǐhuan ma?', 'Elle te plaît ?', True, 'c'),
     o('别笑！', 'Bié xiào!', 'Ne ris pas !', fix='别笑 = ne ris pas ! Elle est contente : demande-lui plutôt « 你喜欢吗？ ».')]),
  'c': node('非常喜欢！很晚了，我送你回家吧。', 'Fēicháng xǐhuan! Hěn wǎn le, wǒ sòng nǐ huí jiā ba.', 'Elle me plaît beaucoup ! Il est tard, je te raccompagne.', [
     o('别送了，谢谢！', 'Bié sòng le, xièxie!', 'Ne te dérange pas, merci !', True, 'end'),
     o('好，谢谢你！', 'Hǎo, xièxie nǐ!', 'D’accord, merci !', True, 'end'),
     o('不送了！', 'Bú sòng le!', '(mauvais mot)', fix='Pour dire à quelqu’un de ne pas faire quelque chose, on dit 别 : « 别送了 ».')]),
  'end': node('好，路上小心！', 'Hǎo, lùshang xiǎoxīn!', 'D’accord, fais attention sur la route !', end=True)})],
 bonus=[{'h': '礼轻情意重', 'p': 'lǐ qīng qíngyì zhòng', 'fr': 'Petit cadeau, grande amitié', 'note': 'Ce qui compte, ce n’est pas le prix du cadeau mais l’intention.'}]))

# ---------------- HSK 2 · 10 ----------------
PACKS.append(dict(id='hsk2-10', file='hsk2-10-examen.json', branch='hsk', level=2, publish=False,
 title='HSK 2 · 10 — Examen, raisons et avis',
 desc='Dire comment on fait quelque chose, demander pourquoi, dire « bien que… mais… », préparer ton examen. 14 mots HSK 2 et 15 phrases pour t’en servir.',
 grammar={'title': 'Verbe + 得 + adjectif : dire comment on fait',
  'explain': 'Pour dire comment quelqu’un fait une action, on met 得 (de) après le verbe, puis l’adjectif : 说得很好 = parler très bien, 跑得很快 = courir vite. Pour la négation, 不 va après 得 : 说得不好 = ne pas bien parler.',
  'examples': [ex('你说得很好。', 'Nǐ shuō de hěn hǎo.', 'Tu parles très bien.'), ex('她跑得很快。', 'Tā pǎo de hěn kuài.', 'Elle court très vite.'), ex('我写得不好。', 'Wǒ xiě de bù hǎo.', 'Je n’écris pas bien.'), ex('你做得对。', 'Nǐ zuò de duì.', 'Tu as bien fait.')],
  'tip': '虽然… 但是… = « bien que… mais… » : en chinois on garde les deux mots, 虽然很难，但是我喜欢.'},
 items=items('''
h210_kaoshi | 考试 | kao-shi | 3 4 | | Examen, passer un examen
h210_ke | 课 | ke | 4 | | Cours, leçon
h210_jiaoshi | 教室 | jiao-shi | 4 4 | | Salle de classe
h210_ti | 题 | ti | 2 | | Question (d’exercice)
h210_wenti | 问题 | wen-ti | 4 2 | | Question, problème
h210_weishenme | 为什么 | wei-shen-me | 4 2 0 | | Pourquoi
h210_suiran | 虽然 | sui-ran | 1 2 | | Bien que
h210_danshi | 但是 | dan-shi | 4 4 | | Mais
h210_keneng | 可能 | ke-neng | 3 2 | | Peut-être, possible
h210_de | 得 | de | 0 | | (après un verbe : 说得很好)
h210_zhe | 着 | zhe | 0 | | (état qui dure : 开着)
h210_yixia | 一下 | yi-xia | 2 4 | | Un peu, un instant (après un verbe)
h210_shuohua | 说话 | shuo-hua | 1 4 | | Parler
h210_dui | 对 | dui | 4 | | Juste, correct
h210_jiu | 就 | jiu | 4 | | Tout de suite, justement
h210_s_shuodehao | 你说得很好 | ni shuo de hen hao | 3 1 0 3 3 | 3 1 0 2 3 | Tu parles très bien
h210_s_paodekuai | 她跑得很快 | ta pao de hen kuai | 1 3 0 3 4 | | Elle court très vite
h210_s_shuodebuhao | 我说得不好 | wo shuo de bu hao | 3 1 0 4 3 | | Je ne parle pas bien
h210_s_weishenme | 你为什么不来 | ni wei-shen-me bu lai | 3 4 2 0 4 2 | | Pourquoi tu ne viens pas ?
h210_s_kaoshi | 因为我要考试 | yin-wei wo yao kao-shi | 1 4 3 4 3 4 | | Parce que j’ai un examen
h210_s_suiran | 虽然很累，但是我很高兴 | sui-ran hen lei dan-shi wo hen gao-xing | 1 2 3 4 4 4 3 3 1 4 | 1 2 3 4 4 4 2 3 1 4 | Je suis fatiguée, mais contente
h210_s_keneng | 可能会下雨 | ke-neng hui xia yu | 3 2 4 4 3 | | Il va peut-être pleuvoir
h210_s_shuodedui | 你说得对 | ni shuo de dui | 3 1 0 4 | | Tu as raison | Quand ton chef d’équipe a raison, dis-lui : 你说得对。
h210_s_duibudui | 对不对 | dui bu dui | 4 0 4 | | C’est juste ? (n’est-ce pas ?)
h210_s_kaizhe | 门开着 | men kai zhe | 2 1 0 | | La porte est ouverte
h210_s_biezhanzhe | 别站着，请坐 | bie zhan zhe qing zuo | 2 4 0 3 4 | | Ne reste pas debout, assieds-toi
h210_s_kanyixia | 你看一下 | ni kan yi-xia | 3 4 2 4 | | Regarde un peu | Montre une chaussure abîmée à ton chef d’équipe : 你看一下。
h210_s_youwenti | 有问题吗 | you wen-ti ma | 3 4 2 0 | | Il y a un problème ? Des questions ?
h210_s_tihennan | 这个题很难 | zhe-ge ti hen nan | 4 0 2 3 2 | | Cette question est difficile
h210_s_zaijiaoshi | 我们在教室上课 | wo-men zai jiao-shi shang ke | 3 0 4 4 4 4 4 | | Nous avons cours dans la salle de classe
'''),
 pairs=[pair(('题', 'ti', 2, 'question'), ('体', 'ti', 3, 'corps (身体)')), pair(('课', 'ke', 4, 'cours'), ('可', 'ke', 3, 'pouvoir (可以)'))],
 chars=chars('''
考 | kǎo | passer un examen | 耂 | vieux
试 | shì | essayer | 讠 | parole
课 | kè | cours | 讠 | parole
题 | tí | question | 页 | page
为 | wèi | pour | 丶 | point
虽 | suī | bien que | 虫 | insecte
但 | dàn | mais | 亻 | personne
能 | néng | pouvoir | 月 | chair
'''),
 convs=[conv('hsk2-examen', 'Bientôt l’examen', '小陈', 'Collègue', 'Pendant la pause, une collègue chinoise t’entend parler chinois.', {
  'a': node('{name}，你的汉语说得很好！', '{name}, nǐ de Hànyǔ shuō de hěn hǎo!', '{name}, tu parles très bien chinois !', [
     o('哪里哪里，我说得不好。', 'Nǎli nǎli, wǒ shuō de bù hǎo.', 'Oh non, je ne parle pas bien.', True, 'b'),
     o('我说很好。', 'Wǒ shuō hěn hǎo.', '(phrase mal construite)', fix='Après le verbe, il faut 得 : « 我说得不好 ». Et en Chine, on répond avec modestie !')]),
  'b': node('你为什么学汉语？', 'Nǐ wèishénme xué Hànyǔ?', 'Pourquoi tu apprends le chinois ?', [
     o('因为我要考试。', 'Yīnwèi wǒ yào kǎoshì.', 'Parce que je vais passer un examen.', True, 'c'),
     o('我为什么学汉语。', 'Wǒ wèishénme xué Hànyǔ.', '(tu répètes la question)', fix='Pour répondre « parce que », commence par 因为 : « 因为我要考试 ».')]),
  'c': node('考试难吗？', 'Kǎoshì nán ma?', 'L’examen est difficile ?', [
     o('虽然很难，但是我很喜欢。', 'Suīrán hěn nán, dànshì wǒ hěn xǐhuan.', 'C’est difficile, mais j’aime beaucoup.', True, 'end'),
     o('虽然很难，所以我很喜欢。', 'Suīrán hěn nán, suǒyǐ wǒ hěn xǐhuan.', '(mauvais mot)', fix='Avec 虽然 (bien que), on met 但是 (mais), pas 所以 (donc) : « 虽然很难，但是我很喜欢 ».')]),
  'end': node('你说得对！加油！', 'Nǐ shuō de duì! Jiāyóu!', 'Tu as raison ! Courage !', end=True)})],
 bonus=[{'h': '活到老，学到老', 'p': 'huó dào lǎo, xué dào lǎo', 'fr': 'On apprend toute sa vie', 'note': 'Mot à mot « vivre jusqu’à vieux, apprendre jusqu’à vieux ».'}]))

# ================= Parcours HSK 3 (ancien format, 300 mots nouveaux) =================
# Les mots HSK 3 déjà enseignés ailleurs (HSK 1–2, Vie quotidienne, Métier, contenu de base) ne sont pas repris :
# voir HSK3_AILLEURS en bas du fichier.

# ---------------- HSK 3 · 1 ----------------
PACKS.append(dict(id='hsk3-01', file='hsk3-01-les-gens.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 1 — Les gens autour de toi',
 desc='Parler de tes voisins, des clients, des grands-parents, et décrire quelqu’un : jeune, mince, intelligent… 16 mots HSK 3 et 13 phrases.',
 grammar={'title': '又… 又… : « à la fois… et… »',
  'explain': 'Pour dire deux qualités en même temps, mets 又 devant chaque adjectif : 又高又瘦 = grande et mince. On l’emploie pour deux qualités du même côté : deux bonnes ou deux mauvaises.',
  'examples': [ex('她又高又瘦。', 'Tā yòu gāo yòu shòu.', 'Elle est grande et mince.'), ex('这双鞋又便宜又好看。', 'Zhè shuāng xié yòu piányi yòu hǎokàn.', 'Ces chaussures sont jolies et pas chères.'), ex('他又年轻又聪明。', 'Tā yòu niánqīng yòu cōngmíng.', 'Il est jeune et intelligent.'), ex('我今天又忙又累。', 'Wǒ jīntiān yòu máng yòu lèi.', 'Aujourd’hui, je suis occupée et fatiguée.')],
  'tip': 'En Chine, on appelle 阿姨 une femme plus âgée et 叔叔 un homme plus âgé, même s’ils ne sont pas de la famille. C’est poli et gentil.'},
 items=items('''
h301_ayi | 阿姨 | a-yi | 1 2 | | Madame, tata (femme plus âgée)
h301_shushu | 叔叔 | shu-shu | 1 0 | | Monsieur, tonton (homme plus âgé)
h301_nainai | 奶奶 | nai-nai | 3 0 | | Grand-mère (côté du père)
h301_yeye | 爷爷 | ye-ye | 2 0 | | Grand-père (côté du père)
h301_linju | 邻居 | lin-ju | 2 1 | | Voisin, voisine
h301_keren | 客人 | ke-ren | 4 2 | | Invité, client
h301_bieren | 别人 | bie-ren | 2 2 | | Les autres (gens)
h301_ziji | 自己 | zi-ji | 4 3 | | Soi-même
h301_nianqing | 年轻 | nian-qing | 2 1 | | Jeune
h301_lao | 老 | lao | 3 | | Vieux, âgé
h301_ai | 矮 | ai | 3 | | Petit (de taille)
h301_pang | 胖 | pang | 4 | | Gros, enrobé
h301_shou | 瘦 | shou | 4 | | Mince, maigre
h301_keai | 可爱 | ke-ai | 3 4 | | Mignon, adorable
h301_congming | 聪明 | cong-ming | 1 2 | | Intelligent
h301_you | 又 | you | 4 | | À la fois (又…又…), de nouveau
h301_s_gaoshou | 她又高又瘦 | ta you gao you shou | 1 4 1 4 4 | | Elle est grande et mince
h301_s_congming | 他又年轻又聪明 | ta you nian-qing you cong-ming | 1 4 2 1 4 1 2 | | Il est jeune et intelligent
h301_s_ayihao | 阿姨好 | a-yi hao | 1 2 3 | | Bonjour, madame | Le matin, salue la dame de la cantine : 阿姨好！
h301_s_shushuhao | 叔叔好 | shu-shu hao | 1 0 3 | | Bonjour, monsieur
h301_s_linju | 她是我的邻居 | ta shi wo de lin-ju | 1 4 3 0 2 1 | | C’est ma voisine
h301_s_ziji | 我自己做 | wo zi-ji zuo | 3 4 3 4 | | Je le fais moi-même
h301_s_bieren | 别人都走了 | bie-ren dou zou le | 2 2 1 3 0 | | Les autres sont tous partis
h301_s_keai | 你的孩子真可爱 | ni de hai-zi zhen ke-ai | 3 0 2 0 1 3 4 | | Ton enfant est vraiment mignon
h301_s_nainai | 我奶奶七十岁了 | wo nai-nai qi-shi sui le | 3 3 0 1 2 4 0 | 2 3 0 1 2 4 0 | Ma grand-mère a soixante-dix ans
h301_s_nianqing | 你很年轻 | ni hen nian-qing | 3 3 2 1 | 2 3 2 1 | Tu es jeune
h301_s_keren | 今天有客人 | jin-tian you ke-ren | 1 1 3 4 2 | | Il y a des visiteurs aujourd’hui | Quand des clients chinois visitent l’usine, préviens tes collègues : 今天有客人。
h301_s_pangle | 我胖了 | wo pang le | 3 4 0 | | J’ai grossi
h301_s_shoule | 你瘦了 | ni shou le | 3 4 0 | | Tu as maigri
'''),
 pairs=[pair(('胖', 'pang', 4, 'gros'), ('旁', 'pang', 2, 'à côté (旁边)')), pair(('瘦', 'shou', 4, 'mince'), ('手', 'shou', 3, 'main'))],
 chars=chars('''
姨 | yí | tante | 女 | femme
叔 | shū | oncle | 又 | main droite
奶 | nǎi | grand-mère, lait | 女 | femme
爷 | yé | grand-père | 父 | père
邻 | lín | voisin | 阝 | ville
己 | jǐ | soi-même | 己 | soi
轻 | qīng | léger | 车 | véhicule
胖 | pàng | gros | 月 | chair
'''),
 convs=[conv('hsk3-voisine', 'La nouvelle voisine', '王阿姨', 'Voisine chinoise', 'Une dame chinoise vient d’emménager à côté de chez toi.', {
  'a': node('你好！我是你的新邻居，我姓王。', 'Nǐ hǎo! Wǒ shì nǐ de xīn línjū, wǒ xìng Wáng.', 'Bonjour ! Je suis ta nouvelle voisine, je m’appelle Wang.', [
     o('王阿姨好！我叫{name}。', 'Wáng āyí hǎo! Wǒ jiào {name}.', 'Bonjour madame Wang ! Je m’appelle {name}.', True, 'b'),
     o('王奶奶好！', 'Wáng nǎinai hǎo!', 'Bonjour mamie Wang !', fix='Elle n’est pas si âgée ! Pour une dame plus âgée que toi, dis 阿姨 : « 王阿姨好！ ».')]),
  'b': node('这是我的孩子，他四岁了。', 'Zhè shì wǒ de háizi, tā sì suì le.', 'C’est mon enfant, il a quatre ans.', [
     o('他又可爱又聪明！', 'Tā yòu kě’ài yòu cōngmíng!', 'Il est mignon et intelligent !', True, 'c'),
     o('他又可爱。', 'Tā yòu kě’ài.', '(il manque la suite)', fix='又 va par deux : « 他又可爱又聪明！ » (mignon et intelligent).')]),
  'c': node('你一个人住吗？', 'Nǐ yí ge rén zhù ma?', 'Tu vis seule ?', [
     o('对，我自己住。', 'Duì, wǒ zìjǐ zhù.', 'Oui, je vis seule.', True, 'end'),
     o('对，我别人住。', 'Duì, wǒ biérén zhù.', '(mauvais mot)', fix='别人 = les autres. Pour « toute seule », dis 自己 : « 我自己住 ».')]),
  'end': node('以后我们是邻居了，有事找我！', 'Yǐhòu wǒmen shì línjū le, yǒu shì zhǎo wǒ!', 'Maintenant on est voisines : si tu as besoin, viens me voir !', end=True)})],
 bonus=[{'h': '远亲不如近邻', 'p': 'yuǎnqīn bùrú jìnlín', 'fr': 'Un bon voisin vaut mieux qu’un parent lointain', 'note': 'Mot à mot « parent lointain ne vaut pas voisin proche ».'}]))

# ---------------- HSK 3 · 2 ----------------
PACKS.append(dict(id='hsk3-02', file='hsk3-02-corps.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 2 — Prendre soin de ton corps',
 desc='Le visage, les oreilles, les jambes, tes habitudes de chaque jour et des conseils de santé. 15 mots HSK 3 et 14 phrases.',
 grammar={'title': '一… 就… : « dès que… »',
  'explain': 'Pour dire qu’une chose arrive juste après une autre, mets 一 devant la première action et 就 devant la deuxième : 我一回家就洗澡 = dès que je rentre, je me douche. Le sujet se met avant 一.',
  'examples': [ex('我一回家就洗澡。', 'Wǒ yì huí jiā jiù xǐzǎo.', 'Dès que je rentre, je me douche.'), ex('他一下班就走了。', 'Tā yí xià bān jiù zǒu le.', 'Dès la fin du travail, il est parti.'), ex('我一累就头疼。', 'Wǒ yí lèi jiù tóu téng.', 'Dès que je suis fatiguée, j’ai mal à la tête.'), ex('你一说我就明白了。', 'Nǐ yì shuō wǒ jiù míngbai le.', 'Dès que tu l’as dit, j’ai compris.')],
  'tip': '应该 = « il faut, tu devrais » : 你应该休息 = tu devrais te reposer. C’est un conseil gentil, pas un ordre.'},
 items=items('''
h302_bizi | 鼻子 | bi-zi | 2 0 | | Nez
h302_erduo | 耳朵 | er-duo | 3 0 | | Oreille
h302_lian | 脸 | lian | 3 | | Visage
h302_tui | 腿 | tui | 3 | | Jambe
h302_kou | 口 | kou | 3 | | Bouche ; (pour compter les gens d’une famille)
h302_toufa | 头发 | tou-fa | 2 0 | | Cheveux
h302_yanjing | 眼镜 | yan-jing | 3 4 | | Lunettes
h302_mi | 米 | mi | 3 | | Mètre
h302_jiankang | 健康 | jian-kang | 4 1 | | Santé, en bonne santé
h302_duanlian | 锻炼 | duan-lian | 4 4 | | Faire de l’exercice, s’entraîner
h302_shuaya | 刷牙 | shua-ya | 1 2 | | Se brosser les dents
h302_xizao | 洗澡 | xi-zao | 3 3 | 2 3 | Se laver, prendre une douche
h302_xiguan | 习惯 | xi-guan | 2 4 | | Habitude ; s’habituer
h302_yiban | 一般 | yi-ban | 4 1 | | En général, d’habitude
h302_yinggai | 应该 | ying-gai | 1 1 | | Devoir (il faut, tu devrais)
h302_s_yihuijia | 我一回家就洗澡 | wo yi hui jia jiu xi-zao | 3 4 2 1 4 3 3 | 3 4 2 1 4 2 3 | Dès que je rentre, je me douche
h302_s_yiqichuang | 我一起床就刷牙 | wo yi qi-chuang jiu shua-ya | 3 4 3 2 4 1 2 | | Dès que je me lève, je me brosse les dents
h302_s_tuiteng | 我的腿很疼 | wo de tui hen teng | 3 0 3 3 2 | 3 0 2 3 2 | J’ai très mal à la jambe
h302_s_jiankang | 祝你身体健康 | zhu ni shen-ti jian-kang | 4 3 1 3 4 1 | | Je te souhaite une bonne santé
h302_s_duanlian | 我每天锻炼身体 | wo mei-tian duan-lian shen-ti | 3 3 1 4 4 1 3 | 2 3 1 4 4 1 3 | Je fais du sport tous les jours
h302_s_yinggai | 你应该休息 | ni ying-gai xiu-xi | 3 1 1 1 0 | | Tu devrais te reposer
h302_s_buxiguan | 我还不习惯 | wo hai bu xi-guan | 3 2 4 2 4 | | Je n’ai pas encore l’habitude
h302_s_xiguanle | 我习惯了 | wo xi-guan le | 3 2 4 0 | | Je m’y suis habituée | Quand un collègue chinois te demande si le travail de nuit va, réponds : 我习惯了。
h302_s_yiban | 我一般七点上班 | wo yi-ban qi dian shang-ban | 3 4 1 1 3 4 1 | | D’habitude, je commence à 7 h
h302_s_yanjing | 我的眼镜呢 | wo de yan-jing ne | 3 0 3 4 0 | | Où sont mes lunettes ?
h302_s_yimiliuwu | 我一米六五 | wo yi mi liu wu | 3 4 3 4 3 | | Je mesure 1,65 m
h302_s_wukouren | 我家有五口人 | wo jia you wu kou ren | 3 1 3 3 3 2 | 3 1 2 2 3 2 | Nous sommes cinq dans ma famille
h302_s_ganmao | 我感冒了，鼻子不舒服 | wo gan-mao le bi-zi bu shu-fu | 3 3 4 0 2 0 4 1 0 | 2 3 4 0 2 0 4 1 0 | J’ai un rhume, mon nez me gêne
h302_s_xilian | 洗脸 | xi lian | 3 3 | 2 3 | Se laver le visage
'''),
 pairs=[pair(('脸', 'lian', 3, 'visage'), ('练', 'lian', 4, 'exercer (锻炼)')), pair(('腿', 'tui', 3, 'jambe'), ('推', 'tui', 1, 'pousser'))],
 chars=chars('''
耳 | ěr | oreille | 耳 | oreille
脸 | liǎn | visage | 月 | chair
腿 | tuǐ | jambe | 月 | chair
健 | jiàn | fort, en forme | 亻 | personne
康 | kāng | santé | 广 | abri
刷 | shuā | brosser | 刂 | couteau
牙 | yá | dent | 牙 | dent
澡 | zǎo | se laver | 氵 | eau
'''),
 convs=[conv('hsk3-sante', 'Une collègue fatiguée', '小李', 'Collègue', 'Ta collègue chinoise a l’air très fatiguée à l’atelier.', {
  'a': node('我最近很累，腿也很疼。', 'Wǒ zuìjìn hěn lèi, tuǐ yě hěn téng.', 'Je suis très fatiguée ces jours-ci, et j’ai mal aux jambes.', [
     o('你应该多休息。', 'Nǐ yīnggāi duō xiūxi.', 'Tu devrais te reposer davantage.', True, 'b'),
     o('你应该多工作。', 'Nǐ yīnggāi duō gōngzuò.', 'Tu devrais travailler davantage.', fix='Oh non ! Conseille-lui plutôt de se reposer : « 你应该多休息 ».')]),
  'b': node('但是我一回家就要做饭。', 'Dànshì wǒ yì huí jiā jiù yào zuò fàn.', 'Mais dès que je rentre, je dois faire à manger.', [
     o('吃饭以后，你一般几点睡觉？', 'Chī fàn yǐhòu, nǐ yìbān jǐ diǎn shuìjiào?', 'Après le repas, tu te couches à quelle heure d’habitude ?', True, 'c'),
     o('你一回家睡觉吧。', 'Nǐ yì huí jiā shuìjiào ba.', '(il manque un mot)', fix='Avec 一…, il faut 就 : « 你一回家就睡觉吧 » (dès que tu rentres, va dormir).')]),
  'c': node('我一般十二点睡觉。', 'Wǒ yìbān shí’èr diǎn shuìjiào.', 'D’habitude, je me couche à minuit.', [
     o('太晚了！你应该早一点儿睡觉。', 'Tài wǎn le! Nǐ yīnggāi zǎo yìdiǎnr shuìjiào.', 'C’est trop tard ! Tu devrais te coucher un peu plus tôt.', True, 'end'),
     o('太晚了！你一般应该睡觉。', 'Tài wǎn le! Nǐ yìbān yīnggāi shuìjiào.', '(phrase pas claire)', fix='Dis : « 你应该早一点儿睡觉 » (tu devrais te coucher un peu plus tôt).')]),
  'end': node('对，身体健康最重要！', 'Duì, shēntǐ jiànkāng zuì zhòngyào!', 'C’est vrai, la santé, c’est le plus important !', end=True)})],
 bonus=[{'h': '早睡早起身体好', 'p': 'zǎo shuì zǎo qǐ shēntǐ hǎo', 'fr': 'Se coucher tôt et se lever tôt, c’est bon pour la santé', 'note': 'Un conseil que les mamans chinoises répètent souvent.'}]))

# ---------------- HSK 3 · 3 ----------------
PACKS.append(dict(id='hsk3-03', file='hsk3-03-vetements.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 3 — Vêtements : essayer et changer',
 desc='Chemise, pantalon, robe, casquette : essayer, échanger, dire que c’est pareil ou pas. 16 mots HSK 3 et 12 phrases.',
 grammar={'title': 'A 跟 B 一样 : « A est comme B »',
  'explain': 'Pour dire que deux choses sont pareilles : A 跟 B 一样. Tu peux ajouter un adjectif après : 跟你一样高 = aussi grande que toi. Pour dire « pas pareil » : 不一样.',
  'examples': [ex('我的鞋跟你的一样。', 'Wǒ de xié gēn nǐ de yíyàng.', 'Mes chaussures sont comme les tiennes.'), ex('她跟我一样高。', 'Tā gēn wǒ yíyàng gāo.', 'Elle est aussi grande que moi.'), ex('这双鞋左右不一样。', 'Zhè shuāng xié zuǒyòu bù yíyàng.', 'Les deux chaussures de cette paire ne sont pas pareilles.'), ex('今天跟昨天一样热。', 'Jīntiān gēn zuótiān yíyàng rè.', 'Aujourd’hui, il fait aussi chaud qu’hier.')],
  'tip': '条 sert à compter les choses longues : 一条裤子, 一条裙子, 一条路. Pour une seule chaussure, on dit 一只鞋 ; pour la paire, 一双鞋.'},
 items=items('''
h303_chenshan | 衬衫 | chen-shan | 4 1 | | Chemise
h303_kuzi | 裤子 | ku-zi | 4 0 | | Pantalon
h303_qunzi | 裙子 | qun-zi | 2 0 | | Jupe, robe
h303_maozi | 帽子 | mao-zi | 4 0 | | Chapeau, casquette
h303_pixie | 皮鞋 | pi-xie | 2 2 | | Chaussures en cuir
h303_bao | 包 | bao | 1 | | Sac
h303_tiao | 条 | tiao | 2 | | (pour compter les choses longues : pantalon, jupe, rue)
h303_shi | 试 | shi | 4 | | Essayer
h303_huan | 换 | huan | 4 | | Changer, échanger
h303_lan | 蓝 | lan | 2 | | Bleu
h303_lv | 绿 | lv | 4 | | Vert
h303_duan | 短 | duan | 3 | | Court
h303_jiu | 旧 | jiu | 4 | | Vieux, usé (pour les objets)
h303_xiang | 像 | xiang | 4 | | Ressembler à
h303_yiyang | 一样 | yi-yang | 2 4 | | Pareil, identique
h303_gen | 跟 | gen | 1 | | Avec ; comme (跟…一样)
h303_s_genyiyang | 我的鞋跟你的一样 | wo de xie gen ni de yi-yang | 3 0 2 1 3 0 2 4 | | Mes chaussures sont comme les tiennes
h303_s_zuoyou | 这双鞋左右不一样 | zhe shuang xie zuo-you bu yi-yang | 4 1 2 3 4 4 2 4 | | Les deux chaussures de cette paire ne sont pas pareilles | À l’atelier, si les deux chaussures d’une paire sont différentes, montre-les : 这双鞋左右不一样。
h303_s_shiyixia | 我可以试一下吗 | wo ke-yi shi yi-xia ma | 3 3 3 4 2 4 0 | 2 2 3 4 2 4 0 | Je peux l’essayer ?
h303_s_huanyishuang | 能换一双吗 | neng huan yi shuang ma | 2 4 4 1 0 | | On peut changer pour une autre paire ?
h303_s_tiaokuzi | 这条裤子太短了 | zhe tiao ku-zi tai duan le | 4 2 4 0 4 3 0 | | Ce pantalon est trop court
h303_s_lanchenshan | 我穿蓝衬衫 | wo chuan lan chen-shan | 3 1 2 4 1 | | Je porte une chemise bleue
h303_s_lvqunzi | 她的绿裙子很漂亮 | ta de lv qun-zi hen piao-liang | 1 0 4 2 0 3 4 0 | | Sa robe verte est très jolie
h303_s_jiubao | 我的包旧了 | wo de bao jiu le | 3 0 1 4 0 | | Mon sac est usé
h303_s_maozi | 你的帽子真好看 | ni de mao-zi zhen hao-kan | 3 0 4 0 1 3 4 | | Ta casquette est vraiment jolie
h303_s_xiang | 你很像你妈妈 | ni hen xiang ni ma-ma | 3 3 4 3 1 0 | 2 3 4 3 1 0 | Tu ressembles beaucoup à ta mère
h303_s_pixie | 这双皮鞋多少钱 | zhe shuang pi-xie duo-shao qian | 4 1 2 2 1 3 2 | | Combien coûtent ces chaussures en cuir ?
h303_s_huanyifu | 我去换衣服 | wo qu huan yi-fu | 3 4 4 1 0 | | Je vais me changer | Avant le travail, dis à une collègue : 我去换衣服。
'''),
 pairs=[pair(('试', 'shi', 4, 'essayer'), ('十', 'shi', 2, 'dix')), pair(('旧', 'jiu', 4, 'usé'), ('九', 'jiu', 3, 'neuf (9)'))],
 chars=chars('''
衫 | shān | chemise | 衤 | vêtement
裤 | kù | pantalon | 衤 | vêtement
裙 | qún | jupe | 衤 | vêtement
帽 | mào | chapeau | 巾 | tissu
皮 | pí | peau, cuir | 皮 | peau
换 | huàn | changer | 扌 | main
蓝 | lán | bleu | 艹 | herbe
短 | duǎn | court | 矢 | flèche
'''),
 convs=[conv('hsk3-boutique', 'Essayer une robe', '店员', 'Vendeuse', 'Samedi, tu entres dans une boutique tenue par une Chinoise.', {
  'a': node('欢迎！你想买什么？', 'Huānyíng! Nǐ xiǎng mǎi shénme?', 'Bienvenue ! Qu’est-ce que tu veux acheter ?', [
     o('我想买一条裙子。', 'Wǒ xiǎng mǎi yì tiáo qúnzi.', 'Je voudrais une robe.', True, 'b'),
     o('我想买一个裙子。', 'Wǒ xiǎng mǎi yí ge qúnzi.', '(mauvais mot pour compter)', fix='Une jupe ou une robe se compte avec 条 : « 一条裙子 ».')]),
  'b': node('这条绿的怎么样？', 'Zhè tiáo lǜ de zěnmeyàng?', 'Que penses-tu de cette verte ?', [
     o('很漂亮，我可以试一下吗？', 'Hěn piàoliang, wǒ kěyǐ shì yíxià ma?', 'Elle est très jolie, je peux l’essayer ?', True, 'c'),
     o('很漂亮，我可以一下试吗？', 'Hěn piàoliang, wǒ kěyǐ yíxià shì ma?', '(mauvais ordre)', fix='一下 se met après le verbe : « 我可以试一下吗？ »')]),
  'c': node('你穿这条很好看！', 'Nǐ chuān zhè tiáo hěn hǎokàn!', 'Elle te va très bien !', [
     o('有蓝的吗？', 'Yǒu lán de ma?', 'Vous l’avez en bleu ?', True, 'end'),
     o('有蓝吗？', 'Yǒu lán ma?', '(il manque un mot)', fix='Pour dire « une bleue », ajoute 的 : « 有蓝的吗？ »')]),
  'end': node('有，跟这条一样，你等一下。', 'Yǒu, gēn zhè tiáo yíyàng, nǐ děng yíxià.', 'Oui, la même que celle-ci. Attends un instant.', end=True)})]))

# ---------------- HSK 3 · 4 ----------------
PACKS.append(dict(id='hsk3-04', file='hsk3-04-ranger.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 4 — Ranger et nettoyer',
 desc='Poser, porter, ranger, éteindre la lumière : donner et comprendre des consignes précises avec 把. 14 mots HSK 3 et 13 phrases.',
 grammar={'title': '把 : dire ce qu’on fait d’une chose',
  'explain': 'Avec 把, on met la chose juste après 把, puis ce qu’on en fait : 把门关上 = ferme la porte. C’est la façon normale de donner une consigne précise. Après le verbe, il faut toujours quelque chose en plus (上, 了, 在 + lieu…).',
  'examples': [ex('把门关上。', 'Bǎ mén guānshang.', 'Ferme la porte.'), ex('请把鞋放在箱子里。', 'Qǐng bǎ xié fàng zài xiāngzi li.', 'Mets les chaussures dans le carton, s’il te plaît.'), ex('我把灯关了。', 'Wǒ bǎ dēng guān le.', 'J’ai éteint la lumière.'), ex('你把这个拿给经理。', 'Nǐ bǎ zhège ná gěi jīnglǐ.', 'Apporte ça au directeur.')],
  'tip': '搬 = porter quelque chose de lourd (ou déménager : 搬家) ; 拿 = prendre dans la main.'},
 items=items('''
h304_ba | 把 | ba | 3 | | (met la chose avant le verbe : 把门关上)
h304_ban | 搬 | ban | 1 | | Porter (lourd), déplacer, déménager
h304_fang | 放 | fang | 4 | | Poser, mettre
h304_na | 拿 | na | 2 | | Prendre (en main), apporter
h304_yong | 用 | yong | 4 | | Utiliser
h304_dasao | 打扫 | da-sao | 3 3 | 2 3 | Faire le ménage, nettoyer
h304_ganjing | 干净 | gan-jing | 1 4 | | Propre
h304_bingxiang | 冰箱 | bing-xiang | 1 1 | | Frigo
h304_chufang | 厨房 | chu-fang | 2 2 | | Cuisine
h304_panzi | 盘子 | pan-zi | 2 0 | | Assiette, plateau
h304_pingzi | 瓶子 | ping-zi | 2 0 | | Bouteille
h304_deng | 灯 | deng | 1 | | Lampe, lumière
h304_guan | 关 | guan | 1 | | Fermer, éteindre
h304_kongtiao | 空调 | kong-tiao | 1 2 | | Climatisation
h304_s_guanmen | 把门关上 | ba men guan-shang | 3 2 1 0 | | Ferme la porte
h304_s_guandeng | 把灯关了 | ba deng guan le | 3 1 1 0 | | Éteins la lumière | En fin de journée, dis à ta collègue : 把灯关了。
h304_s_kongtiao | 把空调打开 | ba kong-tiao da-kai | 3 1 2 3 1 | | Allume la clim
h304_s_fangxie | 把鞋放在箱子里 | ba xie fang zai xiang-zi li | 3 2 4 4 1 0 3 | | Mets les chaussures dans le carton
h304_s_na | 帮我拿一下 | bang wo na yi-xia | 1 3 2 2 4 | | Tiens-moi ça un instant
h304_s_banxiangzi | 我们一起搬箱子 | wo-men yi-qi ban xiang-zi | 3 0 4 3 1 1 0 | | Portons les cartons ensemble
h304_s_banjia | 我下个月搬家 | wo xia ge yue ban jia | 3 4 0 4 1 1 | | Je déménage le mois prochain
h304_s_dasao | 我们打扫一下车间 | wo-men da-sao yi-xia che-jian | 3 0 3 3 2 4 1 1 | 3 0 2 3 2 4 1 1 | Nettoyons un peu l’atelier
h304_s_ganjing | 桌子很干净 | zhuo-zi hen gan-jing | 1 0 3 1 4 | | La table est très propre
h304_s_yong | 这个怎么用 | zhe-ge zen-me yong | 4 0 3 0 4 | | Comment on utilise ça ? | Devant une nouvelle machine, demande au technicien : 这个怎么用？
h304_s_bingxiang | 水在冰箱里 | shui zai bing-xiang li | 3 4 1 1 3 | | L’eau est dans le frigo
h304_s_xipanzi | 我去厨房洗盘子 | wo qu chu-fang xi pan-zi | 3 4 2 2 3 2 0 | | Je vais laver les assiettes à la cuisine
h304_s_pingzi | 别把瓶子放在这儿 | bie ba ping-zi fang zai zhe-r | 2 3 2 0 4 4 4 0 | | Ne laisse pas la bouteille ici
'''),
 pairs=[pair(('搬', 'ban', 1, 'porter'), ('半', 'ban', 4, 'moitié')), pair(('拿', 'na', 2, 'prendre'), ('那', 'na', 4, 'cela'))],
 chars=chars('''
把 | bǎ | tenir, prendre | 扌 | main
搬 | bān | porter, déménager | 扌 | main
放 | fàng | poser | 攵 | action
拿 | ná | prendre | 手 | main
扫 | sǎo | balayer | 扌 | main
净 | jìng | propre | 冫 | glace
冰 | bīng | glace | 冫 | glace
灯 | dēng | lampe | 火 | feu
'''),
 convs=[conv('hsk3-fin-journee', 'Fin de journée à l’atelier', '组长', 'Cheffe d’équipe', 'Il est 17 h. Ta cheffe d’équipe te donne les dernières consignes.', {
  'a': node('{name}，把这些鞋放在箱子里。', '{name}, bǎ zhèxiē xié fàng zài xiāngzi li.', '{name}, mets ces chaussures dans le carton.', [
     o('好的，我现在就放。', 'Hǎo de, wǒ xiànzài jiù fàng.', 'D’accord, je les mets tout de suite.', True, 'b'),
     o('好的，我把放在箱子里。', 'Hǎo de, wǒ bǎ fàng zài xiāngzi li.', '(il manque la chose)', fix='Après 把, il faut dire la chose : « 我把鞋放在箱子里 ».')]),
  'b': node('箱子很重，你一个人能搬吗？', 'Xiāngzi hěn zhòng, nǐ yí ge rén néng bān ma?', 'Le carton est lourd, tu peux le porter seule ?', [
     o('太重了，我们一起搬吧。', 'Tài zhòng le, wǒmen yìqǐ bān ba.', 'C’est trop lourd, portons-le ensemble.', True, 'c'),
     o('太重了，我拿一下。', 'Tài zhòng le, wǒ ná yíxià.', '(mauvais mot)', fix='Pour une chose lourde, on dit 搬, et on demande de l’aide : « 我们一起搬吧 ».')]),
  'c': node('好。走以前，把灯和空调关了。', 'Hǎo. Zǒu yǐqián, bǎ dēng hé kōngtiáo guān le.', 'Bien. Avant de partir, éteins la lumière et la clim.', [
     o('好的，我把灯和空调都关了。', 'Hǎo de, wǒ bǎ dēng hé kōngtiáo dōu guān le.', 'C’est fait, j’ai tout éteint.', True, 'end'),
     o('好的，我关灯和空调把。', 'Hǎo de, wǒ guān dēng hé kōngtiáo bǎ.', '(mauvais ordre)', fix='把 vient avant la chose : « 我把灯和空调关了 ».')]),
  'end': node('谢谢！车间很干净，明天见！', 'Xièxie! Chējiān hěn gānjìng, míngtiān jiàn!', 'Merci ! L’atelier est bien propre, à demain !', end=True)})]))

# ---------------- HSK 3 · 5 ----------------
PACKS.append(dict(id='hsk3-05', file='hsk3-05-ville.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 5 — En ville : se repérer',
 desc='Supermarché, banque, parc, toilettes, métro, et les quatre directions pour guider quelqu’un. 16 mots HSK 3 et 12 phrases.',
 grammar={'title': '向 + direction : « vers… »',
  'explain': '向 indique la direction : 向东走 = marcher vers l’est, 向右拐 = tourner à droite. Tu peux aussi dire 往 (wǎng), c’est pareil. Pour dire « entre A et B » : 在 A 和 B 中间.',
  'examples': [ex('一直向东走。', 'Yìzhí xiàng dōng zǒu.', 'Va tout droit vers l’est.'), ex('到了路口向左拐。', 'Dào le lùkǒu xiàng zuǒ guǎi.', 'Au carrefour, tourne à gauche.'), ex('向前走五分钟就到了。', 'Xiàng qián zǒu wǔ fēnzhōng jiù dào le.', 'Avance cinq minutes et tu y es.'), ex('超市在银行和公园中间。', 'Chāoshì zài yínháng hé gōngyuán zhōngjiān.', 'Le supermarché est entre la banque et le parc.')],
  'tip': 'En chinois, on dit les directions dans l’ordre 东南西北 (est, sud, ouest, nord). « Nord-est » se dit 东北, comme la région du même nom.'},
 items=items('''
h305_chengshi | 城市 | cheng-shi | 2 4 | | Ville
h305_jiedao | 街道 | jie-dao | 1 4 | | Rue, quartier
h305_fujin | 附近 | fu-jin | 4 4 | | Près d’ici, les environs
h305_chaoshi | 超市 | chao-shi | 1 4 | | Supermarché
h305_gongyuan | 公园 | gong-yuan | 1 2 | | Parc, jardin public
h305_tushuguan | 图书馆 | tu-shu-guan | 2 1 3 | | Bibliothèque
h305_xishoujian | 洗手间 | xi-shou-jian | 3 3 1 | 2 3 1 | Toilettes
h305_ditie | 地铁 | di-tie | 4 3 | | Métro
h305_ditu | 地图 | di-tu | 4 2 | | Carte, plan
h305_dong | 东 | dong | 1 | | Est
h305_nan | 南 | nan | 2 | | Sud
h305_xi | 西 | xi | 1 | | Ouest
h305_beifang | 北方 | bei-fang | 3 1 | | Le Nord (région)
h305_zhongjian | 中间 | zhong-jian | 1 1 | | Au milieu, entre
h305_xiang | 向 | xiang | 4 | | Vers, en direction de
h305_yizhi | 一直 | yi-zhi | 4 2 | | Tout droit ; tout le temps
h305_s_xishoujian | 洗手间在哪儿 | xi-shou-jian zai na-r | 3 3 1 4 3 0 | 2 3 1 4 3 0 | Où sont les toilettes ? | Dans un restaurant chinois ou un supermarché, demande : 洗手间在哪儿？
h305_s_fujin | 附近有超市吗 | fu-jin you chao-shi ma | 4 4 3 1 4 0 | | Il y a un supermarché près d’ici ?
h305_s_xiangdong | 一直向东走 | yi-zhi xiang dong zou | 4 2 4 1 3 | | Va tout droit vers l’est
h305_s_xiangyou | 向右拐 | xiang you guai | 4 4 3 | | Tourne à droite
h305_s_zhongjian | 商店在公园和学校中间 | shang-dian zai gong-yuan he xue-xiao zhong-jian | 1 4 4 1 2 2 2 4 1 1 | | Le magasin est entre le parc et l’école
h305_s_ditie | 我们坐地铁去吧 | wo-men zuo di-tie qu ba | 3 0 4 4 3 4 0 | | Prenons le métro
h305_s_ditu | 你看一下地图 | ni kan yi-xia di-tu | 3 4 2 4 4 2 | | Regarde le plan
h305_s_chengshi | 洛美是一个大城市 | Luo-mei shi yi ge da cheng-shi | 4 3 4 2 0 4 2 4 | | Lomé est une grande ville
h305_s_beifang | 我老板是北方人 | wo lao-ban shi bei-fang ren | 3 3 3 4 3 1 2 | 2 2 3 4 3 1 2 | Mon patron vient du nord de la Chine
h305_s_dongnanxibei | 东南西北 | dong nan xi bei | 1 2 1 3 | | Est, sud, ouest, nord
h305_s_gongyuan | 我们在公园门口见 | wo-men zai gong-yuan men-kou jian | 3 0 4 1 2 2 3 4 | | Retrouvons-nous à l’entrée du parc
h305_s_tushuguan | 图书馆在学校里 | tu-shu-guan zai xue-xiao li | 2 1 3 4 2 4 3 | | La bibliothèque est dans l’école
'''),
 pairs=[pair(('图', 'tu', 2, 'image, plan'), ('土', 'tu', 3, 'terre')), pair(('东', 'dong', 1, 'est'), ('动', 'dong', 4, 'bouger'))],
 chars=chars('''
城 | chéng | ville | 土 | terre
街 | jiē | rue | 行 | marcher
超 | chāo | dépasser | 走 | marcher
园 | yuán | jardin | 囗 | enclos
图 | tú | image, plan | 囗 | enclos
铁 | tiě | fer | 钅 | métal
东 | dōng | est | 一 | un
南 | nán | sud | 十 | dix
'''),
 convs=[conv('hsk3-ville', 'Un ingénieur perdu', '工程师', 'Ingénieur chinois', 'Un ingénieur chinois arrivé à Lomé la semaine dernière te demande son chemin devant l’usine.', {
  'a': node('你好，请问附近有超市吗？', 'Nǐ hǎo, qǐngwèn fùjìn yǒu chāoshì ma?', 'Bonjour, il y a un supermarché près d’ici ?', [
     o('有，不太远。', 'Yǒu, bú tài yuǎn.', 'Oui, pas très loin.', True, 'b'),
     o('有，在附近吗。', 'Yǒu, zài fùjìn ma.', '(ce n’est pas une question)', fix='Tu réponds, pas besoin de 吗 : « 有，不太远 » (oui, pas très loin).')]),
  'b': node('怎么走？', 'Zěnme zǒu?', 'J’y vais comment ?', [
     o('一直向东走，到了路口向右拐。', 'Yìzhí xiàng dōng zǒu, dào le lùkǒu xiàng yòu guǎi.', 'Tout droit vers l’est, puis à droite au carrefour.', True, 'c'),
     o('向东一直走路口。', 'Xiàng dōng yìzhí zǒu lùkǒu.', '(phrase pas claire)', fix='Dis : « 一直向东走，到了路口向右拐 ».')]),
  'c': node('远吗？我想坐出租车。', 'Yuǎn ma? Wǒ xiǎng zuò chūzūchē.', 'C’est loin ? Je pensais prendre un taxi.', [
     o('不远，走五分钟就到了。', 'Bù yuǎn, zǒu wǔ fēnzhōng jiù dào le.', 'Non, cinq minutes à pied et tu y es.', True, 'end'),
     o('不远，五分钟走。', 'Bù yuǎn, wǔ fēnzhōng zǒu.', '(mauvais ordre)', fix='Le verbe vient avant la durée : « 走五分钟就到了 ».')]),
  'end': node('太好了，谢谢你！', 'Tài hǎo le, xièxie nǐ!', 'Super, merci beaucoup !', end=True)})]))

# ---------------- HSK 3 · 6 ----------------
PACKS.append(dict(id='hsk3-06', file='hsk3-06-bureau.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 6 — Au bureau : réunions et e-mails',
 desc='Monter au bureau, participer à une réunion, répondre au téléphone, dire les étapes dans l’ordre. 16 mots HSK 3 et 13 phrases.',
 grammar={'title': '先… 然后… 最后… : « d’abord, ensuite, enfin »',
  'explain': 'Pour donner les étapes dans l’ordre : 先 (d’abord), 然后 (ensuite), 最后 (enfin). 先 se met juste devant le verbe : 我先走了 = je pars avant vous.',
  'examples': [ex('先洗手，然后吃饭。', 'Xiān xǐ shǒu, ránhòu chī fàn.', 'D’abord on se lave les mains, ensuite on mange.'), ex('你先看一下，然后告诉我。', 'Nǐ xiān kàn yíxià, ránhòu gàosu wǒ.', 'Regarde d’abord, puis dis-moi.'), ex('先检查，然后装箱，最后写数字。', 'Xiān jiǎnchá, ránhòu zhuāng xiāng, zuìhòu xiě shùzì.', 'D’abord on contrôle, puis on met en carton, enfin on note le nombre.'), ex('我先走了。', 'Wǒ xiān zǒu le.', 'Je pars (avant vous).')],
  'tip': 'En Chine, le rez-de-chaussée s’appelle 一楼. Donc 三楼 = notre 2e étage ! 层 sert à compter les étages : 这个楼有五层.'},
 items=items('''
h306_bangongshi | 办公室 | ban-gong-shi | 4 1 4 | | Bureau (la pièce)
h306_huiyi | 会议 | hui-yi | 4 4 | | Réunion
h306_canjia | 参加 | can-jia | 1 1 | | Participer
h306_jieshu | 结束 | jie-shu | 2 4 | | Finir, se terminer
h306_lou | 楼 | lou | 2 | | Bâtiment ; étage
h306_ceng | 层 | ceng | 2 | | Étage (pour compter)
h306_dianti | 电梯 | dian-ti | 4 1 | | Ascenseur
h306_xian | 先 | xian | 1 | | D’abord
h306_ranhou | 然后 | ran-hou | 2 4 | | Ensuite
h306_zuihou | 最后 | zui-hou | 4 4 | | Enfin, en dernier
h306_mashang | 马上 | ma-shang | 3 4 | | Tout de suite
h306_gangcai | 刚才 | gang-cai | 1 2 | | Tout à l’heure (il y a un instant)
h306_youjian | 电子邮件 | dian-zi you-jian | 4 3 2 4 | | E-mail
h306_guanyu | 关于 | guan-yu | 1 2 | | Au sujet de, à propos de
h306_ban | 班 | ban | 1 | | Équipe, poste (de travail) ; classe
h306_jie | 接 | jie | 1 | | Répondre (au téléphone) ; aller chercher
h306_s_bangongshi | 经理在办公室 | jing-li zai ban-gong-shi | 1 3 4 4 1 4 | | Le directeur est dans son bureau
h306_s_sanlou | 办公室在三楼 | ban-gong-shi zai san lou | 4 1 4 4 1 2 | | Le bureau est au 2e étage (三楼)
h306_s_kaihui | 下午三点开会 | xia-wu san dian kai hui | 4 3 1 3 1 4 | | Réunion à 15 h
h306_s_canjia | 我也参加会议吗 | wo ye can-jia hui-yi ma | 3 3 1 1 4 4 0 | 2 3 1 1 4 4 0 | Je participe aussi à la réunion ?
h306_s_jieshu | 会议几点结束 | hui-yi ji dian jie-shu | 4 4 3 3 2 4 | 4 4 2 3 2 4 | La réunion finit à quelle heure ?
h306_s_mashang | 我马上来 | wo ma-shang lai | 3 3 4 2 | 2 3 4 2 | J’arrive tout de suite | Quand ton chef t’appelle, réponds : 我马上来！
h306_s_gangcai | 刚才谁打电话了 | gang-cai shei da dian-hua le | 1 2 2 3 4 4 0 | | Qui a appelé tout à l’heure ?
h306_s_jiedianhua | 我去接电话 | wo qu jie dian-hua | 3 4 1 4 4 | | Je vais répondre au téléphone
h306_s_xianranhou | 先洗手，然后吃饭 | xian xi shou ran-hou chi fan | 1 3 3 2 4 1 4 | 1 2 3 2 4 1 4 | D’abord on se lave les mains, ensuite on mange
h306_s_youjian | 我给你发电子邮件 | wo gei ni fa dian-zi you-jian | 3 3 3 1 4 3 2 4 | 2 2 3 1 4 3 2 4 | Je t’envoie un e-mail
h306_s_guanyu | 关于加班的事 | guan-yu jia ban de shi | 1 2 1 1 0 4 | | Au sujet des heures supplémentaires
h306_s_wanban | 我上晚班 | wo shang wan ban | 3 4 3 1 | | Je suis dans l’équipe du soir
h306_s_dianti | 我们坐电梯吧 | wo-men zuo dian-ti ba | 3 0 4 4 1 0 | | Prenons l’ascenseur
'''),
 pairs=[pair(('接', 'jie', 1, 'répondre, aller chercher'), ('姐', 'jie', 3, 'grande sœur')), pair(('先', 'xian', 1, 'd’abord'), ('线', 'xian', 4, 'fil'))],
 chars=chars('''
办 | bàn | faire, s’occuper de | 力 | force
室 | shì | pièce | 宀 | toit
楼 | lóu | bâtiment, étage | 木 | bois
层 | céng | étage | 尸 | abri
梯 | tī | échelle, escalier | 木 | bois
刚 | gāng | à l’instant | 刂 | couteau
然 | rán | ainsi | 灬 | feu
结 | jié | nouer, finir | 纟 | soie
'''),
 convs=[conv('hsk3-reunion', 'Une réunion avec le directeur', '秘书', 'Secrétaire', 'La secrétaire du directeur vient te voir à l’atelier.', {
  'a': node('{name}，下午三点在办公室开会，你也参加。', '{name}, xiàwǔ sān diǎn zài bàngōngshì kāi huì, nǐ yě cānjiā.', '{name}, réunion à 15 h au bureau, tu y participes aussi.', [
     o('好的。办公室在几楼？', 'Hǎo de. Bàngōngshì zài jǐ lóu?', 'D’accord. Le bureau est à quel étage ?', True, 'b'),
     o('好的。办公室在几楼吗？', 'Hǎo de. Bàngōngshì zài jǐ lóu ma?', '(un mot en trop)', fix='Avec 几, pas de 吗 : « 办公室在几楼？ »')]),
  'b': node('在三楼。你可以坐电梯。', 'Zài sān lóu. Nǐ kěyǐ zuò diàntī.', 'Au 2e étage (三楼). Tu peux prendre l’ascenseur.', [
     o('会议是关于什么的？', 'Huìyì shì guānyú shénme de?', 'La réunion, c’est à propos de quoi ?', True, 'c'),
     o('会议关于是什么？', 'Huìyì guānyú shì shénme?', '(mauvais ordre)', fix='Dis : « 会议是关于什么的？ »')]),
  'c': node('关于新的工作时间。先开会，然后一起吃饭。', 'Guānyú xīn de gōngzuò shíjiān. Xiān kāi huì, ránhòu yìqǐ chī fàn.', 'Des nouveaux horaires. D’abord la réunion, ensuite on mange ensemble.', [
     o('好的，我三点以前到。', 'Hǎo de, wǒ sān diǎn yǐqián dào.', 'D’accord, j’arrive avant 15 h.', True, 'end'),
     o('好的，我然后到。', 'Hǎo de, wǒ ránhòu dào.', '(phrase pas claire)', fix='Dis simplement l’heure : « 好的，我三点以前到 ».')]),
  'end': node('好，一会儿见！', 'Hǎo, yíhuìr jiàn!', 'Bien, à tout à l’heure !', end=True)})]))

# ---------------- HSK 3 · 7 ----------------
PACKS.append(dict(id='hsk3-07', file='hsk3-07-sentiments.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 7 — Ce que tu ressens',
 desc='Avoir peur, s’inquiéter, être triste ou satisfaite, et rassurer quelqu’un. 13 mots HSK 3 et 14 phrases.',
 grammar={'title': 'Adjectif + 极了 : « super… »',
  'explain': 'Pour dire « vraiment très », mets 极了 après l’adjectif : 好极了 = excellent, 累极了 = épuisée. C’est plus fort que 很, et on ne met pas 很 en plus.',
  'examples': [ex('我高兴极了。', 'Wǒ gāoxìng jí le.', 'Je suis super contente.'), ex('今天热极了。', 'Jīntiān rè jí le.', 'Il fait une chaleur terrible aujourd’hui.'), ex('这个菜好吃极了。', 'Zhège cài hǎochī jí le.', 'Ce plat est délicieux.'), ex('不要着急，慢慢来。', 'Bú yào zháojí, mànmàn lái.', 'Ne te presse pas, vas-y doucement.')],
  'tip': 'Pour rassurer quelqu’un, dis 别担心 (ne t’inquiète pas) ou 你放心吧 (compte sur moi). Les chefs chinois aiment beaucoup entendre 你放心吧.'},
 items=items('''
h307_haipa | 害怕 | hai-pa | 4 4 | | Avoir peur
h307_danxin | 担心 | dan-xin | 1 1 | | S’inquiéter
h307_zhaoji | 着急 | zhao-ji | 2 2 | | Être pressé, stressé
h307_nanguo | 难过 | nan-guo | 2 4 | | Triste, avoir de la peine
h307_manyi | 满意 | man-yi | 3 4 | | Satisfait
h307_fangxin | 放心 | fang-xin | 4 1 | | Être rassuré, ne pas s’en faire
h307_guanxin | 关心 | guan-xin | 1 1 | | Se soucier de quelqu’un
h307_reqing | 热情 | re-qing | 4 2 | | Chaleureux, accueillant
h307_qiguai | 奇怪 | qi-guai | 2 4 | | Bizarre, étrange
h307_ku | 哭 | ku | 1 | | Pleurer
h307_anjing | 安静 | an-jing | 1 4 | | Calme, silencieux
h307_ji | 极 | ji | 2 | | Extrêmement (…极了)
h307_a | 啊 | a | 0 | | Ah ! (à la fin d’une phrase : donne de l’émotion)
h307_s_biehaipa | 别害怕 | bie hai-pa | 2 4 4 | | N’aie pas peur
h307_s_danxinni | 我很担心你 | wo hen dan-xin ni | 3 3 1 1 3 | 2 3 1 1 3 | Je m’inquiète pour toi
h307_s_buyaozhaoji | 不要着急，慢慢来 | bu yao zhao-ji man-man lai | 2 4 2 2 4 4 2 | | Ne te presse pas, vas-y doucement | Quand une nouvelle collègue panique sur sa machine, dis-lui : 不要着急，慢慢来。
h307_s_fangxin | 你放心吧 | ni fang-xin ba | 3 4 1 0 | | Compte sur moi, sois tranquille | Quand ton chef te confie une tâche, rassure-le : 你放心吧！
h307_s_manyi | 经理很满意 | jing-li hen man-yi | 1 3 3 3 4 | 1 2 2 3 4 | Le directeur est très satisfait
h307_s_gaoxing | 我高兴极了 | wo gao-xing ji le | 3 1 4 2 0 | | Je suis super contente
h307_s_haojile | 好极了 | hao ji le | 3 2 0 | | Excellent !
h307_s_nanguo | 她很难过 | ta hen nan-guo | 1 3 2 4 | | Elle est très triste
h307_s_bieku | 别哭了 | bie ku le | 2 1 0 | | Ne pleure plus
h307_s_qiguai | 真奇怪 | zhen qi-guai | 1 2 4 | | C’est vraiment bizarre
h307_s_anjing | 请安静 | qing an-jing | 3 1 4 | | Silence, s’il vous plaît
h307_s_reqing | 中国同事很热情 | zhong-guo tong-shi hen re-qing | 1 2 2 4 3 4 2 | | Les collègues chinois sont très chaleureux
h307_s_guanxin | 谢谢你的关心 | xie-xie ni de guan-xin | 4 0 3 0 1 1 | | Merci de t’inquiéter pour moi
h307_s_shia | 是啊 | shi a | 4 0 | | Eh oui ! C’est vrai !
'''),
 pairs=[pair(('哭', 'ku', 1, 'pleurer'), ('苦', 'ku', 3, 'amer, dur')), pair(('怕', 'pa', 4, 'avoir peur'), ('爬', 'pa', 2, 'grimper'))],
 chars=chars('''
怕 | pà | avoir peur | 忄 | cœur
担 | dān | porter, assumer | 扌 | main
急 | jí | pressé | 心 | cœur
满 | mǎn | plein | 氵 | eau
情 | qíng | sentiment | 忄 | cœur
奇 | qí | étrange | 大 | grand
哭 | kū | pleurer | 口 | bouche
静 | jìng | calme | 青 | bleu-vert
'''),
 convs=[conv('hsk3-collegue-triste', 'Une collègue qui pleure', '小美', 'Collègue', 'Pendant la pause, une jeune collègue chinoise pleure dans un coin.', {
  'a': node('我……我做错了，经理很生气。', 'Wǒ… wǒ zuò cuò le, jīnglǐ hěn shēngqì.', 'J’ai… j’ai fait une erreur, le directeur est très fâché.', [
     o('别哭了，别难过。', 'Bié kū le, bié nánguò.', 'Ne pleure plus, ne sois pas triste.', True, 'b'),
     o('你奇怪极了。', 'Nǐ qíguài jí le.', 'Tu es super bizarre.', fix='Oh là, ce n’est pas gentil ! Console-la : « 别哭了，别难过 ».')]),
  'b': node('我很担心，他会不会让我走？', 'Wǒ hěn dānxīn, tā huì bu huì ràng wǒ zǒu?', 'J’ai très peur… Il va me renvoyer ?', [
     o('别担心，我们一起去跟他说。', 'Bié dānxīn, wǒmen yìqǐ qù gēn tā shuō.', 'Ne t’inquiète pas, allons lui parler ensemble.', True, 'c'),
     o('别担心，你走吧。', 'Bié dānxīn, nǐ zǒu ba.', 'Ne t’inquiète pas, va-t’en.', fix='Elle va croire que tu veux qu’elle parte ! Dis plutôt : « 别担心，我们一起去跟他说 ».')]),
  'c': node('谢谢你，{name}！你真热情。', 'Xièxie nǐ, {name}! Nǐ zhēn rèqíng.', 'Merci, {name} ! Tu es vraiment gentille.', [
     o('不客气，我们是朋友啊！', 'Bú kèqi, wǒmen shì péngyou a!', 'De rien, on est amies !', True, 'end'),
     o('不客气，我们是朋友极了。', 'Bú kèqi, wǒmen shì péngyou jí le.', '(极了 mal placé)', fix='极了 va après un adjectif, pas après un nom. Dis : « 我们是朋友啊！ »')]),
  'end': node('有你在，我放心了。', 'Yǒu nǐ zài, wǒ fàngxīn le.', 'Avec toi à côté, je suis rassurée.', end=True)})]))

# ---------------- HSK 3 · 8 ----------------
PACKS.append(dict(id='hsk3-08', file='hsk3-08-argent.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 8 — L’argent : payer, prêter, rendre',
 desc='Compter la monnaie, dépenser, prêter et rendre de l’argent, choisir une boisson. 15 mots HSK 3 et 14 phrases.',
 grammar={'title': '只 et 才 : « seulement »',
  'explain': '只 = seulement, devant le verbe : 我只有一百块 = je n’ai que cent. 才 = « seulement » quand c’est plus tard (ou moins) que prévu : 他十点才来 = il n’est arrivé qu’à 10 h.',
  'examples': [ex('我只有一百块。', 'Wǒ zhǐ yǒu yì bǎi kuài.', 'Je n’ai que cent.'), ex('我只喝水。', 'Wǒ zhǐ hē shuǐ.', 'Je ne bois que de l’eau.'), ex('我下个月才有钱。', 'Wǒ xià ge yuè cái yǒu qián.', 'Je n’aurai de l’argent que le mois prochain.'), ex('他十点才来。', 'Tā shí diǎn cái lái.', 'Il n’est arrivé qu’à 10 h.')],
  'tip': 'Sur les étiquettes, on lit 元, 角, 分 ; à l’oral, on dit 块 et 毛 : 3,50 = 三块五. Et 还 se lit huán quand il veut dire « rendre » (还钱).'},
 items=items('''
h308_yigong | 一共 | yi-gong | 2 4 | | En tout
h308_zhezhong | 这种 | zhe-zhong | 4 3 | | Cette sorte, ce genre (种 = sorte)
h308_jiao | 角 | jiao | 3 | | Dixième de yuan (毛 à l’oral)
h308_fen | 分 | fen | 1 | | Centime ; minute
h308_huaqian | 花钱 | hua qian | 1 2 | | Dépenser de l’argent
h308_jie | 借 | jie | 4 | | Prêter, emprunter
h308_huanqian | 还钱 | huan-qian | 2 2 | | Rendre l’argent
h308_zhiyou | 只有 | zhi-you | 3 3 | 2 3 | Seulement, il n’y a que (只 = seulement)
h308_cai | 才 | cai | 2 | | Seulement ; pas avant (plus tard que prévu)
h308_cha | 差 | cha | 4 | | Manquer, il manque
h308_yinhang | 银行 | yin-hang | 2 2 | | Banque
h308_guozhi | 果汁 | guo-zhi | 3 1 | | Jus de fruits
h308_pijiu | 啤酒 | pi-jiu | 2 3 | | Bière
h308_yinliao | 饮料 | yin-liao | 3 4 | | Boisson
h308_xinxian | 新鲜 | xin-xian | 1 1 | | Frais
h308_s_yigong | 一共三百块 | yi-gong san bai kuai | 2 4 1 3 4 | | Trois cents en tout
h308_s_sankuaiwu | 三块五 | san kuai wu | 1 4 3 | | Trois yuans cinquante
h308_s_zhiyou | 我只有一百块 | wo zhi-you yi bai kuai | 3 3 3 4 3 4 | 2 2 3 4 3 4 | Je n’ai que cent
h308_s_jieqian | 你能借我一点儿钱吗 | ni neng jie wo yi-dian-r qian ma | 3 2 4 3 4 3 0 2 0 | | Tu peux me prêter un peu d’argent ?
h308_s_huangei | 我明天还给你 | wo ming-tian huan-gei ni | 3 2 1 2 3 3 | 3 2 1 2 2 3 | Je te le rends demain | Si tu empruntes de l’argent à une collègue, rassure-la : 我明天还给你。
h308_s_cai | 我下个月才有钱 | wo xia ge yue cai you qian | 3 4 0 4 2 3 2 | | Je n’aurai de l’argent que le mois prochain
h308_s_cha | 还差十块 | hai cha shi kuai | 2 4 2 4 | | Il manque encore dix
h308_s_chawufen | 差五分八点 | cha wu fen ba dian | 4 3 1 1 3 | | Huit heures moins cinq
h308_s_huaqian | 你花了多少钱 | ni hua le duo-shao qian | 3 1 0 1 3 2 | | Tu as dépensé combien ?
h308_s_yinhang | 我去银行取钱 | wo qu yin-hang qu qian | 3 4 2 2 3 2 | | Je vais retirer de l’argent à la banque
h308_s_nazhong | 你要哪种饮料 | ni yao na zhong yin-liao | 3 4 3 3 3 4 | 3 4 2 2 3 4 | Tu veux quelle boisson ?
h308_s_guozhi | 来一杯果汁 | lai yi bei guo-zhi | 2 4 1 3 1 | | Un jus de fruits, s’il te plaît
h308_s_pijiu | 我不喝啤酒 | wo bu he pi-jiu | 3 4 1 2 3 | | Je ne bois pas de bière
h308_s_xinxian | 这种水果很新鲜 | zhe zhong shui-guo hen xin-xian | 4 3 3 3 3 1 1 | 4 2 2 2 3 1 1 | Ces fruits sont très frais
'''),
 pairs=[pair(('借', 'jie', 4, 'prêter'), ('姐', 'jie', 3, 'grande sœur')), pair(('才', 'cai', 2, 'seulement'), ('菜', 'cai', 4, 'plat, légume'))],
 chars=chars('''
共 | gòng | ensemble | 八 | huit
种 | zhǒng | sorte | 禾 | céréale
角 | jiǎo | corne ; dixième de yuan | 角 | corne
借 | jiè | prêter | 亻 | personne
还 | huán | rendre (aussi hái : encore) | 辶 | marche
只 | zhǐ | seulement | 口 | bouche
银 | yín | argent (métal) | 钅 | métal
酒 | jiǔ | alcool | 酉 | jarre
'''),
 convs=[conv('hsk3-preter', 'Prêter de l’argent', '小张', 'Collègue', 'C’est la fin du mois. Un collègue chinois vient te voir, un peu gêné.', {
  'a': node('{name}，你能借我两百块吗？', '{name}, nǐ néng jiè wǒ liǎng bǎi kuài ma?', '{name}, tu peux me prêter deux cents ?', [
     o('我只有一百块，可以吗？', 'Wǒ zhǐ yǒu yì bǎi kuài, kěyǐ ma?', 'Je n’ai que cent, ça va ?', True, 'b'),
     o('我才有一百块。', 'Wǒ cái yǒu yì bǎi kuài.', '(mauvais mot)', fix='Ici, pour « seulement », c’est 只 : « 我只有一百块 ».')]),
  'b': node('可以，谢谢！我下个星期还给你。', 'Kěyǐ, xièxie! Wǒ xià ge xīngqī huán gěi nǐ.', 'Oui, merci ! Je te rends ça la semaine prochaine.', [
     o('好的，不着急。', 'Hǎo de, bù zháojí.', 'D’accord, rien ne presse.', True, 'c'),
     o('好的，你借我。', 'Hǎo de, nǐ jiè wǒ.', 'D’accord, prête-moi.', fix='C’est lui qui va rendre l’argent. Dis : « 好的，不着急 » (rien ne presse).')]),
  'c': node('你真好！我请你喝饮料吧，你喝什么？', 'Nǐ zhēn hǎo! Wǒ qǐng nǐ hē yǐnliào ba, nǐ hē shénme?', 'Tu es gentille ! Je t’offre une boisson, tu prends quoi ?', [
     o('来一杯果汁吧。', 'Lái yì bēi guǒzhī ba.', 'Un jus de fruits, alors.', True, 'end'),
     o('来一个果汁吧。', 'Lái yí ge guǒzhī ba.', '(mauvais mot pour compter)', fix='Pour une boisson, on compte avec 杯 (verre) : « 来一杯果汁吧 ».')]),
  'end': node('好，我去买！', 'Hǎo, wǒ qù mǎi!', 'D’accord, je vais l’acheter !', end=True)})]))

# ---------------- HSK 3 · 9 ----------------
PACKS.append(dict(id='hsk3-09', file='hsk3-09-saisons.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 9 — Saisons, soleil et nuages',
 desc='Les quatre saisons, le vent, le soleil, la lune, et dire que ça change « de plus en plus ». 12 mots HSK 3 et 14 phrases.',
 grammar={'title': '越来越 + adjectif : « de plus en plus »',
  'explain': '越来越 + adjectif montre que ça change peu à peu : 越来越热 = de plus en plus chaud. On ajoute souvent 了 à la fin. Pas de 很 : on dit 越来越好, jamais 越来越很好.',
  'examples': [ex('天气越来越热了。', 'Tiānqì yuè lái yuè rè le.', 'Il fait de plus en plus chaud.'), ex('你的汉语越来越好了。', 'Nǐ de Hànyǔ yuè lái yuè hǎo le.', 'Ton chinois est de mieux en mieux.'), ex('工作越来越忙。', 'Gōngzuò yuè lái yuè máng.', 'Le travail est de plus en plus chargé.'), ex('东西越来越贵了。', 'Dōngxi yuè lái yuè guì le.', 'Tout devient de plus en plus cher.')],
  'tip': 'Les saisons se disent avec 天 : 春天, 夏天, 秋天, 冬天. Au Togo, on parle plutôt de saison des pluies (雨季, yǔjì) et de saison sèche (旱季, hànjì).'},
 items=items('''
h309_chun | 春 | chun | 1 | | Printemps
h309_xia | 夏 | xia | 4 | | Été
h309_qiu | 秋 | qiu | 1 | | Automne
h309_dong | 冬 | dong | 1 | | Hiver
h309_jijie | 季节 | ji-jie | 4 2 | | Saison
h309_guafeng | 刮风 | gua feng | 1 1 | | Il y a du vent (le vent souffle)
h309_taiyang | 太阳 | tai-yang | 4 2 | | Soleil
h309_yueliang | 月亮 | yue-liang | 4 0 | | Lune
h309_yun | 云 | yun | 2 | | Nuage
h309_bianhua | 变化 | bian-hua | 4 4 | | Changement ; changer
h309_yue | 越 | yue | 4 | | De plus en plus (越来越)
h309_san | 伞 | san | 3 | | Parapluie
h309_s_re | 天气越来越热了 | tian-qi yue lai yue re le | 1 4 4 2 4 4 0 | | Il fait de plus en plus chaud
h309_s_hanyu | 你的汉语越来越好了 | ni de Han-yu yue lai yue hao le | 3 0 4 3 4 2 4 3 0 | | Ton chinois est de mieux en mieux
h309_s_mang | 工作越来越忙 | gong-zuo yue lai yue mang | 1 4 4 2 4 2 | | Le travail est de plus en plus chargé
h309_s_guafeng | 今天刮风了 | jin-tian gua feng le | 1 1 1 1 0 | | Il y a du vent aujourd’hui
h309_s_daisan | 带伞吧，要下雨了 | dai san ba yao xia yu le | 4 3 0 4 4 3 0 | | Prends un parapluie, il va pleuvoir | Le matin, s’il y a des nuages, dis à ta collègue : 带伞吧，要下雨了。
h309_s_taiyang | 太阳出来了 | tai-yang chu-lai le | 4 2 1 2 0 | | Le soleil est sorti
h309_s_yueliang | 月亮真漂亮 | yue-liang zhen piao-liang | 4 0 1 4 0 | | La lune est vraiment belle
h309_s_yun | 天上有很多云 | tian-shang you hen duo yun | 1 0 3 3 1 2 | 1 0 2 3 1 2 | Il y a beaucoup de nuages dans le ciel
h309_s_jijie | 你最喜欢哪个季节 | ni zui xi-huan na-ge ji-jie | 3 4 3 0 3 0 4 2 | | Quelle saison préfères-tu ?
h309_s_duoge | 多哥没有冬天 | Duo-ge mei-you dong-tian | 1 1 2 3 1 1 | | Au Togo, il n’y a pas d’hiver
h309_s_xiatian | 中国的夏天很热 | zhong-guo de xia-tian hen re | 1 2 0 4 1 3 4 | | En Chine, l’été est très chaud
h309_s_chuntian | 春天来了 | chun-tian lai le | 1 1 2 0 | | Le printemps est arrivé
h309_s_bianhua | 天气变化很大 | tian-qi bian-hua hen da | 1 4 4 4 3 4 | | Le temps change beaucoup
h309_s_qiutian | 北京的秋天最漂亮 | Bei-jing de qiu-tian zui piao-liang | 3 1 0 1 1 4 4 0 | | À Pékin, l’automne est la plus belle saison
'''),
 pairs=[pair(('伞', 'san', 3, 'parapluie'), ('三', 'san', 1, 'trois')), pair(('秋', 'qiu', 1, 'automne'), ('球', 'qiu', 2, 'ballon'))],
 chars=chars('''
春 | chūn | printemps | 日 | soleil
夏 | xià | été | 夊 | pas lent
秋 | qiū | automne | 禾 | céréale
冬 | dōng | hiver | 夂 | pas lent
季 | jì | saison | 子 | enfant
刮 | guā | souffler (le vent) | 刂 | couteau
阳 | yáng | soleil | 阝 | colline
云 | yún | nuage | 二 | deux
'''),
 convs=[conv('hsk3-meteo', 'Il va pleuvoir', '李师傅', 'Technicien chinois', 'Un technicien chinois arrivé à Lomé le mois dernier regarde le ciel.', {
  'a': node('这里的天气跟中国不一样。', 'Zhèlǐ de tiānqì gēn Zhōngguó bù yíyàng.', 'Le temps ici n’est pas comme en Chine.', [
     o('对，多哥没有冬天。', 'Duì, Duōgē méiyǒu dōngtiān.', 'Oui, au Togo il n’y a pas d’hiver.', True, 'b'),
     o('对，多哥的冬天很冷。', 'Duì, Duōgē de dōngtiān hěn lěng.', 'Oui, l’hiver au Togo est très froid.', fix='Au Togo il fait chaud toute l’année ! Dis : « 对，多哥没有冬天 ».')]),
  'b': node('最近天气越来越热了。', 'Zuìjìn tiānqì yuè lái yuè rè le.', 'Ces jours-ci, il fait de plus en plus chaud.', [
     o('是啊，三月最热。', 'Shì a, sān yuè zuì rè.', 'Eh oui, mars est le mois le plus chaud.', True, 'c'),
     o('是啊，越来越很热。', 'Shì a, yuè lái yuè hěn rè.', '(un mot en trop)', fix='Pas de 很 après 越来越 : « 越来越热 ».')]),
  'c': node('你看，天上有很多云。', 'Nǐ kàn, tiānshang yǒu hěn duō yún.', 'Regarde, il y a plein de nuages.', [
     o('要下雨了，带伞吧！', 'Yào xià yǔ le, dài sǎn ba!', 'Il va pleuvoir, prends un parapluie !', True, 'end'),
     o('要刮雨了。', 'Yào guā yǔ le.', '(mauvais mot)', fix='刮 va avec le vent (刮风). Pour la pluie : « 要下雨了，带伞吧！ »')]),
  'end': node('谢谢！我马上去拿伞。', 'Xièxie! Wǒ mǎshàng qù ná sǎn.', 'Merci ! Je vais tout de suite chercher un parapluie.', end=True)})]))

# ---------------- HSK 3 · 10 ----------------
PACKS.append(dict(id='hsk3-10', file='hsk3-10-nature.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 10 — Nature, animaux et sortie',
 desc='Arbres, fleurs, animaux, randonnée, vélo et photos, et dire « encore plus… que ». 13 mots HSK 3 et 14 phrases.',
 grammar={'title': 'A 比 B 更 + adjectif : « encore plus… que »',
  'explain': 'Tu connais déjà 比. Avec 更, tu dis « encore plus » : 北京比洛美更冷 = Pékin est encore plus froid que Lomé. 更 se met juste devant l’adjectif. Attention : jamais 很 avec 比.',
  'examples': [ex('北京比洛美更冷。', 'Běijīng bǐ Luòměi gèng lěng.', 'Pékin est encore plus froid que Lomé.'), ex('这双鞋更便宜。', 'Zhè shuāng xié gèng piányi.', 'Cette paire est encore moins chère.'), ex('骑摩托车比走路更快。', 'Qí mótuōchē bǐ zǒu lù gèng kuài.', 'À moto, c’est encore plus rapide qu’à pied.'), ex('我更喜欢熊猫。', 'Wǒ gèng xǐhuan xióngmāo.', 'Je préfère les pandas.')],
  'tip': '骑 = monter à califourchon : 骑马 (cheval), 骑自行车 (vélo), 骑摩托车 (moto). Pour la voiture ou le bus, on dit 坐.'},
 items=items('''
h310_cao | 草 | cao | 3 | | Herbe
h310_shu | 树 | shu | 4 | | Arbre
h310_hua | 花 | hua | 1 | | Fleur
h310_dongwu | 动物 | dong-wu | 4 4 | | Animal
h310_xiongmao | 熊猫 | xiong-mao | 2 1 | | Panda
h310_niao | 鸟 | niao | 3 | | Oiseau
h310_ma | 马 | ma | 3 | | Cheval
h310_he | 河 | he | 2 | | Rivière, fleuve
h310_pashan | 爬山 | pa shan | 2 1 | | Faire de la montagne, randonner
h310_qi | 骑 | qi | 2 | | Monter (à vélo, à moto, à cheval)
h310_zhaopian | 照片 | zhao-pian | 4 4 | | Photo
h310_zhaoxiangji | 照相机 | zhao-xiang-ji | 4 4 1 | | Appareil photo
h310_geng | 更 | geng | 4 | | Encore plus
h310_s_bigeng | 北京比洛美更冷 | Bei-jing bi Luo-mei geng leng | 3 1 3 4 3 4 3 | | Pékin est encore plus froid que Lomé
h310_s_genghao | 这个更好 | zhe-ge geng hao | 4 0 4 3 | | Celui-ci est encore mieux
h310_s_qimotuo | 我骑摩托车上班 | wo qi mo-tuo-che shang-ban | 3 2 2 1 1 4 1 | | Je vais au travail à moto
h310_s_zixingche | 你会骑自行车吗 | ni hui qi zi-xing-che ma | 3 4 2 4 2 1 0 | | Tu sais faire du vélo ?
h310_s_ma | 他骑马 | ta qi ma | 1 2 3 | | Il monte à cheval
h310_s_pashan | 周末我们去爬山吧 | zhou-mo wo-men qu pa shan ba | 1 4 3 0 4 2 1 0 | | Ce week-end, allons faire une randonnée
h310_s_zhaopian | 我们照一张照片吧 | wo-men zhao yi zhang zhao-pian ba | 3 0 4 4 1 4 4 0 | | Prenons une photo !
h310_s_kanzhaopian | 给你看我的照片 | gei ni kan wo de zhao-pian | 3 3 4 3 0 4 4 | 2 3 4 3 0 4 4 | Je te montre mes photos | Montre une photo de ta famille à une collègue chinoise : 给你看我的照片。
h310_s_xiongmao | 熊猫很可爱 | xiong-mao hen ke-ai | 2 1 3 3 4 | 2 1 2 3 4 | Les pandas sont très mignons
h310_s_niao | 树上有一只鸟 | shu-shang you yi-zhi niao | 4 0 3 4 1 3 | | Il y a un oiseau dans l’arbre
h310_s_hua | 这些花真漂亮 | zhe-xie hua zhen piao-liang | 4 1 1 1 4 0 | | Ces fleurs sont vraiment belles
h310_s_cao | 别在草上走 | bie zai cao-shang zou | 2 4 3 0 3 | | Ne marche pas sur l’herbe
h310_s_he | 河里有鱼 | he li you yu | 2 3 3 2 | 2 2 3 2 | Il y a des poissons dans la rivière
h310_s_dongwu | 你喜欢什么动物 | ni xi-huan shen-me dong-wu | 3 3 0 2 0 4 4 | 2 3 0 2 0 4 4 | Quel animal aimes-tu ?
'''),
 pairs=[pair(('马', 'ma', 3, 'cheval'), ('妈', 'ma', 1, 'maman')), pair(('花', 'hua', 1, 'fleur'), ('话', 'hua', 4, 'parole'))],
 chars=chars('''
草 | cǎo | herbe | 艹 | herbe
树 | shù | arbre | 木 | bois
花 | huā | fleur ; dépenser | 艹 | herbe
物 | wù | chose, être vivant | 牛 | bœuf
熊 | xióng | ours | 灬 | feu
猫 | māo | chat | 犭 | animal
鸟 | niǎo | oiseau | 鸟 | oiseau
骑 | qí | monter à cheval, à vélo | 马 | cheval
'''),
 convs=[conv('hsk3-dimanche', 'Une sortie le dimanche', '小王', 'Collègue', 'Un collègue chinois veut découvrir les environs de Lomé.', {
  'a': node('周末你想去哪儿玩？', 'Zhōumò nǐ xiǎng qù nǎr wán?', 'Ce week-end, tu veux aller où ?', [
     o('我们去爬山吧！', 'Wǒmen qù pá shān ba!', 'Allons faire une randonnée en montagne !', True, 'b'),
     o('我们去骑山吧！', 'Wǒmen qù qí shān ba!', '(mauvais verbe)', fix='Pour la montagne, on dit 爬山 (grimper) : « 我们去爬山吧！ »')]),
  'b': node('好啊！坐车还是骑摩托车？', 'Hǎo a! Zuò chē háishi qí mótuōchē?', 'Bonne idée ! En voiture ou à moto ?', [
     o('坐车吧，坐车比骑摩托车更舒服。', 'Zuò chē ba, zuò chē bǐ qí mótuōchē gèng shūfu.', 'En voiture, c’est plus confortable qu’à moto.', True, 'c'),
     o('坐车比骑摩托车很舒服。', 'Zuò chē bǐ qí mótuōchē hěn shūfu.', '(很 interdit avec 比)', fix='Avec 比, pas de 很 : mets 更 : « 坐车比骑摩托车更舒服 ».')]),
  'c': node('别忘了带照相机！', 'Bié wàng le dài zhàoxiàngjī!', 'N’oublie pas l’appareil photo !', [
     o('好，我们照很多照片！', 'Hǎo, wǒmen zhào hěn duō zhàopiàn!', 'Oui, on va prendre plein de photos !', True, 'end'),
     o('好，我们照很多照相机！', 'Hǎo, wǒmen zhào hěn duō zhàoxiàngjī!', '(mauvais mot)', fix='照相机 = l’appareil ; ce qu’on prend, ce sont des 照片 : « 我们照很多照片！ »')]),
  'end': node('太好了！星期天见！', 'Tài hǎo le! Xīngqītiān jiàn!', 'Super ! À dimanche !', end=True)})],
 bonus=[{'h': '车到山前必有路', 'p': 'chē dào shān qián bì yǒu lù', 'fr': 'Il y a toujours une solution', 'note': 'Mot à mot « quand la voiture arrive devant la montagne, il y a forcément une route ».'}]))

# ---------------- HSK 3 · 11 ----------------
PACKS.append(dict(id='hsk3-11', file='hsk3-11-temps.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 11 — Avant, après, toujours, enfin',
 desc='Les quarts d’heure, le week-end, les fêtes, et dire « avant de… », « après… », « souvent », « enfin ». 14 mots HSK 3 et 15 phrases.',
 grammar={'title': '…以前 / …以后 : « avant de… / après… »',
  'explain': 'En chinois, 以前 (avant) et 以后 (après) se mettent APRÈS l’action ou l’heure : 下班以后 = après le travail, 睡觉以前 = avant de dormir, 八点以前 = avant 8 h. Seuls au début de la phrase, ils veulent dire « autrefois » et « plus tard ».',
  'examples': [ex('下班以后我去超市。', 'Xià bān yǐhòu wǒ qù chāoshì.', 'Après le travail, je vais au supermarché.'), ex('睡觉以前我刷牙。', 'Shuìjiào yǐqián wǒ shuā yá.', 'Avant de dormir, je me brosse les dents.'), ex('八点以前要到。', 'Bā diǎn yǐqián yào dào.', 'Il faut arriver avant 8 h.'), ex('我以前不会说汉语。', 'Wǒ yǐqián bú huì shuō Hànyǔ.', 'Avant, je ne savais pas parler chinois.')],
  'tip': '一刻 = un quart d’heure : 八点一刻 = 8 h 15 ; 差一刻五点 = 5 h moins le quart. 半 = et demie : 三点半 = 3 h 30.'},
 items=items('''
h311_ban | 半 | ban | 4 | | Demi, moitié
h311_ke | 刻 | ke | 4 | | Quart d’heure
h311_zhoumo | 周末 | zhou-mo | 1 4 | | Week-end
h311_jieri | 节日 | jie-ri | 2 4 | | Fête, jour férié
h311_guoqu | 过去 | guo-qu | 4 4 | | Le passé, autrefois
h311_yiqian | 以前 | yi-qian | 3 2 | | Avant, autrefois
h311_yihou | 以后 | yi-hou | 3 4 | | Après, plus tard
h311_yihuir | 一会儿 | yi-hui-r | 2 4 0 | | Un moment, un petit instant
h311_jiu | 久 | jiu | 3 | | Longtemps
h311_zuijin | 最近 | zui-jin | 4 4 | | Ces derniers temps
h311_zhongyu | 终于 | zhong-yu | 1 2 | | Enfin (après une longue attente)
h311_zongshi | 总是 | zong-shi | 3 4 | | Toujours (à chaque fois)
h311_jingchang | 经常 | jing-chang | 1 2 | | Souvent
h311_duan | 段 | duan | 4 | | Période, morceau (一段时间)
h311_s_sandianban | 三点半 | san dian ban | 1 3 4 | | Trois heures et demie
h311_s_yike | 八点一刻 | ba dian yi ke | 1 3 2 4 | | Huit heures et quart
h311_s_chayike | 差一刻五点 | cha yi ke wu dian | 4 2 4 3 3 | 4 2 4 2 3 | Cinq heures moins le quart
h311_s_xiabanyihou | 下班以后我去超市 | xia-ban yi-hou wo qu chao-shi | 4 1 3 4 3 4 1 4 | | Après le travail, je vais au supermarché
h311_s_shuijiaoyiqian | 睡觉以前我刷牙 | shui-jiao yi-qian wo shua-ya | 4 4 3 2 3 1 2 | | Avant de dormir, je me brosse les dents
h311_s_yiqian | 我以前不会说汉语 | wo yi-qian bu hui shuo Han-yu | 3 3 2 2 4 1 4 3 | 2 3 2 2 4 1 4 3 | Avant, je ne savais pas parler chinois
h311_s_yihuir | 等一会儿 | deng yi-hui-r | 3 2 4 0 | | Attends un moment
h311_s_haojiu | 好久不见 | hao jiu bu jian | 3 3 2 4 | 2 3 2 4 | Ça fait longtemps ! | Quand tu revois un collègue chinois après ses congés, dis-lui : 好久不见！
h311_s_zhoumo | 周末你做什么 | zhou-mo ni zuo shen-me | 1 4 3 4 2 0 | | Qu’est-ce que tu fais le week-end ?
h311_s_zuijin | 最近怎么样 | zui-jin zen-me-yang | 4 4 3 0 4 | | Comment ça va, ces temps-ci ?
h311_s_zhongyu | 终于下班了 | zhong-yu xia-ban le | 1 2 4 1 0 | | Enfin la fin du travail !
h311_s_zongshi | 他总是迟到 | ta zong-shi chi-dao | 1 3 4 2 4 | | Il est toujours en retard
h311_s_jingchang | 我经常加班 | wo jing-chang jia ban | 3 1 2 1 1 | | Je fais souvent des heures supplémentaires
h311_s_jieri | 节日快乐 | jie-ri kuai-le | 2 4 4 4 | | Bonne fête !
h311_s_duan | 这段时间很忙 | zhe duan shi-jian hen mang | 4 4 2 1 3 2 | | En ce moment, c’est très chargé
'''),
 pairs=[pair(('久', 'jiu', 3, 'longtemps'), ('就', 'jiu', 4, 'tout de suite')), pair(('刻', 'ke', 4, 'quart d’heure'), ('可', 'ke', 3, 'pouvoir (可以)'))],
 chars=chars('''
刻 | kè | quart d’heure ; graver | 刂 | couteau
末 | mò | fin | 木 | bois
节 | jié | fête ; nœud | 艹 | herbe
久 | jiǔ | longtemps | 丿 | trait oblique
最 | zuì | le plus | 日 | soleil
终 | zhōng | fin | 纟 | soie
总 | zǒng | toujours | 心 | cœur
常 | cháng | souvent | 巾 | tissu
'''),
 convs=[conv('hsk3-retour', 'Le retour du directeur', '陈经理', 'Directeur', 'Le directeur rentre de Chine après un mois de vacances.', {
  'a': node('{name}，好久不见！', '{name}, hǎo jiǔ bú jiàn!', '{name}, ça fait longtemps !', [
     o('好久不见！您终于回来了！', 'Hǎo jiǔ bú jiàn! Nín zhōngyú huílai le!', 'Ça fait longtemps ! Vous voilà enfin de retour !', True, 'b'),
     o('好久见！', 'Hǎo jiǔ jiàn!', '(il manque un mot)', fix='Il manque 不 : « 好久不见！ » (mot à mot « longtemps pas vu »).')]),
  'b': node('最近工作怎么样？', 'Zuìjìn gōngzuò zěnmeyàng?', 'Comment ça se passe au travail, ces temps-ci ?', [
     o('很忙，我们经常加班。', 'Hěn máng, wǒmen jīngcháng jiā bān.', 'Très chargé, on fait souvent des heures sup.', True, 'c'),
     o('很忙，我们加班经常。', 'Hěn máng, wǒmen jiā bān jīngcháng.', '(mauvais ordre)', fix='经常 se met devant le verbe : « 我们经常加班 ».')]),
  'c': node('下午开会以前，你来一下我的办公室。', 'Xiàwǔ kāi huì yǐqián, nǐ lái yíxià wǒ de bàngōngshì.', 'Cet après-midi, avant la réunion, passe à mon bureau.', [
     o('好的，我一会儿就来。', 'Hǎo de, wǒ yíhuìr jiù lái.', 'D’accord, je viens dans un instant.', True, 'end'),
     o('好的，以前开会我来。', 'Hǎo de, yǐqián kāi huì wǒ lái.', '(mauvais ordre)', fix='以前 se met après l’action : « 开会以前我来 ». Ou simplement : « 我一会儿就来 ».')]),
  'end': node('好，我等你。', 'Hǎo, wǒ děng nǐ.', 'Bien, je t’attends.', end=True)})]))

# ---------------- HSK 3 · 12 ----------------
PACKS.append(dict(id='hsk3-12', file='hsk3-12-ecole.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 12 — Cours du soir et devoirs',
 desc='Le tableau, les devoirs, réviser, les notes, les matières de l’école, et dire le résultat d’une action : fini, compris, écrit faux. 13 mots HSK 3 et 15 phrases.',
 grammar={'title': 'Verbe + résultat : 做完, 听懂, 写错',
  'explain': 'En chinois, on ajoute souvent après le verbe un petit mot qui dit le résultat : 做完 = faire jusqu’au bout (finir), 听懂 = écouter et comprendre, 写错 = écrire faux, 洗干净 = laver jusqu’à ce que ce soit propre. Négation avec 没 : 我没听懂 = je n’ai pas compris.',
  'examples': [ex('我做完作业了。', 'Wǒ zuò wán zuòyè le.', 'J’ai fini mes devoirs.'), ex('你听懂了吗？', 'Nǐ tīng dǒng le ma?', 'Tu as compris ?'), ex('我没听懂。', 'Wǒ méi tīng dǒng.', 'Je n’ai pas compris.'), ex('这个字我写错了。', 'Zhège zì wǒ xiě cuò le.', 'J’ai mal écrit ce caractère.')],
  'tip': '笔记本 veut dire « cahier », mais aussi « ordinateur portable » (笔记本电脑).'},
 items=items('''
h312_nianji | 年级 | nian-ji | 2 2 | | Année (de classe) : 三年级 = 3e année
h312_heiban | 黑板 | hei-ban | 1 3 | | Tableau (noir)
h312_zuoye | 作业 | zuo-ye | 4 4 | | Devoirs
h312_fuxi | 复习 | fu-xi | 4 2 | | Réviser
h312_lianxi | 练习 | lian-xi | 4 2 | | S’exercer ; exercice
h312_chengji | 成绩 | cheng-ji | 2 4 | | Résultats, notes
h312_shuxue | 数学 | shu-xue | 4 2 | | Mathématiques
h312_lishi | 历史 | li-shi | 4 3 | | Histoire (la matière)
h312_tiyu | 体育 | ti-yu | 3 4 | | Sport (à l’école)
h312_xiaozhang | 校长 | xiao-zhang | 4 3 | | Directeur, directrice d’école
h312_juzi | 句子 | ju-zi | 4 0 | | Phrase
h312_ciyu | 词语 | ci-yu | 2 3 | | Mots, expressions
h312_bijiben | 笔记本 | bi-ji-ben | 3 4 3 | | Cahier ; ordinateur portable
h312_s_zuowan | 我做完作业了 | wo zuo-wan zuo-ye le | 3 4 2 4 4 0 | | J’ai fini mes devoirs
h312_s_tingdong | 你听懂了吗 | ni ting-dong le ma | 3 1 3 0 0 | | Tu as compris ? | Après avoir expliqué une consigne à une nouvelle collègue chinoise, demande-lui : 你听懂了吗？
h312_s_meitingdong | 我没听懂 | wo mei ting-dong | 3 2 1 3 | | Je n’ai pas compris
h312_s_xiecuo | 这个字我写错了 | zhe-ge zi wo xie-cuo le | 4 0 4 3 3 4 0 | 4 0 4 2 3 4 0 | J’ai mal écrit ce caractère
h312_s_xiganjing | 把手洗干净 | ba shou xi gan-jing | 3 3 3 1 4 | 2 2 3 1 4 | Lave-toi bien les mains | Après avoir travaillé avec la colle, rappelle à tes collègues : 把手洗干净。
h312_s_fuxi | 我每天晚上复习 | wo mei-tian wan-shang fu-xi | 3 3 1 3 0 4 2 | 2 3 1 3 0 4 2 | Je révise tous les soirs
h312_s_lianxi | 我们练习一下 | wo-men lian-xi yi-xia | 3 0 4 2 2 4 | | Exerçons-nous un peu
h312_s_chengji | 我的成绩很好 | wo de cheng-ji hen hao | 3 0 2 4 3 3 | 3 0 2 4 2 3 | J’ai de bonnes notes
h312_s_shuxue | 我女儿喜欢数学 | wo nv-er xi-huan shu-xue | 3 3 2 3 0 4 2 | 2 3 2 3 0 4 2 | Ma fille aime les maths
h312_s_nianji | 她上三年级 | ta shang san nian-ji | 1 4 1 2 2 | | Elle est en 3e année (CE2)
h312_s_heiban | 大家看黑板 | da-jia kan hei-ban | 4 1 4 1 3 | | Regardez tous le tableau
h312_s_juzi | 这个句子是什么意思 | zhe-ge ju-zi shi shen-me yi-si | 4 0 4 0 4 2 0 4 0 | | Que veut dire cette phrase ?
h312_s_bijiben | 我把词语写在笔记本上 | wo ba ci-yu xie zai bi-ji-ben shang | 3 3 2 3 3 4 3 4 3 0 | 2 3 2 2 3 4 3 4 3 0 | J’écris les mots dans mon cahier
h312_s_lishi | 我喜欢中国历史 | wo xi-huan zhong-guo li-shi | 3 3 0 1 2 4 3 | 2 3 0 1 2 4 3 | J’aime l’histoire de la Chine
h312_s_tiyuke | 体育课 | ti-yu ke | 3 4 4 | | Cours de sport
'''),
 pairs=[pair(('史', 'shi', 3, 'histoire'), ('是', 'shi', 4, 'être')), pair(('习', 'xi', 2, 'étudier (学习)'), ('洗', 'xi', 3, 'laver'))],
 chars=chars('''
级 | jí | niveau, classe | 纟 | soie
板 | bǎn | planche | 木 | bois
复 | fù | répéter | 夂 | pas lent
练 | liàn | s’exercer | 纟 | soie
绩 | jì | résultat | 纟 | soie
数 | shù | nombre ; shǔ : compter | 攵 | action
句 | jù | phrase | 口 | bouche
词 | cí | mot | 讠 | parole
'''),
 convs=[conv('hsk3-cours-du-soir', 'Le cours du soir', '刘老师', 'Professeure', 'Tu suis un cours de chinois le soir, près de l’usine. La professeure pose une question.', {
  'a': node('大家看黑板。这个句子，你们听懂了吗？', 'Dàjiā kàn hēibǎn. Zhège jùzi, nǐmen tīng dǒng le ma?', 'Regardez le tableau. Cette phrase, vous l’avez comprise ?', [
     o('老师，我没听懂，您能再说一遍吗？', 'Lǎoshī, wǒ méi tīng dǒng, nín néng zài shuō yí biàn ma?', 'Madame, je n’ai pas compris, vous pouvez répéter ?', True, 'b'),
     o('老师，我不听懂。', 'Lǎoshī, wǒ bù tīng dǒng.', '(mauvaise négation)', fix='Pour « je n’ai pas compris », on dit 没 : « 我没听懂 ».')]),
  'b': node('好，我们再练习一下。作业做完了吗？', 'Hǎo, wǒmen zài liànxí yíxià. Zuòyè zuò wán le ma?', 'Bien, on s’exerce encore un peu. Les devoirs, c’est fini ?', [
     o('做完了，但是有一个字我写错了。', 'Zuò wán le, dànshì yǒu yí ge zì wǒ xiě cuò le.', 'Oui, mais j’ai mal écrit un caractère.', True, 'c'),
     o('我做作业完了。', 'Wǒ zuò zuòyè wán le.', '(mauvais ordre)', fix='完 se colle au verbe : « 我做完作业了 ».')]),
  'c': node('没关系，回家以后好好复习。', 'Méi guānxi, huí jiā yǐhòu hǎohǎo fùxí.', 'Ce n’est pas grave, révise bien en rentrant.', [
     o('好的，我每天晚上复习。', 'Hǎo de, wǒ měitiān wǎnshang fùxí.', 'D’accord, je révise tous les soirs.', True, 'end'),
     o('好的，我复习每天晚上。', 'Hǎo de, wǒ fùxí měitiān wǎnshang.', '(mauvais ordre)', fix='Le moment se met avant le verbe : « 我每天晚上复习 ».')]),
  'end': node('很好！你的成绩会越来越好。', 'Hěn hǎo! Nǐ de chéngjì huì yuè lái yuè hǎo.', 'Très bien ! Tes notes vont s’améliorer de plus en plus.', end=True)})]))

# ---------------- HSK 3 · 13 ----------------
PACKS.append(dict(id='hsk3-13', file='hsk3-13-comprendre.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 13 — Comprendre et se faire comprendre',
 desc='Dire que tu n’entends pas bien, demander de réexpliquer, donner ton avis, parler de la culture chinoise. 14 mots HSK 3 et 15 phrases.',
 grammar={'title': '听得懂 / 听不懂 : « arriver à… / ne pas arriver à… »',
  'explain': 'Entre le verbe et son résultat, 得 veut dire « on y arrive » et 不 « on n’y arrive pas » : 听得懂 = arriver à comprendre, 听不懂 = ne pas arriver à comprendre, 看不清楚 = ne pas voir clairement. Très utile pour dire ce qui bloque sans vexer personne.',
  'examples': [ex('你听得懂吗？', 'Nǐ tīng de dǒng ma?', 'Tu arrives à comprendre ?'), ex('我听不清楚，声音大一点儿。', 'Wǒ tīng bu qīngchu, shēngyīn dà yìdiǎnr.', 'Je n’entends pas bien, plus fort s’il te plaît.'), ex('太远了，我看不清楚。', 'Tài yuǎn le, wǒ kàn bu qīngchu.', 'C’est trop loin, je ne vois pas bien.'), ex('这么多，今天做不完。', 'Zhème duō, jīntiān zuò bu wán.', 'Autant ! On n’arrivera pas à finir aujourd’hui.')],
  'tip': '以为 = croire à tort (on découvre qu’on s’est trompé) : 我以为你是中国人 = je croyais que tu étais chinois (mais non). 认为 = penser, donner son avis.'},
 items=items('''
h313_jiang | 讲 | jiang | 3 | | Expliquer, raconter
h313_jiaoshu | 教书 | jiao-shu | 1 1 | | Enseigner, faire la classe (教 = enseigner)
h313_mingbai | 明白 | ming-bai | 2 0 | | Comprendre ; clair
h313_liaojie | 了解 | liao-jie | 3 3 | 2 3 | Bien connaître, se renseigner
h313_qingchu | 清楚 | qing-chu | 1 0 | | Clair, nettement
h313_liuxue | 留学 | liu-xue | 2 2 | | Étudier à l’étranger
h313_wenhua | 文化 | wen-hua | 2 4 | | Culture
h313_xingqu | 兴趣 | xing-qu | 4 4 | | Intérêt (s’intéresser à)
h313_shengyin | 声音 | sheng-yin | 1 1 | | Son, voix
h313_jide | 记得 | ji-de | 4 0 | | Se souvenir
h313_xiangxin | 相信 | xiang-xin | 1 4 | | Croire, avoir confiance
h313_renwei | 认为 | ren-wei | 4 2 | | Penser, estimer
h313_yiwei | 以为 | yi-wei | 3 2 | | Croire (à tort)
h313_zidian | 字典 | zi-dian | 4 3 | | Dictionnaire
h313_s_tingdedong | 你听得懂吗 | ni ting-de-dong ma | 3 1 0 3 0 | | Tu arrives à comprendre ?
h313_s_tingbuqingchu | 我听不清楚 | wo ting-bu-qing-chu | 3 1 0 1 0 | | Je n’entends pas bien
h313_s_kanbuqingchu | 太远了，我看不清楚 | tai yuan le wo kan-bu-qing-chu | 4 3 0 3 4 0 1 0 | | C’est trop loin, je ne vois pas bien
h313_s_shengyin | 声音大一点儿 | sheng-yin da yi-dian-r | 1 1 4 4 3 0 | | Plus fort, s’il te plaît (la voix)
h313_s_jiangyixia | 你能再讲一下吗 | ni neng zai jiang yi-xia ma | 3 2 4 3 2 4 0 | | Tu peux réexpliquer ? | Quand ton chef explique trop vite, demande-lui : 你能再讲一下吗？
h313_s_jiaozhongwen | 她教中文 | ta jiao-zhong-wen | 1 1 1 2 | | Elle enseigne le chinois
h313_s_mingbai | 我明白你的意思 | wo ming-bai ni de yi-si | 3 2 0 3 0 4 0 | | Je comprends ce que tu veux dire
h313_s_jide | 你还记得我吗 | ni hai ji-de wo ma | 3 2 4 0 3 0 | | Tu te souviens de moi ?
h313_s_xiangxin | 我相信你 | wo xiang-xin ni | 3 1 4 3 | | J’ai confiance en toi
h313_s_renwei | 我认为这样不对 | wo ren-wei zhe-yang bu dui | 3 4 2 4 4 2 4 | | Je pense que ce n’est pas correct
h313_s_yiwei | 我以为你是中国人 | wo yi-wei ni shi zhong-guo-ren | 3 3 2 3 4 1 2 2 | 2 3 2 3 4 1 2 2 | Je croyais que tu étais chinois
h313_s_wenhua | 我对中国文化很有兴趣 | wo dui zhong-guo wen-hua hen you xing-qu | 3 4 1 2 2 4 3 3 4 4 | 3 4 1 2 2 4 2 3 4 4 | La culture chinoise m’intéresse beaucoup
h313_s_liuxue | 我想去中国留学 | wo xiang qu zhong-guo liu-xue | 3 3 4 1 2 2 2 | 2 3 4 1 2 2 2 | J’aimerais aller étudier en Chine
h313_s_zidian | 我查一下字典 | wo cha yi-xia zi-dian | 3 2 2 4 4 3 | | Je regarde dans le dictionnaire
h313_s_liaojie | 我想了解一下 | wo xiang liao-jie yi-xia | 3 3 3 3 2 4 | 2 2 2 3 2 4 | Je voudrais me renseigner
'''),
 pairs=[pair(('讲', 'jiang', 3, 'expliquer'), ('江', 'jiang', 1, 'fleuve')), pair(('记', 'ji', 4, 'se souvenir'), ('几', 'ji', 3, 'combien'))],
 chars=chars('''
讲 | jiǎng | expliquer | 讠 | parole
教 | jiāo | enseigner | 攵 | action
解 | jiě | défaire, comprendre | 角 | corne
清 | qīng | clair | 氵 | eau
声 | shēng | son, voix | 士 | lettré
趣 | qù | intérêt | 走 | marcher
信 | xìn | croire ; lettre | 亻 | personne
记 | jì | se souvenir, noter | 讠 | parole
'''),
 convs=[conv('hsk3-nouvelle-machine', 'La nouvelle machine', '技术员', 'Technicien', 'Un technicien chinois explique une nouvelle machine à coudre. Il y a beaucoup de bruit dans l’atelier.', {
  'a': node('先按这里，然后……', 'Xiān àn zhèlǐ, ránhòu…', 'D’abord tu appuies ici, ensuite…', [
     o('对不起，我听不清楚，声音大一点儿。', 'Duìbuqǐ, wǒ tīng bu qīngchu, shēngyīn dà yìdiǎnr.', 'Pardon, je n’entends pas bien, plus fort s’il te plaît.', True, 'b'),
     o('对不起，我不听清楚。', 'Duìbuqǐ, wǒ bù tīng qīngchu.', '(不 mal placé)', fix='Le 不 se met au milieu : « 我听不清楚 » (je n’entends pas bien).')]),
  'b': node('先按这里，然后放鞋面。你听得懂吗？', 'Xiān àn zhèlǐ, ránhòu fàng xiémiàn. Nǐ tīng de dǒng ma?', 'D’abord tu appuies ici, ensuite tu poses la tige. Tu comprends ?', [
     o('听得懂。你能再讲一下最后一步吗？', 'Tīng de dǒng. Nǐ néng zài jiǎng yíxià zuìhòu yí bù ma?', 'Je comprends. Tu peux réexpliquer la dernière étape ?', True, 'c'),
     o('听懂得。', 'Tīng dǒng de.', '(mauvais ordre)', fix='得 se met au milieu : « 听得懂 ».')]),
  'c': node('没问题。我以为你用过这种机器。', 'Méi wèntí. Wǒ yǐwéi nǐ yòng guo zhè zhǒng jīqì.', 'Pas de problème. Je croyais que tu avais déjà utilisé ce genre de machine.', [
     o('没有，这是第一次。我想学一下。', 'Méiyǒu, zhè shì dì yī cì. Wǒ xiǎng xué yíxià.', 'Non, c’est la première fois. Je veux bien apprendre.', True, 'end'),
     o('没有，这是第一次。我想学一下吗。', 'Méiyǒu, zhè shì dì yī cì. Wǒ xiǎng xué yíxià ma.', '(un mot en trop)', fix='Ce n’est pas une question, pas de 吗 : « 我想学一下 ».')]),
  'end': node('好，我相信你很快就会了。', 'Hǎo, wǒ xiāngxìn nǐ hěn kuài jiù huì le.', 'D’accord, je suis sûr que tu sauras vite.', end=True)})]))

# ---------------- HSK 3 · 14 ----------------
PACKS.append(dict(id='hsk3-14', file='hsk3-14-loisirs.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 14 — Loisirs, jeux et écrans',
 desc='Musique, jeux, Internet, émissions, matchs, et faire deux choses en même temps. 14 mots HSK 3 et 14 phrases.',
 grammar={'title': '一边… 一边… : « en même temps »',
  'explain': 'Pour deux actions faites en même temps, mets 一边 devant chacune : 一边做饭一边听音乐 = faire à manger en écoutant de la musique. Le sujet se met au début.',
  'examples': [ex('我一边做饭一边听音乐。', 'Wǒ yìbiān zuò fàn yìbiān tīng yīnyuè.', 'Je fais à manger en écoutant de la musique.'), ex('别一边吃饭一边看手机。', 'Bié yìbiān chī fàn yìbiān kàn shǒujī.', 'Ne regarde pas ton téléphone en mangeant.'), ex('她一边工作一边唱歌。', 'Tā yìbiān gōngzuò yìbiān chàng gē.', 'Elle chante en travaillant.'), ex('我们一边走一边说吧。', 'Wǒmen yìbiān zǒu yìbiān shuō ba.', 'Parlons en marchant.')],
  'tip': '容易 = facile, 难 = difficile, 简单 = simple. Un proverbe : 说起来容易，做起来难 = facile à dire, difficile à faire !'},
 items=items('''
h314_aihao | 爱好 | ai-hao | 4 4 | | Passe-temps, loisir
h314_yinyue | 音乐 | yin-yue | 1 4 | | Musique
h314_youxi | 游戏 | you-xi | 2 4 | | Jeu
h314_shangwang | 上网 | shang wang | 4 3 | | Aller sur Internet
h314_jiemu | 节目 | jie-mu | 2 4 | | Émission, programme
h314_xinwen | 新闻 | xin-wen | 1 2 | | Les informations (les infos)
h314_bisai | 比赛 | bi-sai | 3 4 | | Match, compétition
h314_youming | 有名 | you-ming | 3 2 | | Célèbre
h314_gushi | 故事 | gu-shi | 4 0 | | Histoire (un récit)
h314_hua | 画 | hua | 4 | | Dessiner ; dessin, tableau
h314_yibian | 一边 | yi-bian | 4 1 | | En même temps (一边…一边…)
h314_jiandan | 简单 | jian-dan | 3 1 | | Simple
h314_rongyi | 容易 | rong-yi | 2 4 | | Facile
h314_nan | 难 | nan | 2 | | Difficile
h314_s_yibian | 我一边做饭一边听音乐 | wo yi-bian zuo fan yi-bian ting yin-yue | 3 4 1 4 4 4 1 1 1 4 | | Je fais à manger en écoutant de la musique
h314_s_shouji | 别一边吃饭一边看手机 | bie yi-bian chi fan yi-bian kan shou-ji | 2 4 1 1 4 4 1 4 3 1 | | Ne regarde pas ton téléphone en mangeant
h314_s_aihao | 你的爱好是什么 | ni de ai-hao shi shen-me | 3 0 4 4 4 2 0 | | Quel est ton passe-temps ?
h314_s_shangwang | 我晚上上网 | wo wan-shang shang wang | 3 3 0 4 3 | 2 3 0 4 3 | Le soir, je vais sur Internet
h314_s_youxi | 我们玩游戏吧 | wo-men wan you-xi ba | 3 0 2 2 4 0 | | Jouons à un jeu !
h314_s_jiemu | 这个节目很有意思 | zhe-ge jie-mu hen you yi-si | 4 0 2 4 3 3 4 0 | 4 0 2 4 2 3 4 0 | Cette émission est très intéressante
h314_s_xinwen | 你看新闻了吗 | ni kan xin-wen le ma | 3 4 1 2 0 0 | | Tu as vu les infos ?
h314_s_bisai | 今天晚上有足球比赛 | jin-tian wan-shang you zu-qiu bi-sai | 1 1 3 0 3 2 2 3 4 | | Ce soir, il y a un match de foot | Le lundi, demande à un collègue chinois : 你看足球比赛了吗？
h314_s_youming | 他是很有名的歌手 | ta shi hen you-ming de ge-shou | 1 4 3 3 2 0 1 3 | 1 4 2 3 2 0 1 3 | C’est un chanteur très célèbre
h314_s_gushi | 给我讲个故事 | gei wo jiang ge gu-shi | 3 3 3 0 4 0 | 2 2 3 0 4 0 | Raconte-moi une histoire
h314_s_hua | 我女儿很会画画儿 | wo nv-er hen hui hua hua-r | 3 3 2 3 4 4 4 0 | 2 3 2 3 4 4 4 0 | Ma fille dessine très bien
h314_s_jiandan | 很简单 | hen jian-dan | 3 3 1 | 2 3 1 | C’est très simple
h314_s_butainan | 汉语不太难 | Han-yu bu tai nan | 4 3 2 4 2 | | Le chinois, ce n’est pas si difficile
h314_s_rongyi | 这个游戏很容易 | zhe-ge you-xi hen rong-yi | 4 0 2 4 3 2 4 | | Ce jeu est très facile
'''),
 pairs=[pair(('网', 'wang', 3, 'filet, Internet'), ('忘', 'wang', 4, 'oublier')), pair(('音', 'yin', 1, 'son'), ('银', 'yin', 2, 'argent (métal)'))],
 chars=chars('''
爱 | ài | aimer | 爫 | griffe
乐 | yuè | musique ; lè : joyeux | 丿 | trait oblique
戏 | xì | jeu, théâtre | 戈 | hallebarde
闻 | wén | entendre, sentir | 门 | porte
赛 | sài | compétition | 贝 | coquillage
故 | gù | ancien ; histoire | 攵 | action
简 | jiǎn | simple | ⺮ | bambou
易 | yì | facile | 日 | soleil
'''),
 convs=[conv('hsk3-pause', 'Pendant la pause', '小刘', 'Collègue', 'Pause de midi. Ton collègue chinois regarde son téléphone en mangeant.', {
  'a': node('你看，这个节目很有意思！', 'Nǐ kàn, zhège jiémù hěn yǒu yìsi!', 'Regarde, cette émission est super intéressante !', [
     o('别一边吃饭一边看手机！', 'Bié yìbiān chī fàn yìbiān kàn shǒujī!', 'Ne regarde pas ton téléphone en mangeant !', True, 'b'),
     o('别吃饭一边看手机。', 'Bié chī fàn yìbiān kàn shǒujī.', '(il manque un mot)', fix='一边 va par deux : « 别一边吃饭一边看手机 ».')]),
  'b': node('哈哈，好。你有什么爱好？', 'Hāhā, hǎo. Nǐ yǒu shénme àihào?', 'Haha, d’accord. Tu as quoi comme passe-temps ?', [
     o('我喜欢音乐，我经常一边工作一边唱歌。', 'Wǒ xǐhuan yīnyuè, wǒ jīngcháng yìbiān gōngzuò yìbiān chàng gē.', 'J’aime la musique, je chante souvent en travaillant.', True, 'c'),
     o('我爱好音乐很。', 'Wǒ àihào yīnyuè hěn.', '(phrase mal construite)', fix='Dis : « 我喜欢音乐 » ou « 我的爱好是音乐 ».')]),
  'c': node('今天晚上有足球比赛，一起看吧？', 'Jīntiān wǎnshang yǒu zúqiú bǐsài, yìqǐ kàn ba?', 'Ce soir il y a un match de foot, on le regarde ensemble ?', [
     o('好啊，在哪儿看？', 'Hǎo a, zài nǎr kàn?', 'Avec plaisir, on regarde où ?', True, 'end'),
     o('好啊，在哪儿比赛看？', 'Hǎo a, zài nǎr bǐsài kàn?', '(un mot en trop)', fix='Dis simplement : « 在哪儿看？ » (on regarde où ?).')]),
  'end': node('在食堂，我们一边吃一边看！', 'Zài shítáng, wǒmen yìbiān chī yìbiān kàn!', 'À la cantine : on mangera en regardant !', end=True)})]))

# ---------------- HSK 3 · 15 ----------------
PACKS.append(dict(id='hsk3-15', file='hsk3-15-voyage.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 15 — En voyage',
 desc='Valise, avion qui décolle, pays du monde, endroits, et dire que quelque chose va bientôt arriver. 12 mots HSK 3 et 15 phrases.',
 grammar={'title': '快要… 了 : « bientôt »',
  'explain': 'Pour dire que quelque chose va arriver très bientôt : 快要 + verbe + 了, ou simplement 要 + verbe + 了 : 飞机快要起飞了 = l’avion va bientôt décoller. N’oublie pas le 了 à la fin.',
  'examples': [ex('飞机快要起飞了。', 'Fēijī kuàiyào qǐfēi le.', 'L’avion va bientôt décoller.'), ex('车要开了，快上车！', 'Chē yào kāi le, kuài shàng chē!', 'Le car va partir, monte vite !'), ex('快要下班了。', 'Kuàiyào xià bān le.', 'C’est bientôt la fin du travail.'), ex('我快要结婚了。', 'Wǒ kuàiyào jiéhūn le.', 'Je vais bientôt me marier.')],
  'tip': '辆 sert à compter les véhicules : 一辆车, 两辆摩托车. Et 带 = emporter une chose ou emmener quelqu’un : 带伞, 带我去.'},
 items=items('''
h315_xinglixiang | 行李箱 | xing-li-xiang | 2 0 1 | | Valise
h315_qifei | 起飞 | qi-fei | 3 1 | | Décoller
h315_guojia | 国家 | guo-jia | 2 1 | | Pays
h315_shijie | 世界 | shi-jie | 4 4 | | Monde
h315_huanghe | 黄河 | Huang-he | 2 2 | | Le fleuve Jaune
h315_difang | 地方 | di-fang | 4 0 | | Endroit
h315_dai | 带 | dai | 4 | | Emporter, emmener
h315_yudao | 遇到 | yu-dao | 4 4 | | Rencontrer par hasard, tomber sur
h315_fangbian | 方便 | fang-bian | 1 4 | | Pratique, commode
h315_likai | 离开 | li-kai | 2 1 | | Quitter, partir de
h315_liang | 辆 | liang | 4 | | (pour compter les véhicules)
h315_jingguo | 经过 | jing-guo | 1 4 | | Passer par
h315_s_qifei | 飞机快要起飞了 | fei-ji kuai-yao qi-fei le | 1 1 4 4 3 1 0 | | L’avion va bientôt décoller
h315_s_yaokai | 车要开了 | che yao kai le | 1 4 1 0 | | Le car va partir
h315_s_xinglixiang | 我的行李箱呢 | wo de xing-li-xiang ne | 3 0 2 0 1 0 | | Où est ma valise ?
h315_s_huzhao | 别忘了带护照 | bie wang le dai hu-zhao | 2 4 0 4 4 4 | | N’oublie pas ton passeport
h315_s_guojia | 你去过几个国家 | ni qu guo ji ge guo-jia | 3 4 0 3 0 2 1 | | Tu es allé dans combien de pays ?
h315_s_shijie | 我想去看看世界 | wo xiang qu kan-kan shi-jie | 3 3 4 4 0 4 4 | 2 3 4 4 0 4 4 | J’aimerais aller voir le monde
h315_s_huanghe | 黄河在中国北方 | Huang-he zai Zhong-guo bei-fang | 2 2 4 1 2 3 1 | | Le fleuve Jaune est dans le nord de la Chine
h315_s_difang | 这个地方很漂亮 | zhe-ge di-fang hen piao-liang | 4 0 4 0 3 4 0 | | Cet endroit est très beau
h315_s_yudao | 我在机场遇到了老同学 | wo zai ji-chang yu-dao le lao tong-xue | 3 4 1 3 4 4 0 3 2 2 | | À l’aéroport, je suis tombée sur une ancienne camarade
h315_s_fangbian | 坐地铁很方便 | zuo di-tie hen fang-bian | 4 4 3 3 1 4 | 4 4 2 3 1 4 | Le métro, c’est très pratique
h315_s_likai | 我明天离开洛美 | wo ming-tian li-kai Luo-mei | 3 2 1 2 1 4 3 | | Je quitte Lomé demain
h315_s_liang | 门口有一辆车 | men-kou you yi liang che | 2 3 3 2 4 1 | 2 2 3 2 4 1 | Il y a une voiture devant la porte
h315_s_jingguo | 我们经过北京 | wo-men jing-guo Bei-jing | 3 0 1 4 3 1 | | Nous passons par Pékin
h315_s_daiwo | 你能带我去吗 | ni neng dai wo qu ma | 3 2 4 3 4 0 | | Tu peux m’y emmener ? | Quand un collègue va au marché en voiture, demande-lui : 你能带我去吗？
h315_s_yilu | 一路平安 | yi lu ping-an | 2 4 2 1 | | Bon voyage ! (fais bonne route)
'''),
 pairs=[pair(('辆', 'liang', 4, 'véhicule (compter)'), ('两', 'liang', 3, 'deux')), pair(('离', 'li', 2, 'quitter'), ('里', 'li', 3, 'dedans'))],
 chars=chars('''
李 | lǐ | prune ; bagages (行李) | 木 | bois
世 | shì | génération, monde | 一 | un
界 | jiè | limite, monde | 田 | champ
带 | dài | emporter | 巾 | tissu
遇 | yù | rencontrer | 辶 | marche
便 | biàn | pratique | 亻 | personne
离 | lí | quitter | 亠 | couvercle
辆 | liàng | véhicule (compter) | 车 | véhicule
'''),
 convs=[conv('hsk3-aeroport', 'À l’aéroport', '工作人员', 'Employée de l’aéroport', 'L’usine t’envoie en formation en Chine ! Tu arrives au comptoir de l’aéroport de Lomé.', {
  'a': node('你好，请给我你的护照。', 'Nǐ hǎo, qǐng gěi wǒ nǐ de hùzhào.', 'Bonjour, ton passeport s’il te plaît.', [
     o('好的，这是我的护照。', 'Hǎo de, zhè shì wǒ de hùzhào.', 'Voilà mon passeport.', True, 'b'),
     o('好的，这是我的行李箱。', 'Hǎo de, zhè shì wǒ de xínglixiāng.', 'Voilà ma valise.', fix='On te demande le passeport (护照), pas la valise : « 这是我的护照 ».')]),
  'b': node('你带了几个行李箱？', 'Nǐ dài le jǐ ge xínglixiāng?', 'Tu as combien de valises ?', [
     o('我只带了一个。', 'Wǒ zhǐ dài le yí ge.', 'Une seule.', True, 'c'),
     o('我带了一辆。', 'Wǒ dài le yí liàng.', '(mauvais mot pour compter)', fix='辆, c’est pour les véhicules ! Pour une valise : « 我只带了一个 ».')]),
  'c': node('好。快点儿，飞机快要起飞了！', 'Hǎo. Kuài diǎnr, fēijī kuàiyào qǐfēi le!', 'Bien. Dépêche-toi, l’avion va bientôt décoller !', [
     o('谢谢！我马上去。', 'Xièxie! Wǒ mǎshàng qù.', 'Merci ! J’y vais tout de suite.', True, 'end'),
     o('谢谢！飞机快要起飞。', 'Xièxie! Fēijī kuàiyào qǐfēi.', '(tu répètes, sans 了)', fix='Réponds plutôt « 谢谢！我马上去 ». Et avec 快要, il faut 了 à la fin.')]),
  'end': node('一路平安！', 'Yí lù píng’ān!', 'Bon voyage !', end=True)})]))

# ---------------- HSK 3 · 16 ----------------
PACKS.append(dict(id='hsk3-16', file='hsk3-16-exigences.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 16 — Exigences et solutions',
 desc='Les exigences du chef, les besoins, résoudre un problème, être d’accord ou pas, et dire « si… alors… ». 13 mots HSK 3 et 14 phrases.',
 grammar={'title': '如果… 就… : « si… alors… »',
  'explain': '如果 = si. On met 如果 au début de la condition, et souvent 就 dans la suite : 如果有问题，就告诉我 = s’il y a un problème, dis-le-moi. 就 se met après le sujet de la deuxième partie.',
  'examples': [ex('如果有问题，就告诉我。', 'Rúguǒ yǒu wèntí, jiù gàosu wǒ.', 'S’il y a un problème, dis-le-moi.'), ex('如果你忙，我来做。', 'Rúguǒ nǐ máng, wǒ lái zuò.', 'Si tu es occupée, je m’en occupe.'), ex('如果下雨，我们就不去了。', 'Rúguǒ xià yǔ, wǒmen jiù bú qù le.', 'S’il pleut, on n’y va pas.'), ex('如果机器坏了，你就叫我。', 'Rúguǒ jīqì huài le, nǐ jiù jiào wǒ.', 'Si la machine tombe en panne, appelle-moi.')],
  'tip': '一定 = « c’est sûr, absolument » : 我一定来 = je viendrai sans faute. 一定要 = il faut absolument : 一定要注意安全.'},
 items=items('''
h316_yaoqiu | 要求 | yao-qiu | 1 2 | | Exiger ; exigence
h316_xuyao | 需要 | xu-yao | 1 4 | | Avoir besoin de
h316_jiejue | 解决 | jie-jue | 3 2 | | Résoudre
h316_zhongyao | 重要 | zhong-yao | 4 4 | | Important
h316_zhuyao | 主要 | zhu-yao | 3 4 | | Principal ; surtout
h316_yiding | 一定 | yi-ding | 2 4 | | Sûrement, absolument
h316_zhuyi | 注意 | zhu-yi | 4 4 | | Faire attention
h316_tongyi | 同意 | tong-yi | 2 4 | | Être d’accord
h316_yingxiang | 影响 | ying-xiang | 3 3 | 2 3 | Influencer, gêner ; influence
h316_zuoyong | 作用 | zuo-yong | 4 4 | | Effet, rôle, utilité
h316_huanjing | 环境 | huan-jing | 2 4 | | Environnement, cadre
h316_ruguo | 如果 | ru-guo | 2 3 | | Si
h316_genju | 根据 | gen-ju | 1 4 | | D’après, selon
h316_s_ruguo | 如果有问题，就告诉我 | ru-guo you wen-ti jiu gao-su wo | 2 3 3 4 2 4 4 0 3 | 2 2 3 4 2 4 4 0 3 | S’il y a un problème, dis-le-moi | Quand tu montres le travail à une nouvelle collègue, termine par : 如果有问题，就告诉我。
h316_s_ruguomang | 如果你忙，我来做 | ru-guo ni mang wo lai zuo | 2 3 3 2 3 2 4 | 2 2 3 2 3 2 4 | Si tu es occupée, je m’en occupe
h316_s_yaoqiu | 经理的要求很高 | jing-li de yao-qiu hen gao | 1 3 0 1 2 3 1 | | Le directeur est très exigeant
h316_s_xuyao | 你需要帮忙吗 | ni xu-yao bang-mang ma | 3 1 4 1 2 0 | | Tu as besoin d’aide ?
h316_s_jiejue | 问题解决了 | wen-ti jie-jue le | 4 2 3 2 0 | | Le problème est réglé
h316_s_zhongyao | 安全最重要 | an-quan zui zhong-yao | 1 2 4 4 4 | | La sécurité avant tout
h316_s_yiding | 我一定准时到 | wo yi-ding zhun-shi dao | 3 2 4 3 2 4 | | Je serai à l’heure, c’est sûr
h316_s_tongyi | 我同意 | wo tong-yi | 3 2 4 | | Je suis d’accord
h316_s_butongyi | 我不同意 | wo bu tong-yi | 3 4 2 4 | | Je ne suis pas d’accord
h316_s_yingxiang | 天气热会影响工作 | tian-qi re hui ying-xiang gong-zuo | 1 4 4 4 3 3 1 4 | 1 4 4 4 2 3 1 4 | La chaleur gêne le travail
h316_s_huanjing | 这里的工作环境很好 | zhe-li de gong-zuo huan-jing hen hao | 4 3 0 1 4 2 4 3 3 | 4 3 0 1 4 2 4 2 3 | Ici, les conditions de travail sont bonnes
h316_s_genju | 根据要求做 | gen-ju yao-qiu zuo | 1 4 1 2 4 | | Fais selon les consignes
h316_s_zhuyao | 我主要做检查 | wo zhu-yao zuo jian-cha | 3 3 4 4 3 2 | 2 3 4 4 3 2 | Je fais surtout du contrôle
h316_s_zuoyong | 这个机器有什么作用 | zhe-ge ji-qi you shen-me zuo-yong | 4 0 1 4 3 2 0 4 4 | | À quoi sert cette machine ?
'''),
 pairs=[pair(('注', 'zhu', 4, 'faire attention'), ('猪', 'zhu', 1, 'cochon')), pair(('境', 'jing', 4, 'environnement'), ('京', 'jing', 1, 'capitale (北京)'))],
 chars=chars('''
需 | xū | avoir besoin | 雨 | pluie
决 | jué | décider | 冫 | glace
注 | zhù | faire attention | 氵 | eau
意 | yì | idée, sens | 心 | cœur
影 | yǐng | ombre, image | 彡 | traits
响 | xiǎng | bruit, résonner | 口 | bouche
环 | huán | anneau, autour | 王 | jade
境 | jìng | frontière, milieu | 土 | terre
'''),
 convs=[conv('hsk3-commande-urgente', 'Une commande urgente', '陈经理', 'Directeur', 'Un gros client veut 2 000 paires pour vendredi. Le directeur réunit les chefs d’équipe.', {
  'a': node('客人要求星期五以前做完两千双。', 'Kèrén yāoqiú xīngqīwǔ yǐqián zuò wán liǎng qiān shuāng.', 'Le client exige 2 000 paires finies avant vendredi.', [
     o('我们需要加班吗？', 'Wǒmen xūyào jiā bān ma?', 'On a besoin de faire des heures sup ?', True, 'b'),
     o('我们要求加班吗？', 'Wǒmen yāoqiú jiā bān ma?', '(mauvais mot)', fix='要求 = exiger ; ici c’est 需要 (avoir besoin) : « 我们需要加班吗？ »')]),
  'b': node('对，如果来不及，就要加班。你同意吗？', 'Duì, rúguǒ láibují, jiù yào jiā bān. Nǐ tóngyì ma?', 'Oui, si on n’a pas le temps, il faudra des heures sup. Tu es d’accord ?', [
     o('我同意。但是一定要注意安全。', 'Wǒ tóngyì. Dànshì yídìng yào zhùyì ānquán.', 'D’accord. Mais il faut absolument faire attention à la sécurité.', True, 'c'),
     o('我同意。但是一定注意要安全。', 'Wǒ tóngyì. Dànshì yídìng zhùyì yào ānquán.', '(mauvais ordre)', fix='要 se met devant 注意 : « 一定要注意安全 ».')]),
  'c': node('很好。这个问题主要是机器不够。', 'Hěn hǎo. Zhège wèntí zhǔyào shì jīqì bú gòu.', 'Très bien. Le problème principal, c’est qu’il n’y a pas assez de machines.', [
     o('我来想办法解决。', 'Wǒ lái xiǎng bànfǎ jiějué.', 'Je vais chercher une solution.', True, 'end'),
     o('我来解决办法。', 'Wǒ lái jiějué bànfǎ.', '(mauvaise association)', fix='On dit 想办法 (chercher un moyen) et 解决问题 (résoudre un problème) : « 我来想办法解决 ».')]),
  'end': node('太好了，谢谢你！这个客人很重要。', 'Tài hǎo le, xièxie nǐ! Zhège kèrén hěn zhòngyào.', 'Super, merci ! Ce client est très important.', end=True)})]))

# ---------------- HSK 3 · 17 ----------------
PACKS.append(dict(id='hsk3-17', file='hsk3-17-relations.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 17 — Mariage, cadeaux et vœux',
 desc='Se marier, se retrouver, offrir un cadeau, faire des vœux, rendre service, et préciser quand, où, comment avec 是…的. 13 mots HSK 3 et 16 phrases.',
 grammar={'title': '是… 的 : préciser quand, où, comment',
  'explain': 'Pour parler d’une chose déjà faite et préciser quand, où ou comment, on met 是 devant la précision et 的 à la fin : 我们是去年结婚的 = c’est l’an dernier que nous nous sommes mariés. 你是怎么来的？= Tu es venue comment ?',
  'examples': [ex('我们是去年结婚的。', 'Wǒmen shì qùnián jiéhūn de.', 'Nous nous sommes mariés l’an dernier.'), ex('你是怎么来的？', 'Nǐ shì zěnme lái de?', 'Tu es venue comment ?'), ex('我是骑摩托车来的。', 'Wǒ shì qí mótuōchē lái de.', 'Je suis venue à moto.'), ex('我是在洛美长大的。', 'Wǒ shì zài Luòměi zhǎngdà de.', 'J’ai grandi à Lomé.')],
  'tip': '长 a deux lectures : cháng = long (长头发), zhǎng = grandir (长大). Et 位 sert à compter les personnes poliment : 这位, 三位客人.'},
 items=items('''
h317_jiehun | 结婚 | jie-hun | 2 1 | | Se marier
h317_jianmian | 见面 | jian-mian | 4 4 | | Se voir, se retrouver
h317_liwu | 礼物 | li-wu | 3 4 | | Cadeau
h317_zhaogu | 照顾 | zhao-gu | 4 4 | | S’occuper de, prendre soin de
h317_zhu | 祝 | zhu | 4 | | Souhaiter
h317_yuanyi | 愿意 | yuan-yi | 4 4 | | Vouloir bien, accepter
h317_guanxi | 关系 | guan-xi | 1 4 | | Relation
h317_xin | 信 | xin | 4 | | Lettre
h317_liaotian | 聊天 | liao-tian | 2 1 | | Bavarder, discuter
h317_bangmang | 帮忙 | bang-mang | 1 2 | | Aider, rendre service
h317_zhangda | 长大 | zhang-da | 3 4 | | Grandir
h317_wei | 位 | wei | 4 | | (pour compter les personnes, poli)
h317_dangao | 蛋糕 | dan-gao | 4 1 | | Gâteau
h317_s_jiehun | 我们是去年结婚的 | wo-men shi qu-nian jie-hun de | 3 0 4 4 2 2 1 0 | | Nous nous sommes mariés l’an dernier
h317_s_zenmelai | 你是怎么来的 | ni shi zen-me lai de | 3 4 3 0 2 0 | | Tu es venue comment ?
h317_s_motuolai | 我是骑摩托车来的 | wo shi qi mo-tuo-che lai de | 3 4 2 2 1 1 2 0 | | Je suis venue à moto
h317_s_jianmian | 我们在哪儿见面 | wo-men zai na-r jian-mian | 3 0 4 3 0 4 4 | | On se retrouve où ?
h317_s_liwu | 这是给你的礼物 | zhe shi gei ni de li-wu | 4 4 3 3 0 3 4 | 4 4 2 3 0 3 4 | C’est un cadeau pour toi
h317_s_zhaogu | 我照顾我妈妈 | wo zhao-gu wo ma-ma | 3 4 4 3 1 0 | | Je m’occupe de ma mère
h317_s_shengri | 祝你生日快乐 | zhu ni sheng-ri kuai-le | 4 3 1 4 4 4 | | Joyeux anniversaire ! | Le jour de l’anniversaire d’une collègue chinoise, dis-lui : 祝你生日快乐！
h317_s_xingfu | 祝你们幸福 | zhu ni-men xing-fu | 4 3 0 4 2 | | Tous mes vœux de bonheur
h317_s_yuanyi | 你愿意帮我吗 | ni yuan-yi bang wo ma | 3 4 4 1 3 0 | | Tu veux bien m’aider ?
h317_s_bangmang | 谢谢你帮忙 | xie-xie ni bang-mang | 4 0 3 1 2 | | Merci de ton aide
h317_s_liaotian | 我们聊聊天吧 | wo-men liao-liao tian ba | 3 0 2 0 1 0 | | Discutons un peu
h317_s_guanxi | 我们关系很好 | wo-men guan-xi hen hao | 3 0 1 4 3 3 | 3 0 1 4 2 3 | On s’entend très bien
h317_s_zhangda | 我是在洛美长大的 | wo shi zai Luo-mei zhang-da de | 3 4 4 4 3 3 4 0 | 3 4 4 4 2 3 4 0 | J’ai grandi à Lomé
h317_s_zhewei | 这位是我丈夫 | zhe wei shi wo zhang-fu | 4 4 4 3 4 0 | | Je te présente mon mari
h317_s_dangao | 我们一起吃蛋糕吧 | wo-men yi-qi chi dan-gao ba | 3 0 4 3 1 4 1 0 | | Mangeons le gâteau ensemble
h317_s_xiexin | 我给妈妈写信 | wo gei ma-ma xie xin | 3 3 1 0 3 4 | 2 3 1 0 3 4 | J’écris une lettre à maman
'''),
 pairs=[pair(('信', 'xin', 4, 'lettre'), ('新', 'xin', 1, 'nouveau')), pair(('聊', 'liao', 2, 'bavarder'), ('了', 'liao', 3, 'comprendre (了解)'))],
 chars=chars('''
婚 | hūn | mariage | 女 | femme
礼 | lǐ | politesse, cadeau | 礻 | autel
祝 | zhù | souhaiter | 礻 | autel
愿 | yuàn | souhait, vouloir | 心 | cœur
聊 | liáo | bavarder | 耳 | oreille
帮 | bāng | aider | 巾 | tissu
糕 | gāo | gâteau | 米 | riz
顾 | gù | s’occuper de | 页 | page
'''),
 convs=[conv('hsk3-mariage', 'L’invitation au mariage', '小张', 'Collègue', 'Ton collègue chinois arrive tout souriant avec des bonbons.', {
  'a': node('{name}，我下个月结婚！', '{name}, wǒ xià ge yuè jiéhūn!', '{name}, je me marie le mois prochain !', [
     o('真的吗？祝你们幸福！', 'Zhēn de ma? Zhù nǐmen xìngfú!', 'C’est vrai ? Tous mes vœux de bonheur !', True, 'b'),
     o('真的吗？祝你生日快乐！', 'Zhēn de ma? Zhù nǐ shēngrì kuàilè!', 'C’est vrai ? Joyeux anniversaire !', fix='Ce n’est pas son anniversaire ! Pour un mariage : « 祝你们幸福！ »')]),
  'b': node('谢谢！我们是在洛美认识的。你愿意来参加我们的婚礼吗？', 'Xièxie! Wǒmen shì zài Luòměi rènshi de. Nǐ yuànyì lái cānjiā wǒmen de hūnlǐ ma?', 'Merci ! On s’est rencontrés à Lomé. Tu veux bien venir à notre mariage ?', [
     o('当然愿意！要带礼物吗？', 'Dāngrán yuànyì! Yào dài lǐwù ma?', 'Bien sûr ! Il faut apporter un cadeau ?', True, 'c'),
     o('当然愿意！我是来参加的。', 'Dāngrán yuànyì! Wǒ shì lái cānjiā de.', '(是…的 mal employé)', fix='是…的 parle de ce qui est déjà fait. Pour une fête à venir, dis simplement : « 当然愿意！ »')]),
  'c': node('不用带礼物，你来就好！', 'Búyòng dài lǐwù, nǐ lái jiù hǎo!', 'Pas besoin de cadeau, viens, c’est tout !', [
     o('好的，需要我帮忙吗？', 'Hǎo de, xūyào wǒ bāngmáng ma?', 'D’accord. Tu as besoin d’aide ?', True, 'end'),
     o('好的，需要我帮忙你吗？', 'Hǎo de, xūyào wǒ bāngmáng nǐ ma?', '(un mot en trop)', fix='帮忙 ne prend pas de complément. Dis « 需要我帮忙吗？ » ou « 我帮你 ».')]),
  'end': node('太好了，那天见！', 'Tài hǎo le, nà tiān jiàn!', 'Super, à ce jour-là !', end=True)})]))

# ---------------- HSK 3 · 18 ----------------
PACKS.append(dict(id='hsk3-18', file='hsk3-18-incidents.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 18 — Petits incidents',
 desc='Un téléphone disparu, une machine cassée, un oubli : raconter ce qui t’est arrivé avec 被. 11 mots HSK 3 et 15 phrases.',
 grammar={'title': '被 : ce qui t’est arrivé',
  'explain': 'Avec 被, la chose qui subit vient en premier, puis 被 + qui l’a fait (on peut l’omettre), puis l’action : 我的手机被偷了 = on m’a volé mon téléphone. 被 sert surtout pour les choses désagréables.',
  'examples': [ex('我的手机被偷了。', 'Wǒ de shǒujī bèi tōu le.', 'On m’a volé mon téléphone.'), ex('我的伞被人拿走了。', 'Wǒ de sǎn bèi rén ná zǒu le.', 'Quelqu’un a pris mon parapluie.'), ex('机器被他弄坏了。', 'Jīqì bèi tā nòng huài le.', 'Il a cassé la machine.'), ex('鞋被雨打湿了。', 'Xié bèi yǔ dǎ shī le.', 'Les chaussures ont été mouillées par la pluie.')],
  'tip': '起来 après un verbe : 站起来 = se lever ; 看起来 = avoir l’air : 你看起来很累 = tu as l’air fatiguée.'},
 items=items('''
h318_bei | 被 | bei | 4 | | (subir : 被 + qui l’a fait + action)
h318_huai | 坏 | huai | 4 | | Mauvais ; cassé, en panne
h318_turan | 突然 | tu-ran | 1 2 | | Soudain, tout à coup
h318_chuxian | 出现 | chu-xian | 1 4 | | Apparaître, se produire
h318_faxian | 发现 | fa-xian | 1 4 | | Découvrir, s’apercevoir
h318_qilai | 起来 | qi-lai | 3 2 | | Se lever ; (après un verbe : vers le haut, avoir l’air)
h318_gan | 敢 | gan | 3 | | Oser
h318_qishi | 其实 | qi-shi | 2 2 | | En fait
h318_dangran | 当然 | dang-ran | 1 2 | | Bien sûr
h318_jihu | 几乎 | ji-hu | 1 1 | | Presque
h318_wangji | 忘记 | wang-ji | 4 4 | | Oublier
h318_s_beitou | 我的手机被偷了 | wo de shou-ji bei tou le | 3 0 3 1 4 1 0 | | On m’a volé mon téléphone
h318_s_beinazou | 我的伞被人拿走了 | wo de san bei ren na-zou le | 3 0 3 4 2 2 3 0 | | Quelqu’un a pris mon parapluie
h318_s_nonghuai | 机器被他弄坏了 | ji-qi bei ta nong-huai le | 1 4 4 1 4 4 0 | | Il a cassé la machine
h318_s_turan | 突然停电了 | tu-ran ting dian le | 1 2 2 4 0 | | Tout à coup, le courant a été coupé
h318_s_chuxian | 出现了一个问题 | chu-xian le yi ge wen-ti | 1 4 0 2 0 4 2 | | Un problème est apparu
h318_s_faxian | 我发现少了一双 | wo fa-xian shao le yi shuang | 3 1 4 3 0 4 1 | | Je me suis aperçue qu’il manque une paire | Si tu vois qu’il manque une paire dans un carton, préviens ton chef : 我发现少了一双。
h318_s_zhanqilai | 大家站起来 | da-jia zhan qi-lai | 4 1 4 3 0 | | Levez-vous, tout le monde
h318_s_kanqilai | 你看起来很累 | ni kan-qi-lai hen lei | 3 4 3 0 3 4 | | Tu as l’air fatiguée
h318_s_bugan | 我不敢说 | wo bu gan shuo | 3 4 3 1 | | Je n’ose pas le dire
h318_s_qishi | 其实我不知道 | qi-shi wo bu zhi-dao | 2 2 3 4 1 4 | | En fait, je ne sais pas
h318_s_dangran | 当然可以 | dang-ran ke-yi | 1 2 3 3 | 1 2 2 3 | Bien sûr !
h318_s_jihu | 我几乎每天加班 | wo ji-hu mei-tian jia ban | 3 1 1 3 1 1 1 | | Je fais des heures sup presque tous les jours
h318_s_wangji | 我忘记带饭卡了 | wo wang-ji dai fan ka le | 3 4 4 4 4 3 0 | | J’ai oublié ma carte de cantine
h318_s_huaile | 手机坏了 | shou-ji huai le | 3 1 4 0 | | Mon téléphone est cassé
h318_s_zhaobudao | 我的钥匙不见了 | wo de yao-shi bu jian le | 3 0 4 0 2 4 0 | | Je ne trouve plus mes clés
'''),
 pairs=[pair(('被', 'bei', 4, 'subir (被)'), ('杯', 'bei', 1, 'verre, tasse')), pair(('敢', 'gan', 3, 'oser'), ('干', 'gan', 4, 'faire (干活)'))],
 chars=chars('''
被 | bèi | subir ; couverture | 衤 | vêtement
坏 | huài | mauvais, cassé | 土 | terre
突 | tū | soudain | 穴 | grotte
现 | xiàn | apparaître ; maintenant | 王 | jade
敢 | gǎn | oser | 攵 | action
其 | qí | son, ce | 八 | huit
忘 | wàng | oublier | 心 | cœur
'''),
 convs=[conv('hsk3-telephone', 'Le téléphone disparu', '保安', 'Gardien', 'Fin de journée. Tu ne trouves plus ton téléphone. Tu vas voir le gardien chinois.', {
  'a': node('怎么了？你看起来很急。', 'Zěnme le? Nǐ kàn qilai hěn jí.', 'Qu’est-ce qui se passe ? Tu as l’air très inquiète.', [
     o('我的手机不见了，可能被人拿走了。', 'Wǒ de shǒujī bú jiàn le, kěnéng bèi rén ná zǒu le.', 'Mon téléphone a disparu, quelqu’un l’a peut-être pris.', True, 'b'),
     o('我的手机被拿走人了。', 'Wǒ de shǒujī bèi ná zǒu rén le.', '(mauvais ordre)', fix='被 + qui + action : « 被人拿走了 ».')]),
  'b': node('你是什么时候发现的？', 'Nǐ shì shénme shíhou fāxiàn de?', 'Tu t’en es aperçue quand ?', [
     o('刚才，下班的时候突然发现的。', 'Gāngcái, xià bān de shíhou tūrán fāxiàn de.', 'Tout à l’heure, en sortant du travail.', True, 'c'),
     o('刚才。我发现了下班。', 'Gāngcái. Wǒ fāxiàn le xià bān.', '(phrase pas claire)', fix='Dis : « 下班的时候发现的 » (je m’en suis aperçue à la sortie).')]),
  'c': node('不要着急。你先给你的手机打个电话。', 'Bú yào zháojí. Nǐ xiān gěi nǐ de shǒujī dǎ ge diànhuà.', 'Ne t’inquiète pas. Appelle d’abord ton téléphone.', [
     o('好！你能借我你的手机吗？', 'Hǎo! Nǐ néng jiè wǒ nǐ de shǒujī ma?', 'D’accord ! Tu peux me prêter ton téléphone ?', True, 'end'),
     o('好！你能借你的手机我吗？', 'Hǎo! Nǐ néng jiè nǐ de shǒujī wǒ ma?', '(mauvais ordre)', fix='借 + moi + la chose : « 你能借我你的手机吗？ »')]),
  'end': node('当然可以。你听！其实没被偷，在桌子下面！', 'Dāngrán kěyǐ. Nǐ tīng! Qíshí méi bèi tōu, zài zhuōzi xiàmian!', 'Bien sûr. Écoute ! En fait, il n’a pas été volé : il est sous la table !', end=True)})]))

# ---------------- HSK 3 · 19 ----------------
PACKS.append(dict(id='hsk3-19', file='hsk3-19-choisir.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 19 — Choisir et comparer',
 desc='« Ou », « à part », « non seulement… mais aussi », « plutôt », « surtout » : choisir à la cantine et donner des détails. 10 mots HSK 3 et 17 phrases.',
 grammar={'title': '除了… 以外 : « à part… / en plus de… »',
  'explain': '除了… 以外 a deux sens. Avec 还 ou 也 : « en plus de » : 除了米饭以外，我还要一个汤. Avec 都 : « sauf » : 除了我，大家都去了 = tout le monde y est allé, sauf moi. 以外 peut s’omettre.',
  'examples': [ex('除了米饭以外，我还要一个汤。', 'Chúle mǐfàn yǐwài, wǒ hái yào yí ge tāng.', 'En plus du riz, je voudrais une soupe.'), ex('除了我，大家都去了。', 'Chúle wǒ, dàjiā dōu qù le.', 'Tout le monde y est allé, sauf moi.'), ex('她不但聪明，而且很努力。', 'Tā búdàn cōngmíng, érqiě hěn nǔlì.', 'Elle est non seulement intelligente, mais aussi travailleuse.'), ex('你喝茶还是咖啡？', 'Nǐ hē chá háishi kāfēi?', 'Tu bois du thé ou du café ?')],
  'tip': '« Ou » se dit 还是 dans une question (茶还是咖啡？) et 或者 dans une phrase normale (星期六或者星期天都可以).'},
 items=items('''
h319_chule | 除了 | chu-le | 2 0 | | À part, en plus de
h319_budan | 不但 | bu-dan | 2 4 | | Non seulement
h319_erqie | 而且 | er-qie | 2 3 | | Et en plus, de plus
h319_huozhe | 或者 | huo-zhe | 4 3 | | Ou (bien) (dans une phrase normale)
h319_haishi | 还是 | hai-shi | 2 0 | | Ou (dans une question) ; plutôt
h319_qita | 其他 | qi-ta | 2 1 | | Autre(s)
h319_bijiao | 比较 | bi-jiao | 3 4 | | Assez, plutôt ; comparer
h319_tebie | 特别 | te-bie | 4 2 | | Particulièrement ; spécial
h319_xuanze | 选择 | xuan-ze | 3 2 | | Choisir ; choix
h319_duome | 多么 | duo-me | 1 0 | | Comme… ! (exclamation)
h319_s_chule | 除了米饭以外，我还要一个汤 | chu-le mi-fan yi-wai wo hai yao yi ge tang | 2 0 3 4 3 4 3 2 4 2 0 1 | | En plus du riz, je voudrais une soupe
h319_s_chuledou | 除了我，大家都去了 | chu-le wo da-jia dou qu le | 2 0 3 4 1 1 4 0 | | Tout le monde y est allé, sauf moi
h319_s_chuleshangban | 除了上班以外，我还学汉语 | chu-le shang-ban yi-wai wo hai xue Han-yu | 2 0 4 1 3 4 3 2 2 4 3 | | En plus du travail, j’apprends le chinois | Quand on te demande ce que tu fais, dis : 除了上班以外，我还学汉语。
h319_s_budan | 她不但聪明，而且很努力 | ta bu-dan cong-ming er-qie hen nu-li | 1 2 4 1 2 2 3 3 3 4 | 1 2 4 1 2 2 2 2 3 4 | Elle est intelligente, et en plus travailleuse
h319_s_budanpianyi | 这双鞋不但便宜，而且好看 | zhe shuang xie bu-dan pian-yi er-qie hao-kan | 4 1 2 2 4 2 0 2 3 3 4 | 4 1 2 2 4 2 0 2 2 3 4 | Ces chaussures sont pas chères, et en plus jolies
h319_s_huozhe | 星期六或者星期天都可以 | xing-qi-liu huo-zhe xing-qi-tian dou ke-yi | 1 1 4 4 3 1 1 1 1 3 3 | 1 1 4 4 3 1 1 1 1 2 3 | Samedi ou dimanche, ça me va
h319_s_niwo | 你或者我都可以 | ni huo-zhe wo dou ke-yi | 3 4 3 3 1 3 3 | 3 4 2 3 1 2 3 | Toi ou moi, peu importe
h319_s_haishi | 你喝茶还是咖啡 | ni he cha hai-shi ka-fei | 3 1 2 2 0 1 1 | | Tu bois du thé ou du café ?
h319_s_haishixiuxi | 你还是休息吧 | ni hai-shi xiu-xi ba | 3 2 0 1 0 0 | | Tu ferais mieux de te reposer
h319_s_qitaren | 其他人呢 | qi-ta ren ne | 2 1 2 0 | | Et les autres ?
h319_s_qitayanse | 还有其他颜色吗 | hai you qi-ta yan-se ma | 2 3 2 1 2 4 0 | | Il y a d’autres couleurs ?
h319_s_bijiao | 今天比较忙 | jin-tian bi-jiao mang | 1 1 3 4 2 | | Aujourd’hui, c’est plutôt chargé
h319_s_bijiaoyixia | 我们比较一下 | wo-men bi-jiao yi-xia | 3 0 3 4 2 4 | | Comparons un peu
h319_s_tebie | 这个菜特别好吃 | zhe-ge cai te-bie hao-chi | 4 0 4 4 2 3 1 | | Ce plat est particulièrement bon
h319_s_tebiederizi | 今天是特别的日子 | jin-tian shi te-bie de ri-zi | 1 1 4 4 2 0 4 0 | | Aujourd’hui est un jour spécial
h319_s_xuanze | 你选择哪个 | ni xuan-ze na-ge | 3 3 2 3 0 | 2 3 2 3 0 | Tu choisis lequel ?
h319_s_duome | 多么漂亮啊 | duo-me piao-liang a | 1 0 4 0 0 | | Comme c’est beau !
'''),
 pairs=[pair(('除', 'chu', 2, 'à part'), ('出', 'chu', 1, 'sortir')), pair(('而', 'er', 2, 'et (而且)'), ('二', 'er', 4, 'deux'))],
 chars=chars('''
除 | chú | enlever, à part | 阝 | colline
而 | ér | et, mais | 而 | barbe
且 | qiě | de plus | 一 | un
或 | huò | ou | 戈 | hallebarde
较 | jiào | comparer | 车 | véhicule
特 | tè | spécial | 牛 | bœuf
选 | xuǎn | choisir | 辶 | marche
择 | zé | choisir | 扌 | main
'''),
 convs=[conv('hsk3-cantine', 'À la cantine, on choisit', '食堂阿姨', 'Dame de la cantine', 'Midi, à la cantine de l’usine. La dame de la cantine te sert.', {
  'a': node('你要米饭还是面条？', 'Nǐ yào mǐfàn háishi miàntiáo?', 'Tu veux du riz ou des nouilles ?', [
     o('米饭。除了米饭以外，我还要一个汤。', 'Mǐfàn. Chúle mǐfàn yǐwài, wǒ hái yào yí ge tāng.', 'Du riz. Et en plus du riz, je voudrais une soupe.', True, 'b'),
     o('我要米饭还是汤。', 'Wǒ yào mǐfàn háishi tāng.', '(还是 mal employé)', fix='还是 sert à poser une question. Ici, dis : « 我要米饭，还要一个汤 ».')]),
  'b': node('今天的鱼特别好吃，不但新鲜，而且不贵。', 'Jīntiān de yú tèbié hǎochī, búdàn xīnxiān, érqiě bú guì.', 'Le poisson est particulièrement bon aujourd’hui : frais, et en plus pas cher.', [
     o('那我要鱼！', 'Nà wǒ yào yú!', 'Alors je prends du poisson !', True, 'c'),
     o('那我不但要鱼。', 'Nà wǒ búdàn yào yú.', '(phrase pas finie)', fix='不但 va avec 而且. Ici, dis simplement : « 那我要鱼！ »')]),
  'c': node('其他人呢？你的同事要什么？', 'Qítā rén ne? Nǐ de tóngshì yào shénme?', 'Et les autres ? Ta collègue veut quoi ?', [
     o('她吃米饭或者面条都可以。', 'Tā chī mǐfàn huòzhě miàntiáo dōu kěyǐ.', 'Du riz ou des nouilles, ça lui va.', True, 'end'),
     o('她米饭或者面条吃都可以。', 'Tā mǐfàn huòzhě miàntiáo chī dōu kěyǐ.', '(mauvais ordre)', fix='Le verbe vient avant : « 她吃米饭或者面条都可以 ».')]),
  'end': node('好，给你们，多吃点儿！', 'Hǎo, gěi nǐmen, duō chī diǎnr!', 'Voilà pour vous, mangez bien !', end=True)})]))

# ---------------- HSK 3 · 20 ----------------
PACKS.append(dict(id='hsk3-20', file='hsk3-20-avenir.json', branch='hsk', level=3, publish=False,
 title='HSK 3 · 20 — Ton avenir, ta promotion',
 desc='Faire des efforts, améliorer ton niveau, saisir ta chance, décider : parler de ton projet de devenir cheffe d’équipe. 11 mots HSK 3 et 16 phrases.',
 grammar={'title': '为了 + but : « pour… »',
  'explain': '为了 + but se met au début de la phrase : 为了升职，我努力学汉语 = pour avoir une promotion, j’apprends le chinois. 为 + personne = « pour quelqu’un » : 我为家人工作.',
  'examples': [ex('为了升职，我努力学汉语。', 'Wèile shēngzhí, wǒ nǔlì xué Hànyǔ.', 'Pour avoir une promotion, j’apprends le chinois avec ardeur.'), ex('为了健康，我每天锻炼。', 'Wèile jiànkāng, wǒ měitiān duànliàn.', 'Pour ma santé, je fais du sport chaque jour.'), ex('我为我的家人工作。', 'Wǒ wèi wǒ de jiārén gōngzuò.', 'Je travaille pour ma famille.'), ex('我们一步步地来。', 'Wǒmen yíbùbù de lái.', 'Allons-y pas à pas.')],
  'tip': '地 (de) se met entre un adjectif et un verbe : 认真地检查 = contrôler sérieusement, 慢慢地说 = parler lentement. 得 (de) se met après le verbe : 说得很好.'},
 items=items('''
h320_weile | 为了 | wei-le | 4 0 | | Pour, afin de
h320_wei | 为 | wei | 4 | | Pour (quelqu’un)
h320_renzhen | 认真 | ren-zhen | 4 1 | | Sérieux, consciencieux
h320_nuli | 努力 | nu-li | 3 4 | | Faire des efforts
h320_yibubude | 一步步地 | yi-bu-bu-de | 2 4 4 0 | | Pas à pas (地 relie un mot au verbe qui suit)
h320_tigao | 提高 | ti-gao | 2 1 | | Améliorer, augmenter
h320_shuiping | 水平 | shui-ping | 3 2 | | Niveau
h320_jihui | 机会 | ji-hui | 1 4 | | Occasion, chance
h320_jueding | 决定 | jue-ding | 2 4 | | Décider ; décision
h320_dasuan | 打算 | da-suan | 3 4 | | Compter (faire), avoir l’intention
h320_bixu | 必须 | bi-xu | 4 1 | | Devoir absolument
h320_s_weile | 为了升职，我努力学汉语 | wei-le sheng-zhi wo nu-li xue Han-yu | 4 0 1 2 3 3 4 2 4 3 | 4 0 1 2 2 3 4 2 4 3 | Pour avoir une promotion, j’apprends le chinois
h320_s_wei | 我为我的家人工作 | wo wei wo de jia-ren gong-zuo | 3 4 3 0 1 2 1 4 | | Je travaille pour ma famille
h320_s_renzhen | 她工作很认真 | ta gong-zuo hen ren-zhen | 1 1 4 3 4 1 | | Elle travaille très sérieusement
h320_s_yibubude | 我们一步步地来 | wo-men yi-bu-bu-de lai | 3 0 2 4 4 0 2 | | Allons-y pas à pas
h320_s_nuli | 我会更努力 | wo hui geng nu-li | 3 4 4 3 4 | | Je vais faire encore plus d’efforts
h320_s_tigao | 我想提高汉语水平 | wo xiang ti-gao Han-yu shui-ping | 3 3 2 1 4 3 3 2 | 2 3 2 1 4 2 3 2 | Je veux améliorer mon niveau de chinois
h320_s_shuiping | 你的水平越来越高了 | ni de shui-ping yue lai yue gao le | 3 0 3 2 4 2 4 1 0 | | Ton niveau est de plus en plus élevé
h320_s_jihui | 这是一个好机会 | zhe shi yi ge hao ji-hui | 4 4 2 0 3 1 4 | | C’est une belle occasion
h320_s_xiexiejihui | 谢谢你给我这个机会 | xie-xie ni gei wo zhe-ge ji-hui | 4 0 3 3 3 4 0 1 4 | 4 0 2 2 3 4 0 1 4 | Merci de me donner cette chance
h320_s_jueding | 我决定了 | wo jue-ding le | 3 2 4 0 | | J’ai pris ma décision
h320_s_dasuan | 你打算做什么 | ni da-suan zuo shen-me | 3 3 4 4 2 0 | 2 3 4 4 2 0 | Qu’est-ce que tu comptes faire ?
h320_s_kaoshi | 我打算明年参加考试 | wo da-suan ming-nian can-jia kao-shi | 3 3 4 2 2 1 1 3 4 | 2 3 4 2 2 1 1 3 4 | Je compte passer l’examen l’année prochaine
h320_s_bixu | 我们必须准时 | wo-men bi-xu zhun-shi | 3 0 4 1 3 2 | | Nous devons absolument être à l’heure
h320_s_zuzhang | 我想当组长 | wo xiang dang zu-zhang | 3 3 1 3 3 | 2 3 1 2 3 | Je veux devenir cheffe d’équipe | Quand ton chef te demande tes projets, ose lui dire : 我想当组长。
h320_s_yiding | 我一定能做到 | wo yi-ding neng zuo-dao | 3 2 4 2 4 4 | | J’y arriverai, c’est sûr
h320_s_jiayou | 为自己加油 | wei zi-ji jia-you | 4 4 3 1 2 | | Encourage-toi toi-même !
'''),
 pairs=[pair(('必', 'bi', 4, 'devoir (必须)'), ('鼻', 'bi', 2, 'nez (鼻子)')), pair(('机', 'ji', 1, 'machine, occasion'), ('几', 'ji', 3, 'combien'))],
 chars=chars('''
认 | rèn | reconnaître | 讠 | parole
努 | nǔ | faire effort | 力 | force
提 | tí | soulever | 扌 | main
机 | jī | machine ; occasion | 木 | bois
定 | dìng | fixer, décider | 宀 | toit
算 | suàn | compter, calculer | ⺮ | bambou
必 | bì | forcément | 心 | cœur
'''),
 convs=[conv('hsk3-promotion', 'L’entretien pour devenir cheffe d’équipe', '陈经理', 'Directeur', 'Le directeur cherche une nouvelle cheffe d’équipe. Il te reçoit dans son bureau.', {
  'a': node('{name}，你为什么想当组长？', '{name}, nǐ wèishénme xiǎng dāng zǔzhǎng?', '{name}, pourquoi veux-tu devenir cheffe d’équipe ?', [
     o('因为我工作很认真，而且我想提高自己。', 'Yīnwèi wǒ gōngzuò hěn rènzhēn, érqiě wǒ xiǎng tígāo zìjǐ.', 'Parce que je travaille sérieusement, et je veux progresser.', True, 'b'),
     o('因为组长的钱多。', 'Yīnwèi zǔzhǎng de qián duō.', 'Parce que les chefs gagnent plus.', fix='C’est peut-être vrai, mais parle plutôt de tes qualités : « 因为我工作很认真，而且我想提高自己 ».')]),
  'b': node('你的汉语水平怎么样？', 'Nǐ de Hànyǔ shuǐpíng zěnmeyàng?', 'Et ton niveau de chinois ?', [
     o('为了这个工作，我每天学汉语。', 'Wèile zhège gōngzuò, wǒ měitiān xué Hànyǔ.', 'Pour ce poste, j’apprends le chinois tous les jours.', True, 'c'),
     o('我学汉语为了这个工作。', 'Wǒ xué Hànyǔ wèile zhège gōngzuò.', '(为了 mal placé)', fix='为了 + but se met au début : « 为了这个工作，我每天学汉语 ».')]),
  'c': node('很好。如果你当了组长，你打算怎么做？', 'Hěn hǎo. Rúguǒ nǐ dāng le zǔzhǎng, nǐ dǎsuàn zěnme zuò?', 'Très bien. Si tu deviens cheffe d’équipe, comment comptes-tu faire ?', [
     o('我打算先了解大家的问题，然后一起解决。', 'Wǒ dǎsuàn xiān liǎojiě dàjiā de wèntí, ránhòu yìqǐ jiějué.', 'Je compte d’abord écouter les problèmes de chacun, puis les résoudre ensemble.', True, 'end'),
     o('我打算一个人做所有的工作。', 'Wǒ dǎsuàn yí ge rén zuò suǒyǒu de gōngzuò.', 'Je compte faire tout le travail toute seule.', fix='Une cheffe d’équipe travaille avec son équipe ! Dis : « 我打算先了解大家的问题，然后一起解决 ».')]),
  'end': node('我决定了：你来当组长。恭喜你！', 'Wǒ juédìng le: nǐ lái dāng zǔzhǎng. Gōngxǐ nǐ!', 'C’est décidé : tu seras cheffe d’équipe. Félicitations !', end=True)})],
 bonus=[{'h': '功夫不负有心人', 'p': 'gōngfu bú fù yǒuxīnrén', 'fr': 'Les efforts finissent toujours par payer', 'note': 'Tu as fini le parcours HSK 3. 恭喜！'}]))

# ---------------- Branche Usine et travail ----------------
PACKS.append(dict(id='travail-compter', file='travail-01-compter.json', branch='travail', publish=True,
 title='Usine · Compter à l’atelier',
 desc='Compter les paires et les cartons, dire ce qui manque, faire le total de fin de poste.',
 grammar={'title': 'Les classificateurs (量词)',
  'explain': 'Entre le nombre et l’objet, on met un petit mot qui dépend de l’objet : 双 (une paire), 箱 (un carton), 个 (le mot passe-partout). Et « deux » devant un classificateur se dit 两 (liǎng), jamais 二 (èr).',
  'examples': [ex('一双鞋', 'yì shuāng xié', 'une paire de chaussures'), ex('两箱胶水', 'liǎng xiāng jiāoshuǐ', 'deux cartons de colle'), ex('三个人', 'sān ge rén', 'trois personnes'), ex('二十双', 'èrshí shuāng', 'vingt paires (ici 二, car c’est « vingt »)')],
  'tip': 'Si tu ne connais pas le bon classificateur, utilise 个 (ge) : on te comprendra.'},
 items=items('''
n_liang | 两 | liang | 3 | | Deux (devant une quantité)
n_yibai | 一百 | yi-bai | 4 3 | | Cent (100)
n_duoshaoshuang | 多少双 | duo-shao shuang | 1 0 1 | | Combien de paires ? | Demande à un collègue combien de paires il a faites : 多少双？
n_sanshishuang | 三十双鞋 | san-shi shuang xie | 1 2 1 2 | | Trente paires de chaussures
n_yixiang | 一箱 | yi xiang | 4 1 | | Un carton
n_bugou | 不够 | bu gou | 2 4 | | Pas assez
n_haicha | 还差五双 | hai cha wu shuang | 2 4 3 1 | | Il manque encore cinq paires
n_yigong | 一共多少 | yi-gong duo-shao | 2 4 1 0 | | Combien au total ? | À la fin du comptage, demande : 一共多少？
n_shuang | 双 | shuang | 1 | | Paire (pour compter les chaussures)
n_xiangzi | 箱子 | xiang-zi | 1 0 | | Carton, caisse
n_shu | 数 | shu | 3 | | Compter
n_shuyixia | 我数一下 | wo shu yi-xia | 3 3 2 4 | 2 3 2 4 | Je vais compter | Avant de fermer un carton, dis à ton chef d’équipe : 我数一下。
n_shucuo | 数错了 | shu cuo le | 3 4 0 | | Je me suis trompée en comptant
n_zaishu | 再数一遍 | zai shu yi bian | 4 3 2 4 | | Recompte encore une fois
n_yixiangduoshao | 一箱多少双 | yi xiang duo-shao shuang | 4 1 1 0 1 | | Combien de paires par carton ? | Demande à ton chef d’équipe : 一箱多少双？
n_shiershuang | 一箱十二双 | yi xiang shi-er shuang | 4 1 2 4 1 | | Douze paires par carton
n_jintian | 今天做了多少双 | jin-tian zuo le duo-shao shuang | 1 1 4 0 1 0 1 | | Combien de paires aujourd’hui ?
n_jiushi | 我做了九十双 | wo zuo le jiu-shi shuang | 3 4 0 3 2 1 | | J’ai fait quatre-vingt-dix paires
n_wubai | 五百双 | wu-bai shuang | 3 3 1 | 2 3 1 | Cinq cents paires
n_yiqian | 一千 | yi-qian | 4 1 | | Mille (1 000)
n_haichaduoshao | 还差多少 | hai cha duo-shao | 2 4 1 0 | | Il en manque combien ?
n_haiyoujixiang | 还有几箱 | hai you ji xiang | 2 3 3 1 | 2 2 3 1 | Il reste combien de cartons ?
n_duole | 多了两双 | duo le liang shuang | 1 0 3 1 | | Il y a deux paires en trop
n_shaole | 少了一双 | shao le yi shuang | 3 0 4 1 | | Il manque une paire
n_goule | 够了 | gou le | 4 0 | | Ça suffit, c’est assez
n_duoshaoma | 多少码 | duo-shao ma | 1 0 3 | | Quelle pointure ?
n_sanshibama | 三十八码 | san-shi-ba ma | 1 2 1 3 | | Pointure 38
n_zhuangxiang | 装箱 | zhuang xiang | 1 1 | | Mettre en carton
'''),
 pairs=[pair(('箱', 'xiang', 1, 'carton, caisse'), ('想', 'xiang', 3, 'vouloir'))],
 chars=chars('''
双 | shuāng | paire | 又 | main
箱 | xiāng | caisse | 竹 | bambou
鞋 | xié | chaussure | 革 | cuir
够 | gòu | assez | 夕 | soir
差 | chà | manquer | 工 | travail
共 | gòng | ensemble | 八 | huit
'''),
 convs=[conv('compter', 'Le comptage de fin de poste', '组长', 'Chef d’équipe', 'Fin de journée. Ton chef d’équipe vérifie la production.', {
  'a': node('今天做了多少双？', 'Jīntiān zuò le duōshao shuāng?', 'Combien de paires as-tu faites aujourd’hui ?', [
     o('做了八十双。', 'Zuò le bāshí shuāng.', 'J’en ai fait quatre-vingts.', True, 'b'),
     o('八点。', 'Bā diǎn.', 'Huit heures.', fix='八点 = huit heures. Il demande combien : « 八十双 » (80 paires).')]),
  'b': node('不够，今天要一百双。', 'Bú gòu, jīntiān yào yìbǎi shuāng.', 'Pas assez, aujourd’hui il en faut cent.', [
     o('还差二十双，我马上做。', 'Hái chà èrshí shuāng, wǒ mǎshàng zuò.', 'Il en manque vingt, je m’y mets tout de suite.', True, 'c'),
     o('还差十双。', 'Hái chà shí shuāng.', 'Il en manque dix.', fix='100 − 80 = 20 : « 还差二十双 ».')]),
  'c': node('胶水还有几箱？', 'Jiāoshuǐ hái yǒu jǐ xiāng?', 'Il reste combien de cartons de colle ?', [
     o('还有两箱。', 'Hái yǒu liǎng xiāng.', 'Il en reste deux.', True, 'end'),
     o('还有二箱。', 'Hái yǒu èr xiāng.', '(erreur)', fix='Devant un classificateur, on dit 两, pas 二 : « 两箱 ».')]),
  'end': node('好，加油！', 'Hǎo, jiāyóu!', 'Bien, courage !', end=True)})],
 bonus=[{'h': '一五一十', 'p': 'yī wǔ yī shí', 'fr': 'En détail, point par point', 'note': 'Mot à mot « un, cinq, un, dix » : tout raconter, comme si on comptait.'}]))

# ---------------- Branche Vie quotidienne ----------------
PACKS.append(dict(id='quotidien-marche', file='quotidien-01-marche.json', branch='quotidien', publish=True,
 title='Vie quotidienne · Au marché',
 desc='Acheter des produits, demander le prix, négocier, payer.',
 grammar={'title': '要 : « je veux, je prends »',
  'explain': '要 (yào) est le mot normal pour commander ou acheter : 我要这个 = je prends celui-ci. C’est plus direct que 想 (avoir envie). 不要 = je n’en veux pas.',
  'examples': [ex('我要这个。', 'Wǒ yào zhège.', 'Je prends celui-ci.'), ex('我要一斤西红柿。', 'Wǒ yào yì jīn xīhóngshì.', 'Je voudrais un demi-kilo de tomates.'), ex('不要，谢谢。', 'Bú yào, xièxie.', 'Non merci.')],
  'tip': '斤 (jīn) = un demi-kilo : c’est l’unité de poids des marchés chinois.'},
 items=items('''
q_yijin | 一斤多少钱 | yi jin duo-shao qian | 4 1 1 0 2 | | Combien le demi-kilo ? | Dans une boutique chinoise, demande : 一斤多少钱？
q_taigui | 太贵了 | tai gui le | 4 4 0 | | C’est trop cher
q_pianyi | 便宜一点儿 | pian-yi yi-dian-r | 2 0 4 3 0 | | Un peu moins cher
q_woyao | 我要这个 | wo yao zhe-ge | 3 4 4 0 | | Je prends celui-ci
q_buyao | 不要 | bu yao | 2 4 | | Je n’en veux pas
q_xihongshi | 西红柿 | xi-hong-shi | 1 2 4 | | Tomate
q_jidan | 鸡蛋 | ji-dan | 1 4 | | Œuf
q_dami | 大米 | da-mi | 4 3 | | Riz (cru)
q_you | 油 | you | 2 | | Huile
q_yu | 鱼 | yu | 2 | | Poisson
q_zhaoqian | 找钱 | zhao qian | 3 2 | | Rendre la monnaie
q_weixin | 可以用微信吗 | ke-yi yong Wei-xin ma | 3 3 4 1 4 0 | 2 3 4 1 4 0 | Je peux payer avec WeChat ?
q_yigong | 一共多少钱 | yi-gong duo-shao qian | 2 4 1 0 2 | | Ça fait combien en tout ? | À la caisse d’une boutique chinoise, demande : 一共多少钱？
q_youmeiyou | 有没有鸡蛋 | you mei you ji-dan | 3 2 3 1 4 | | Tu as des œufs ?
q_geiwo | 给我两个 | gei wo liang ge | 3 3 3 0 | 2 2 3 0 | Donne-m’en deux
q_xinxian | 新鲜吗 | xin-xian ma | 1 1 0 | | C’est frais ?
q_tudou | 土豆 | tu-dou | 3 4 | | Pomme de terre
q_yangcong | 洋葱 | yang-cong | 2 1 | | Oignon
q_lajiao | 辣椒 | la-jiao | 4 1 | | Piment
q_xiangjiao | 香蕉 | xiang-jiao | 1 1 | | Banane
q_jirou | 鸡肉 | ji-rou | 1 4 | | Viande de poulet
q_niurou | 牛肉 | niu-rou | 2 4 | | Viande de bœuf
q_mianbao | 面包 | mian-bao | 4 1 | | Pain
q_yan | 盐 | yan | 2 | | Sel
q_tang | 糖 | tang | 2 | | Sucre
q_suliaodai | 塑料袋 | su-liao-dai | 4 4 4 | | Sachet en plastique
q_xianjin | 现金 | xian-jin | 4 1 | | Espèces (billets, pièces)
'''),
 pairs=[pair(('油', 'you', 2, 'huile'), ('有', 'you', 3, 'avoir')), pair(('鱼', 'yu', 2, 'poisson'), ('雨', 'yu', 3, 'pluie'))],
 chars=chars('''
西 | xī | ouest | 西 | ouest
红 | hóng | rouge | 纟 | soie
鸡 | jī | poulet | 鸟 | oiseau
蛋 | dàn | œuf | 虫 | insecte
鱼 | yú | poisson | 鱼 | poisson
油 | yóu | huile | 氵 | eau
'''),
 convs=[conv('marche', 'Au stand de légumes', '老板', 'Vendeur', 'Tu fais tes courses chez un commerçant chinois.', {
  'a': node('你要什么？', 'Nǐ yào shénme?', 'Qu’est-ce que tu veux ?', [
     o('我要一斤西红柿。', 'Wǒ yào yì jīn xīhóngshì.', 'Un demi-kilo de tomates.', True, 'b'),
     o('我不要。', 'Wǒ bú yào.', 'Je ne veux rien.', fix='Dis ce que tu veux : « 我要… ».')]),
  'b': node('一斤八块。', 'Yì jīn bā kuài.', 'Huit yuans le demi-kilo.', [
     o('太贵了！便宜一点儿吧。', 'Tài guì le! Piányi yìdiǎnr ba.', 'Trop cher ! Un peu moins, s’il te plaît.', True, 'c'),
     o('好的，给你钱。', 'Hǎo de, gěi nǐ qián.', 'D’accord, voici l’argent.', True, 'end')]),
  'c': node('好吧，七块。', 'Hǎo ba, qī kuài.', 'Bon, sept yuans.', [
     o('好，可以用微信吗？', 'Hǎo, kěyǐ yòng Wēixìn ma?', 'D’accord, je peux payer avec WeChat ?', True, 'end')]),
  'end': node('可以，谢谢！', 'Kěyǐ, xièxie!', 'Oui, merci !', end=True)})],
 bonus=[{'h': '讨价还价', 'p': 'tǎojià-huánjià', 'fr': 'Marchander', 'note': 'Littéralement « demander un prix, rendre un prix ».'}]))

# ---------------- Vie quotidienne · 2 : restaurant ----------------
PACKS.append(dict(id='quotidien-02-restaurant', file='quotidien-02-restaurant.json', branch='quotidien', publish=False,
 title='Vie quotidienne · Au restaurant et à la cantine',
 desc='Commander un plat, dire si tu as faim, demander pas trop piquant, payer ou emporter.',
 grammar={'title': '来 + quantité : commander',
  'explain': 'Au restaurant, les Chinois ne disent presque jamais « je voudrais ». Ils disent 来 (lái, « venir ») + la quantité + le plat : 来一碗米饭 = un bol de riz, s’il te plaît. C’est poli et très naturel.',
  'examples': [ex('来一碗米饭。', 'Lái yì wǎn mǐfàn.', 'Un bol de riz, s’il te plaît.'), ex('来两瓶矿泉水。', 'Lái liǎng píng kuàngquánshuǐ.', 'Deux bouteilles d’eau minérale.'), ex('再来一碗。', 'Zài lái yì wǎn.', 'Encore un bol.'), ex('来一个炒饭，不要太辣。', 'Lái yí ge chǎofàn, bú yào tài là.', 'Un riz sauté, pas trop piquant.')],
  'tip': '碗 (bol) et 瓶 (bouteille) servent aussi à compter : 一碗汤 = un bol de soupe, 一瓶水 = une bouteille d’eau.'},
 items=items('''
q2_shitang | 食堂 | shi-tang | 2 2 | | Cantine | À midi, demande à une collègue : 你去食堂吗？
q2_wan | 碗 | wan | 3 | | Bol
q2_kuaizi | 筷子 | kuai-zi | 4 0 | | Baguettes
q2_shaozi | 勺子 | shao-zi | 2 0 | | Cuillère
q2_caidan | 菜单 | cai-dan | 4 1 | | Menu, la carte
q2_diancai | 点菜 | dian cai | 3 4 | | Commander (des plats)
q2_maidan | 买单 | mai dan | 3 1 | | Payer l’addition
q2_dabao | 打包 | da bao | 3 1 | | Emballer pour emporter
q2_la | 辣 | la | 4 | | Piquant, pimenté
q2_tian | 甜 | tian | 2 | | Sucré
q2_xian | 咸 | xian | 2 | | Salé
q2_e | 饿 | e | 4 | | Avoir faim
q2_ke | 渴 | ke | 3 | | Avoir soif
q2_bao | 饱 | bao | 3 | | Rassasiée (j’ai assez mangé)
q2_tang | 汤 | tang | 1 | | Soupe
q2_jiaozi | 饺子 | jiao-zi | 3 0 | | Raviolis chinois
q2_chaofan | 炒饭 | chao-fan | 3 4 | | Riz sauté
q2_kuangquanshui | 矿泉水 | kuang-quan-shui | 4 2 3 | | Eau minérale
q2_s_laiyiwan | 来一碗米饭 | lai yi wan mi-fan | 2 4 3 3 4 | 2 4 2 3 4 | Un bol de riz, s’il te plaît | Au restaurant chinois ou à la cantine, commande : 来一碗米饭。
q2_s_buyaotaila | 不要太辣 | bu yao tai la | 2 4 4 4 | | Pas trop piquant
q2_s_youbulade | 有不辣的吗 | you bu la de ma | 3 2 4 0 0 | | Il y a des plats pas piquants ?
q2_s_zheshishenmecai | 这是什么菜 | zhe shi shen-me cai | 4 4 2 0 4 | | C’est quel plat ? | À la cantine, montre un plat que tu ne connais pas et demande : 这是什么菜？
q2_s_eile | 我饿了 | wo e le | 3 4 0 | | J’ai faim
q2_s_chibaole | 我吃饱了 | wo chi bao le | 3 1 3 0 | | J’ai bien mangé, je n’ai plus faim
q2_s_buchizhurou | 我不吃猪肉 | wo bu chi zhu-rou | 3 4 1 1 4 | | Je ne mange pas de porc
q2_s_laiyiping | 来一瓶矿泉水 | lai yi ping kuang-quan-shui | 2 4 2 4 2 3 | | Une bouteille d’eau minérale
q2_s_zailaiyiwan | 再来一碗 | zai lai yi wan | 4 2 4 3 | | Encore un bol, s’il te plaît
q2_s_zaizhechi | 在这儿吃还是带走 | zai zhe-r chi hai-shi dai zou | 4 4 0 1 2 0 4 3 | | Sur place ou à emporter ?
q2_s_bangwodabao | 帮我打包 | bang wo da bao | 1 3 3 1 | 1 2 3 1 | Mets-le-moi à emporter
q2_s_fuwuyuanmaidan | 服务员，买单 | fu-wu-yuan mai dan | 2 4 2 3 1 | | L’addition, s’il vous plaît !
'''),
 pairs=[pair(('汤', 'tang', 1, 'soupe'), ('糖', 'tang', 2, 'sucre')), pair(('饱', 'bao', 3, 'rassasiée'), ('包', 'bao', 1, 'sac, emballer'))],
 chars=chars('''
饭 | fàn | repas, riz cuit | 饣 | nourriture
饿 | è | avoir faim | 饣 | nourriture
饱 | bǎo | rassasiée | 饣 | nourriture
碗 | wǎn | bol | 石 | pierre
筷 | kuài | baguette | 竹 | bambou
汤 | tāng | soupe | 氵 | eau
辣 | là | piquant | 辛 | saveur forte
甜 | tián | sucré | 舌 | langue
'''),
 convs=[conv('restaurant', 'Un midi au petit restaurant', '服务员', 'Serveuse', 'Pause de midi. Tu vas manger dans un petit restaurant chinois près de l’usine.', {
  'a': node('你好！吃什么？', 'Nǐ hǎo! Chī shénme?', 'Bonjour ! Tu manges quoi ?', [
     o('来一个炒饭。', 'Lái yí ge chǎofàn.', 'Un riz sauté, s’il te plaît.', True, 'b'),
     o('我饿了。', 'Wǒ è le.', 'J’ai faim.', fix='Elle sait que tu as faim ! Dis ce que tu veux : « 来一个炒饭 ».')]),
  'b': node('要辣的吗？', 'Yào là de ma?', 'Tu le veux piquant ?', [
     o('不要太辣，谢谢。', 'Bú yào tài là, xièxie.', 'Pas trop piquant, merci.', True, 'c'),
     o('要，我喜欢辣的。', 'Yào, wǒ xǐhuan là de.', 'Oui, j’aime le piquant.', True, 'c'),
     o('我很辣。', 'Wǒ hěn là.', 'Je suis très piquante.', fix='我很辣 = « je suis piquante » ! Dis « 不要太辣 » (pas trop piquant) ou « 要辣的 ».')]),
  'c': node('喝什么？', 'Hē shénme?', 'Et à boire ?', [
     o('来一瓶矿泉水。', 'Lái yì píng kuàngquánshuǐ.', 'Une bouteille d’eau minérale.', True, 'd'),
     o('来一碗矿泉水。', 'Lái yì wǎn kuàngquánshuǐ.', 'Un bol d’eau minérale.', fix='L’eau minérale, c’est en bouteille : « 一瓶矿泉水 ».')]),
  'd': node('吃饱了吗？', 'Chī bǎo le ma?', 'Tu as bien mangé ?', [
     o('吃饱了！服务员，买单。', 'Chī bǎo le! Fúwùyuán, mǎidān.', 'Oui, j’ai bien mangé ! L’addition, s’il vous plaît.', True, 'end'),
     o('我渴了。', 'Wǒ kě le.', 'J’ai soif.', fix='渴 = avoir soif. Pour dire que tu as assez mangé : « 吃饱了 ».')]),
  'end': node('一共二十五块。谢谢，慢走！', 'Yígòng èrshíwǔ kuài. Xièxie, màn zǒu!', 'Ça fait vingt-cinq yuans en tout. Merci, au revoir !', end=True)})],
 bonus=[{'h': '慢走', 'p': 'màn zǒu', 'fr': 'Au revoir (à quelqu’un qui part)', 'note': 'Mot à mot « marche lentement » : le patron le dit aux clients qui s’en vont.'}]))

# ---------------- Vie quotidienne · 3 : transport ----------------
PACKS.append(dict(id='quotidien-03-transport', file='quotidien-03-transport.json', branch='quotidien', publish=False,
 title='Vie quotidienne · Moto-taxi, bus et taxi',
 desc='Dire où tu vas, demander le prix, guider le chauffeur et demander l’arrêt.',
 grammar={'title': '在 + lieu + verbe : dire où ça se passe',
  'explain': 'En chinois, le lieu vient AVANT l’action : 在 (zài) + lieu + verbe. Pour dire « arrête-toi ici », on dit 在这儿停 (mot à mot « ici arrête-toi »). En français c’est l’inverse, alors entraîne-toi !',
  'examples': [ex('请在这儿停。', 'Qǐng zài zhèr tíng.', 'Arrête-toi ici, s’il te plaît.'), ex('在路口左拐。', 'Zài lùkǒu zuǒ guǎi.', 'Au carrefour, tourne à gauche.'), ex('我在车站下车。', 'Wǒ zài chēzhàn xià chē.', 'Je descends à la gare.'), ex('我在路口等你。', 'Wǒ zài lùkǒu děng nǐ.', 'Je t’attends au carrefour.')],
  'tip': 'Pour appeler un chauffeur poliment, dis 师傅 (shīfu) : c’est le mot normal pour tous les chauffeurs et les ouvriers qualifiés.'},
 items=items('''
q3_motuoche | 摩托车 | mo-tuo-che | 2 1 1 | | Moto
q3_modi | 摩的 | mo-di | 2 1 | | Moto-taxi (zémidjan)
q3_siji | 司机 | si-ji | 1 1 | | Chauffeur
q3_shifu | 师傅 | shi-fu | 1 0 | | Chef ! (pour appeler un chauffeur) | En moto-taxi ou en taxi avec un chauffeur chinois, appelle-le : 师傅！
q3_toukui | 头盔 | tou-kui | 2 1 | | Casque
q3_gongjiaoche | 公交车 | gong-jiao-che | 1 1 1 | | Bus (en ville)
q3_chezhan | 车站 | che-zhan | 1 4 | | Gare routière, station
q3_zhan | 站 | zhan | 4 | | Arrêt (de bus)
q3_shangche | 上车 | shang che | 4 1 | | Monter (dans un véhicule)
q3_xiache | 下车 | xia che | 4 1 | | Descendre (d’un véhicule)
q3_ting | 停 | ting | 2 | | S’arrêter
q3_lukou | 路口 | lu-kou | 4 3 | | Carrefour
q3_hongludeng | 红绿灯 | hong-lv-deng | 2 4 1 | | Feu (de circulation)
q3_guai | 拐 | guai | 3 | | Tourner
q3_yizhizou | 一直走 | yi-zhi zou | 4 2 3 | | Tout droit
q3_duche | 堵车 | du che | 3 1 | | Embouteillage
q3_dizhi | 地址 | di-zhi | 4 3 | | Adresse
q3_s_quxiechang | 我去鞋厂 | wo qu xie-chang | 3 4 2 3 | | Je vais à l’usine de chaussures
q3_s_daoshichang | 到市场多少钱 | dao shi-chang duo-shao qian | 4 4 3 1 0 2 | | C’est combien jusqu’au marché ? | Avant de monter, demande le prix au chauffeur : 到市场多少钱？
q3_s_zaizheerting | 请在这儿停 | qing zai zhe-r ting | 3 4 4 0 2 | | Arrête-toi ici, s’il te plaît
q3_s_zuoguai | 在路口左拐 | zai lu-kou zuo guai | 4 4 3 3 3 | 4 4 3 2 3 | Au carrefour, tourne à gauche
q3_s_youguai | 右拐 | you guai | 4 3 | | Tourne à droite
q3_s_yaoxiache | 我要下车 | wo yao xia che | 3 4 4 1 | | Je veux descendre
q3_s_daolema | 到了吗 | dao le ma | 4 0 0 | | On est arrivés ?
q3_s_duchele | 堵车了 | du che le | 3 1 0 | | Ça bouchonne
q3_s_xiayizhan | 下一站是哪儿 | xia yi zhan shi na-r | 4 2 4 4 3 0 | | Le prochain arrêt, c’est où ?
q3_s_zheluche | 这路车去市场吗 | zhe lu che qu shi-chang ma | 4 4 1 4 4 3 0 | | Ce bus va au marché ?
q3_s_dengni | 我在路口等你 | wo zai lu-kou deng ni | 3 4 4 3 3 3 | 3 4 4 3 2 3 | Je t’attends au carrefour
'''),
 pairs=[pair(('停', 'ting', 2, 's’arrêter'), ('听', 'ting', 1, 'écouter')), pair(('拐', 'guai', 3, 'tourner'), ('怪', 'guai', 4, 'bizarre'))],
 chars=chars('''
站 | zhàn | arrêt, se tenir debout | 立 | debout
停 | tíng | s’arrêter | 亻 | personne
拐 | guǎi | tourner | 扌 | main
堵 | dǔ | boucher | 土 | terre
灯 | dēng | lampe, feu | 火 | feu
机 | jī | machine | 木 | bois
摩 | mó | frotter (dans « moto ») | 手 | main
'''),
 convs=[conv('transport', 'En taxi dans une ville chinoise', '司机', 'Chauffeur de taxi', 'Tu es en voyage en Chine. Tu montes dans un taxi pour aller à la gare.', {
  'a': node('你好，去哪儿？', 'Nǐ hǎo, qù nǎr?', 'Bonjour, on va où ?', [
     o('师傅，去火车站。', 'Shīfu, qù huǒchēzhàn.', 'Chef, à la gare, s’il vous plaît.', True, 'b'),
     o('我在这儿。', 'Wǒ zài zhèr.', 'Je suis ici.', fix='Il demande où tu vas : réponds « 去… » + le lieu, par exemple « 去火车站 ».')]),
  'b': node('前面堵车，我们右拐，好吗？', 'Qiánmiàn dǔchē, wǒmen yòu guǎi, hǎo ma?', 'Ça bouchonne devant, on tourne à droite, d’accord ?', [
     o('好，没问题。', 'Hǎo, méi wèntí.', 'D’accord, pas de problème.', True, 'c'),
     o('我要下车。', 'Wǒ yào xià chē.', 'Je veux descendre.', fix='Pas besoin de descendre ! Il te propose un autre chemin : dis « 好，没问题 ».')]),
  'c': node('到了。在这儿停吗？', 'Dào le. Zài zhèr tíng ma?', 'On est arrivés. Je m’arrête ici ?', [
     o('对，请在这儿停。多少钱？', 'Duì, qǐng zài zhèr tíng. Duōshao qián?', 'Oui, arrêtez-vous ici. C’est combien ?', True, 'end'),
     o('请这儿在停。', 'Qǐng zhèr zài tíng.', '(phrase mal construite)', fix='在 se met juste avant le lieu, puis vient le verbe : « 请在这儿停 ».')]),
  'end': node('三十块。谢谢！', 'Sānshí kuài. Xièxie!', 'Trente yuans. Merci !', end=True)})],
 bonus=[{'h': '一路平安', 'p': 'yílù píng’ān', 'fr': 'Bon voyage !', 'note': 'Mot à mot « toute la route en paix » : à dire à quelqu’un qui part loin.'}]))

# ---------------- Vie quotidienne · 4 : santé ----------------
PACKS.append(dict(id='quotidien-04-sante', file='quotidien-04-sante.json', branch='quotidien', publish=False,
 title='Vie quotidienne · Pharmacie et médecin',
 desc='Dire où tu as mal, expliquer que tu as de la fièvre ou que tu t’es blessée, comprendre comment prendre un médicament.',
 grammar={'title': '… 疼 : dire où tu as mal',
  'explain': 'Pour dire « j’ai mal à… », on dit la partie du corps puis 疼 (téng, « avoir mal ») : 我头疼 = j’ai mal à la tête (mot à mot « moi tête mal »). Pas besoin de verbe « avoir ».',
  'examples': [ex('我头疼。', 'Wǒ tóu téng.', 'J’ai mal à la tête.'), ex('我肚子疼。', 'Wǒ dùzi téng.', 'J’ai mal au ventre.'), ex('我的脚很疼。', 'Wǒ de jiǎo hěn téng.', 'J’ai très mal au pied.'), ex('你哪儿疼？', 'Nǐ nǎr téng?', 'Où as-tu mal ?')],
  'tip': 'Pour dire « je ne me sens pas bien » sans savoir où, dis simplement 我不舒服 (wǒ bù shūfu).'},
 items=items('''
q4_teng | 疼 | teng | 2 | | Avoir mal, douleur
q4_tou | 头 | tou | 2 | | Tête
q4_duzi | 肚子 | du-zi | 4 0 | | Ventre
q4_yao | 腰 | yao | 1 | | Bas du dos, reins
q4_shou | 手 | shou | 3 | | Main
q4_jiao | 脚 | jiao | 3 | | Pied
q4_ya | 牙 | ya | 2 | | Dent
q4_fashao | 发烧 | fa-shao | 1 1 | | Avoir de la fièvre
q4_ganmao | 感冒 | gan-mao | 3 4 | | Rhume, grippe
q4_kesou | 咳嗽 | ke-sou | 2 0 | | Tousser
q4_nveji | 疟疾 | nve-ji | 4 0 | | Paludisme
q4_yaodian | 药店 | yao-dian | 4 4 | | Pharmacie
q4_kanbing | 看病 | kan bing | 4 4 | | Aller voir le médecin
q4_shoushang | 受伤 | shou-shang | 4 1 | | Se blesser
q4_liuxue | 流血 | liu xue | 2 4 | | Saigner
q4_shufu | 舒服 | shu-fu | 1 0 | | Se sentir bien, à l’aise
q4_s_bushufu | 我不舒服 | wo bu shu-fu | 3 4 1 0 | | Je ne me sens pas bien | Si tu es malade à l’atelier, dis à ton chef d’équipe : 我不舒服。
q4_s_touteng | 我头疼 | wo tou teng | 3 2 2 | | J’ai mal à la tête
q4_s_duziteng | 我肚子疼 | wo du-zi teng | 3 4 0 2 | | J’ai mal au ventre
q4_s_yaoteng | 我腰疼 | wo yao teng | 3 1 2 | | J’ai mal au dos
q4_s_narteng | 哪儿疼 | na-r teng | 3 0 2 | | Où as-tu mal ?
q4_s_fashaole | 我发烧了 | wo fa-shao le | 3 1 1 0 | | J’ai de la fièvre
q4_s_shoushangle | 我的手受伤了 | wo de shou shou-shang le | 3 0 3 4 1 0 | | Je me suis blessée à la main | Si tu te blesses à une machine, préviens tout de suite ton chef : 我的手受伤了！
q4_s_ganmaoyao | 有感冒药吗 | you gan-mao yao ma | 3 3 4 4 0 | 2 3 4 4 0 | Vous avez un médicament contre le rhume ?
q4_s_jici | 一天吃几次 | yi tian chi ji ci | 4 1 1 3 4 | | Combien de fois par jour ?
q4_s_sanci | 一天三次 | yi tian san ci | 4 1 1 4 | | Trois fois par jour
q4_s_qukanbing | 我要去看病 | wo yao qu kan bing | 3 4 4 4 4 | | Je dois aller voir le médecin
q4_s_haoduole | 好多了 | hao duo le | 3 1 0 | | Ça va beaucoup mieux
q4_s_duoheshui | 多喝水 | duo he shui | 1 1 3 | | Bois beaucoup d’eau
'''),
 pairs=[pair(('腰', 'yao', 1, 'bas du dos'), ('药', 'yao', 4, 'médicament')), pair(('头', 'tou', 2, 'tête'), ('豆', 'dou', 4, 'haricot (土豆)'))],
 chars=chars('''
疼 | téng | avoir mal | 疒 | maladie
病 | bìng | maladie | 疒 | maladie
头 | tóu | tête | 大 | grand
肚 | dù | ventre | 月 | chair
腰 | yāo | bas du dos | 月 | chair
脚 | jiǎo | pied | 月 | chair
烧 | shāo | brûler, fièvre | 火 | feu
店 | diàn | magasin | 广 | abri
'''),
 convs=[conv('pharmacie', 'À la pharmacie', '店员', 'Pharmacienne', 'Tu ne te sens pas bien. Tu vas à la pharmacie chinoise près de l’usine.', {
  'a': node('你好，你哪儿不舒服？', 'Nǐ hǎo, nǐ nǎr bù shūfu?', 'Bonjour, qu’est-ce qui ne va pas ?', [
     o('我头疼，也发烧了。', 'Wǒ tóu téng, yě fāshāo le.', 'J’ai mal à la tête, et j’ai de la fièvre.', True, 'b'),
     o('我很舒服。', 'Wǒ hěn shūfu.', 'Je me sens très bien.', fix='舒服 = se sentir bien ! Dis « 我不舒服 », puis où tu as mal : « 我头疼 ».')]),
  'b': node('你咳嗽吗？', 'Nǐ késou ma?', 'Tu tousses ?', [
     o('有一点儿咳嗽。', 'Yǒu yìdiǎnr késou.', 'Je tousse un peu.', True, 'c'),
     o('不咳嗽。', 'Bù késou.', 'Je ne tousse pas.', True, 'c'),
     o('我是咳嗽。', 'Wǒ shì késou.', '(phrase mal construite)', fix='Pas besoin de 是 ici : dis « 有一点儿咳嗽 » (un peu) ou « 不咳嗽 ».')]),
  'c': node('你感冒了。这个药一天三次，一次两片。', 'Nǐ gǎnmào le. Zhège yào yì tiān sān cì, yí cì liǎng piàn.', 'Tu as un rhume. Ce médicament : trois fois par jour, deux comprimés à chaque fois.', [
     o('好的，饭前吃还是饭后吃？', 'Hǎo de, fàn qián chī háishi fàn hòu chī?', 'D’accord. Avant ou après le repas ?', True, 'd'),
     o('一天两次，对吗？', 'Yì tiān liǎng cì, duì ma?', 'Deux fois par jour, c’est ça ?', fix='Non : 一天三次 = trois fois par jour. 两片 = deux comprimés.')]),
  'd': node('饭后吃。多喝水，多休息。', 'Fàn hòu chī. Duō hē shuǐ, duō xiūxi.', 'Après le repas. Bois beaucoup d’eau et repose-toi bien.', [
     o('谢谢！多少钱？', 'Xièxie! Duōshao qián?', 'Merci ! C’est combien ?', True, 'end')]),
  'end': node('十五块。早日康复！', 'Shíwǔ kuài. Zǎorì kāngfù!', 'Quinze yuans. Bon rétablissement !', end=True)})],
 bonus=[{'h': '早日康复', 'p': 'zǎorì kāngfù', 'fr': 'Bon rétablissement !', 'note': 'À dire à une collègue malade : elle sera touchée que tu le dises en chinois.'}]))

# ---------------- Vie quotidienne · 5 : téléphone et WeChat ----------------
PACKS.append(dict(id='quotidien-05-wechat', file='quotidien-05-wechat.json', branch='quotidien', publish=False,
 title='Vie quotidienne · Téléphone et WeChat',
 desc='Échanger ton numéro, ajouter quelqu’un sur WeChat, envoyer un message ou un vocal, payer avec le QR code.',
 grammar={'title': '给 + personne + verbe : « à quelqu’un »',
  'explain': 'Pour dire « appeler quelqu’un » ou « envoyer un message à quelqu’un », on met 给 (gěi) + la personne AVANT le verbe : 给我打电话 = appelle-moi (mot à mot « à moi téléphone »).',
  'examples': [ex('给我打电话。', 'Gěi wǒ dǎ diànhuà.', 'Appelle-moi.'), ex('我给你发消息。', 'Wǒ gěi nǐ fā xiāoxi.', 'Je t’envoie un message.'), ex('你给组长打电话吧。', 'Nǐ gěi zǔzhǎng dǎ diànhuà ba.', 'Appelle le chef d’équipe.'), ex('她给我发了一个红包。', 'Tā gěi wǒ fā le yí ge hóngbāo.', 'Elle m’a envoyé une enveloppe rouge.')],
  'tip': 'Tu entendras aussi 我打电话给你 : c’est juste aussi, mais 我给你打电话 est la forme la plus courante.'},
 items=items('''
q5_weixin | 微信 | Wei-xin | 1 4 | | WeChat
q5_haoma | 号码 | hao-ma | 4 3 | | Numéro
q5_fa | 发 | fa | 1 | | Envoyer
q5_xiaoxi | 消息 | xiao-xi | 1 0 | | Message
q5_yuyin | 语音 | yu-yin | 3 1 | | Message vocal
q5_shipin | 视频 | shi-pin | 4 2 | | Vidéo, appel vidéo
q5_jia | 加 | jia | 1 | | Ajouter (en contact)
q5_sao | 扫 | sao | 3 | | Scanner
q5_erweima | 二维码 | er-wei-ma | 4 2 3 | | QR code
q5_chongdian | 充电 | chong dian | 1 4 | | Recharger (la batterie)
q5_guanji | 关机 | guan ji | 1 1 | | Éteindre (le téléphone)
q5_xinhao | 信号 | xin-hao | 4 4 | | Réseau (le signal)
q5_liuliang | 流量 | liu-liang | 2 4 | | Données mobiles (internet)
q5_mima | 密码 | mi-ma | 4 3 | | Mot de passe, code
q5_zhuanzhang | 转账 | zhuan zhang | 3 4 | | Envoyer de l’argent (virement)
q5_hongbao | 红包 | hong-bao | 2 1 | | Enveloppe rouge (argent offert)
q5_s_jiaweixin | 加个微信吧 | jia ge Wei-xin ba | 1 0 1 4 0 | | On s’ajoute sur WeChat ? | Propose à une collègue chinoise : 加个微信吧！
q5_s_saoni | 我扫你 | wo sao ni | 3 3 3 | 2 2 3 | Je scanne ton code
q5_s_haomaduoshao | 你的电话号码是多少 | ni de dian-hua hao-ma shi duo-shao | 3 0 4 4 4 3 4 1 0 | | C’est quoi ton numéro ?
q5_s_geiwoda | 给我打电话 | gei wo da dian-hua | 3 3 3 4 4 | 2 2 3 4 4 | Appelle-moi
q5_s_faxiaoxi | 给我发消息 | gei wo fa xiao-xi | 3 3 1 1 0 | 2 3 1 1 0 | Envoie-moi un message
q5_s_meidianle | 我的手机没电了 | wo de shou-ji mei dian le | 3 0 3 1 2 4 0 | | Mon téléphone n’a plus de batterie
q5_s_tingbuqing | 听不清楚 | ting bu qing-chu | 1 0 1 0 | | Je n’entends pas bien
q5_s_meixinhao | 这儿没有信号 | zhe-r mei-you xin-hao | 4 0 2 3 4 4 | | Il n’y a pas de réseau ici
q5_s_yihuirzaida | 一会儿再打 | yi-hui-r zai da | 2 4 0 4 3 | | Je rappelle tout à l’heure
q5_s_shoudaole | 收到了 | shou dao le | 1 4 0 | | Bien reçu | Quand ton chef t’envoie une consigne sur WeChat, réponds : 收到了！
q5_s_fageyuyin | 发个语音 | fa ge yu-yin | 1 0 3 1 | | Envoie un vocal
q5_s_saomafukuan | 扫二维码付款 | sao er-wei-ma fu kuan | 3 4 2 3 4 3 | | Payer en scannant le QR code
'''),
 pairs=[pair(('号', 'hao', 4, 'numéro'), ('好', 'hao', 3, 'bien')), pair(('发', 'fa', 1, 'envoyer'), ('法', 'fa', 3, 'France (法国)'))],
 chars=chars('''
微 | wēi | petit, micro | 彳 | pas
信 | xìn | lettre, message | 亻 | personne
号 | hào | numéro | 口 | bouche
码 | mǎ | code | 石 | pierre
扫 | sǎo | balayer, scanner | 扌 | main
发 | fā | envoyer | 又 | main
包 | bāo | sac, emballer | 勹 | envelopper
'''),
 convs=[conv('wechat', 'On s’ajoute sur WeChat ?', '小陈', 'Collègue', 'Une collègue chinoise sympathique veut garder le contact avec toi.', {
  'a': node('{name}，我们加个微信吧！', '{name}, wǒmen jiā ge Wēixìn ba!', '{name}, on s’ajoute sur WeChat ?', [
     o('好啊，我扫你。', 'Hǎo a, wǒ sǎo nǐ.', 'Avec plaisir, je scanne ton code.', True, 'b'),
     o('我没有钱。', 'Wǒ méiyǒu qián.', 'Je n’ai pas d’argent.', fix='Elle ne parle pas d’argent : 加微信 = s’ajouter sur WeChat. Dis « 好啊，我扫你 ».')]),
  'b': node('这是我的二维码。', 'Zhè shì wǒ de èrwéimǎ.', 'Voilà mon QR code.', [
     o('好了，我加你了。', 'Hǎo le, wǒ jiā nǐ le.', 'C’est bon, je t’ai ajoutée.', True, 'c'),
     o('二维码多少钱？', 'Èrwéimǎ duōshao qián?', 'Il coûte combien, le QR code ?', fix='Le QR code est gratuit ! Scanne-le, puis dis « 我加你了 ».')]),
  'c': node('收到了！晚上我给你发消息。', 'Shōudào le! Wǎnshang wǒ gěi nǐ fā xiāoxi.', 'Bien reçu ! Ce soir, je t’envoie un message.', [
     o('好的，也可以给我打电话。', 'Hǎo de, yě kěyǐ gěi wǒ dǎ diànhuà.', 'D’accord, tu peux aussi m’appeler.', True, 'end'),
     o('好的，我发消息你。', 'Hǎo de, wǒ fā xiāoxi nǐ.', '(phrase mal construite)', fix='给 + la personne se met AVANT le verbe : « 我给你发消息 ».')]),
  'end': node('好，晚上见！', 'Hǎo, wǎnshang jiàn!', 'D’accord, à ce soir !', end=True)})],
 bonus=[{'h': '点赞', 'p': 'diǎn zàn', 'fr': 'Mettre un « j’aime »', 'note': 'Sur WeChat, quand une collègue publie une photo, tu peux 点赞 (cliquer sur le pouce).'}]))

# ---------------- Modules Métier (onglet Métier, branche travail) ----------------
# Champ en plus : module = icône, étape carrière qui débloque le module (0 Usine, 1 Promotion), fiche réflexe.
# Les phrases du bouton SOS (有人受伤了, 快叫救护车, 着火了, 别碰机器, 停电了, 救命) sont dans metier-securite ;
# 小心 (contenu de base) et 我不舒服 (quotidien-04) existent déjà ailleurs.

PACKS.append(dict(id='metier-securite', file='metier-01-securite.json', branch='travail', publish=False,
 title='Métier · Sécurité et accidents',
 desc='Réagir vite quand quelqu’un se blesse, se protéger de la colle et des solvants, sortir en cas de feu, raconter un accident au chef.',
 module={'icon': 'securite', 'stage': 0, 'fiche': {'title': 'Si quelqu’un se blesse', 'steps': [
  'Garde ton calme. Appuie sur l’arrêt d’urgence si tu sais où il est, mais ne touche pas aux pièces de la machine.',
  'Crie pour prévenir tout le monde : 「有人受伤了！」',
  'Appelle le chef d’équipe. Si c’est grave : 「快叫救护车！」',
  'Colle ou solvant sur la peau ou dans les yeux : rince longtemps à l’eau froide (au moins 15 minutes) : 「快用冷水冲」.',
  'Feu : crie 「着火了！」, sors par la sortie de secours et ne reviens jamais chercher tes affaires.',
  'Ensuite, raconte au chef ce que tu as vu : qui, où, quand. 「我看见了」']}},
 grammar={'title': '了 à la fin : « ça y est, c’est arrivé »',
  'explain': 'Un 了 (le) en fin de phrase annonce un changement : quelque chose vient d’arriver. C’est le 了 des alertes : 着火了 (le feu a pris), 停电了 (le courant est coupé), 有人受伤了 (quelqu’un s’est blessé). Pas besoin de verbe compliqué : la situation + 了.',
  'examples': [ex('着火了！', 'Zháohuǒ le!', 'Au feu ! (le feu a pris)'), ex('停电了。', 'Tíngdiàn le.', 'Il y a une coupure de courant.'), ex('她的手流血了。', 'Tā de shǒu liú xuè le.', 'Sa main saigne.'), ex('出事故了！', 'Chū shìgù le!', 'Il y a eu un accident !')],
  'tip': 'Pour interdire, mets 别 (bié) devant le verbe : 别碰机器！ (Ne touche pas la machine !). Et 小心！ veut dire « Attention ! ».'},
 items=items('''
m1_anquan | 安全 | an-quan | 1 2 | | Sécurité, sans danger
m1_weixian | 危险 | wei-xian | 1 3 | | Danger, dangereux
m1_shigu | 事故 | shi-gu | 4 4 | | Accident
m1_shangkou | 伤口 | shang-kou | 1 3 | | Plaie, blessure
m1_tangshang | 烫伤 | tang shang | 4 1 | | Brûlure (chaleur, colle chaude)
m1_youdu | 有毒 | you du | 3 2 | | Toxique
m1_shoutao | 手套 | shou-tao | 3 4 | | Gants | Avant de prendre la colle ou le solvant, vérifie tes gants et dis : 手套。
m1_kouzhao | 口罩 | kou-zhao | 3 4 | | Masque
m1_anquanxie | 安全鞋 | an-quan xie | 1 2 2 | | Chaussures de sécurité
m1_humujing | 护目镜 | hu-mu-jing | 4 4 4 | | Lunettes de protection
m1_miehuoqi | 灭火器 | mie-huo-qi | 4 3 4 | | Extincteur | Repère l’extincteur le plus proche de ton poste. Montre-le à une collègue : 灭火器在这儿。
m1_anquanchukou | 安全出口 | an-quan chu-kou | 1 2 1 3 | | Sortie de secours | Repère la sortie de secours de ton atelier et dis-le à voix haute : 安全出口。
m1_jijiuxiang | 急救箱 | ji-jiu xiang | 2 4 1 | | Trousse de premiers secours | Demande à ton chef d’équipe où est la trousse : 急救箱在哪儿？
m1_s_youren | 有人受伤了 | you ren shou shang le | 3 2 4 1 0 | | Quelqu’un est blessé !
m1_s_jiuhuche | 快叫救护车 | kuai jiao jiu-hu-che | 4 4 4 4 1 | | Vite, appelle une ambulance !
m1_s_zhaohuo | 着火了 | zhao-huo le | 2 3 0 | | Au feu !
m1_s_biepeng | 别碰机器 | bie peng ji-qi | 2 4 1 4 | | Ne touche pas la machine !
m1_s_tingdian | 停电了 | ting dian le | 2 4 0 | | Il y a une coupure de courant
m1_s_jiuming | 救命 | jiu ming | 4 4 | | Au secours !
m1_s_chushigu | 出事故了 | chu shi-gu le | 1 4 4 0 | | Il y a eu un accident
m1_s_liuxue | 她的手流血了 | ta de shou liu xue le | 1 0 3 2 4 0 | | Sa main saigne
m1_s_kuaichong | 快用冷水冲 | kuai yong leng shui chong | 4 4 3 3 1 | 4 4 2 3 1 | Vite, rince à l’eau froide
m1_s_daihao | 戴好手套 | dai hao shou-tao | 4 3 3 4 | 4 2 3 4 | Mets bien tes gants
m1_s_tongfeng | 开窗通风 | kai chuang tong feng | 1 1 1 1 | | Ouvre la fenêtre pour aérer | Quand l’odeur de colle est forte, propose : 开窗通风吧。
m1_s_weixian | 这儿很危险 | zhe-r hen wei-xian | 4 0 3 1 3 | | C’est dangereux ici
m1_s_chuqu | 大家快出去 | da-jia kuai chu-qu | 4 1 4 1 0 | | Tout le monde dehors, vite !
m1_s_kanjian | 我看见了 | wo kan-jian le | 3 4 4 0 | | Je l’ai vu (j’étais là)
m1_s_jiqi | 在三号机器 | zai san hao ji-qi | 4 1 4 1 4 | | À la machine numéro 3
''', st=0),
 pairs=[pair(('伤', 'shang', 1, 'blessure'), ('上', 'shang', 4, 'monter, sur')), pair(('火', 'huo', 3, 'feu'), ('货', 'huo', 4, 'marchandise'))],
 chars=chars('''
安 | ān | paix, sûr | 宀 | toit
险 | xiǎn | danger | 阝 | colline
伤 | shāng | blessure | 亻 | personne
火 | huǒ | feu | 火 | feu
救 | jiù | secourir | 攵 | frapper
护 | hù | protéger | 扌 | main
套 | tào | enveloppe, gant | 大 | grand
'''),
 convs=[conv('metier-securite-blessure', 'Une collègue se blesse', '组长', 'Chef d’équipe', 'Ta collègue Xiao Li vient de se blesser la main sur une machine. Tu cours prévenir le chef d’équipe.', {
  'a': node('{name}，怎么了？', '{name}, zěnme le?', '{name}, qu’est-ce qui se passe ?', [
     o('有人受伤了！', 'Yǒu rén shòu shāng le!', 'Quelqu’un est blessé !', True, 'b'),
     o('我不舒服。', 'Wǒ bù shūfu.', 'Je ne me sens pas bien.', fix='C’est ta collègue qui est blessée : crie « 有人受伤了！ ».')]),
  'b': node('谁受伤了？在哪儿？', 'Shéi shòu shāng le? Zài nǎr?', 'Qui est blessé ? Où ?', [
     o('小李，在三号机器。', 'Xiǎo Lǐ, zài sān hào jīqì.', 'Xiao Li, à la machine numéro 3.', True, 'c'),
     o('我看见了。', 'Wǒ kànjiàn le.', 'Je l’ai vu.', fix='Il demande qui et où : « 小李，在三号机器 ».')]),
  'c': node('她的手怎么样？', 'Tā de shǒu zěnmeyàng?', 'Comment va sa main ?', [
     o('她的手流血了，快叫救护车！', 'Tā de shǒu liú xuè le, kuài jiào jiùhùchē!', 'Sa main saigne, vite, appelle une ambulance !', True, 'd'),
     o('她的手很漂亮。', 'Tā de shǒu hěn piàoliang.', 'Sa main est très jolie.', fix='Ce n’est pas le moment ! Dis « 她的手流血了 » (sa main saigne).')]),
  'd': node('好，我马上打电话。机器关了吗？', 'Hǎo, wǒ mǎshàng dǎ diànhuà. Jīqì guān le ma?', 'D’accord, j’appelle tout de suite. La machine est arrêtée ?', [
     o('关了，没有人碰。', 'Guān le, méiyǒu rén pèng.', 'Elle est arrêtée, personne n’y touche.', True, 'end'),
     o('没关，我们还要做鞋。', 'Méi guān, wǒmen hái yào zuò xié.', 'Non, on doit encore faire des chaussures.', fix='La sécurité d’abord : on arrête la machine (arrêt d’urgence) et personne n’y touche. Puis réponds « 关了 ».')]),
  'end': node('谢谢你，{name}。你做得很好。', 'Xièxie nǐ, {name}. Nǐ zuò de hěn hǎo.', 'Merci, {name}. Tu as très bien réagi.', end=True)}),
  conv('metier-securite-feu', 'Ça sent la fumée !', '组长', 'Chef d’équipe', 'Tu sens une odeur de fumée près du stock de colle.', {
  'a': node('什么味道？', 'Shénme wèidao?', 'C’est quoi, cette odeur ?', [
     o('着火了！大家快出去！', 'Zháohuǒ le! Dàjiā kuài chūqu!', 'Au feu ! Tout le monde dehors, vite !', True, 'b'),
     o('我饿了。', 'Wǒ è le.', 'J’ai faim.', fix='Ça sent la fumée : crie « 着火了！ » pour prévenir tout le monde.')]),
  'b': node('灭火器在哪儿？', 'Mièhuǒqì zài nǎr?', 'Où est l’extincteur ?', [
     o('在安全出口旁边。', 'Zài ānquán chūkǒu pángbiān.', 'À côté de la sortie de secours.', True, 'c'),
     o('在我家。', 'Zài wǒ jiā.', 'Chez moi.', fix='Repère toujours l’extincteur de ton atelier. Ici : « 在安全出口旁边 ».')]),
  'c': node('火太大了！大家快出去！', 'Huǒ tài dà le! Dàjiā kuài chūqu!', 'Le feu est trop fort ! Tout le monde dehors !', [
     o('好，我们从安全出口出去。', 'Hǎo, wǒmen cóng ānquán chūkǒu chūqu.', 'D’accord, on sort par la sortie de secours.', True, 'end'),
     o('等一下，我回去拿手机。', 'Děng yíxià, wǒ huíqu ná shǒujī.', 'Attends, je retourne chercher mon téléphone.', fix='Ne retourne jamais chercher tes affaires ! Sors tout de suite par la sortie de secours.')]),
  'end': node('好，大家都安全了。', 'Hǎo, dàjiā dōu ānquán le.', 'Bien, tout le monde est en sécurité.', end=True)}, st=0)],
 bonus=[{'h': '安全第一', 'p': 'ānquán dì yī', 'fr': 'La sécurité d’abord', 'note': 'Phrase écrite sur les murs de beaucoup d’usines chinoises.'}]))

PACKS.append(dict(id='metier-pannes', file='metier-02-pannes.json', branch='travail', publish=False,
 title='Métier · Coupures et pannes',
 desc='Coupure de courant, machine en panne, groupe électrogène : sécuriser, prévenir, redémarrer et rattraper la production.',
 module={'icon': 'pannes', 'stage': 0, 'fiche': {'title': 'Coupure ou machine en panne', 'steps': [
  'Arrête la machine (bouton d’arrêt) et retire tes mains.',
  'Préviens le chef d’équipe : 「机器坏了」 ou 「停电了」.',
  'Ne répare jamais toi-même : va chercher le technicien. 「我去叫师傅」',
  'Si ça fume ou sent le brûlé : éloigne-toi et préviens tout de suite. 「冒烟了！」',
  'Quand le courant revient, on rallume une machine à la fois, après vérification. 「先检查一下」',
  'Note combien de paires manquent pour rattraper le retard calmement.']}},
 grammar={'title': '先… 再… : « d’abord…, ensuite… »',
  'explain': 'Pour donner l’ordre des gestes, mets 先 (xiān) devant la première action et 再 (zài) devant la suivante. Très utile en cas de panne, où l’ordre compte : d’abord sécuriser, ensuite réparer.',
  'examples': [ex('先关机器，再叫师傅。', 'Xiān guān jīqì, zài jiào shīfu.', 'D’abord éteins la machine, ensuite appelle le technicien.'), ex('先断电，再修。', 'Xiān duàn diàn, zài xiū.', 'D’abord on coupe le courant, ensuite on répare.'), ex('先检查一下，再开机。', 'Xiān jiǎnchá yíxià, zài kāi jī.', 'D’abord on vérifie, ensuite on rallume.'), ex('我先去看看。', 'Wǒ xiān qù kànkan.', 'Je vais d’abord voir.')],
  'tip': 'Tu entendras aussi 然后 (ránhòu, « puis ») : 先关机器，然后叫师傅.'},
 items=items('''
m2_guzhang | 故障 | gu-zhang | 4 4 | | Panne
m2_fadianji | 发电机 | fa-dian-ji | 1 4 1 | | Groupe électrogène
m2_chaiyou | 柴油 | chai-you | 2 2 | | Gazole
m2_kaiguan | 开关 | kai-guan | 1 1 | | Interrupteur, bouton marche/arrêt
m2_duandian | 断电 | duan dian | 4 4 | | Couper le courant
m2_xiu | 修 | xiu | 1 | | Réparer
m2_weixiugong | 维修工 | wei-xiu gong | 2 1 1 | | Technicien de maintenance
m2_huanlingjian | 换零件 | huan ling-jian | 4 2 4 | | Changer la pièce
m2_jindu | 进度 | jin-du | 4 4 | | Avancement (du travail)
m2_s_laidian | 来电了 | lai dian le | 2 4 0 | | Le courant est revenu
m2_s_xiuhao | 修好了 | xiu hao le | 1 3 0 | | C’est réparé
m2_s_maoyan | 冒烟了 | mao yan le | 4 1 0 | | Ça fume !
m2_s_qiazhu | 卡住了 | qia-zhu le | 3 4 0 | | C’est coincé
m2_s_louyou | 漏油了 | lou you le | 4 2 0 | | Il y a une fuite d’huile
m2_s_shengyin | 声音不对 | sheng-yin bu dui | 1 1 2 4 | | Le bruit n’est pas normal | Si ta machine fait un bruit bizarre, préviens ton chef d’équipe : 声音不对。
m2_s_xianguan | 先关机器 | xian guan ji-qi | 1 1 1 4 | | D’abord, éteins la machine
m2_s_xianduan | 先断电 | xian duan dian | 1 4 4 | | D’abord, coupe le courant
m2_s_jiaoshifu | 我去叫师傅 | wo qu jiao shi-fu | 3 4 4 1 0 | | Je vais chercher le technicien
m2_s_shenmeshihou | 什么时候来电 | shen-me shi-hou lai dian | 2 0 2 0 2 4 | | Le courant revient quand ?
m2_s_fadianji | 发电机开了吗 | fa-dian-ji kai le ma | 1 4 1 1 0 0 | | Le groupe électrogène est allumé ?
m2_s_meiyou | 没有油了 | mei-you you le | 2 3 2 0 | | Il n’y a plus de carburant
m2_s_chongxin | 重新开机 | chong-xin kai ji | 2 1 1 1 | | Redémarrer (la machine)
m2_s_jiancha | 先检查一下 | xian jian-cha yi-xia | 1 3 2 2 4 | | Vérifie d’abord | Avant de rallumer ta machine après une panne, dis : 先检查一下。
m2_s_youhuai | 机器又坏了 | ji-qi you huai le | 1 4 4 4 0 | | La machine est encore en panne
m2_s_deng | 灯不亮 | deng bu liang | 1 2 4 | | La lumière ne s’allume pas
m2_s_gangong | 今天要赶工 | jin-tian yao gan gong | 1 1 4 3 1 | | Aujourd’hui, il faut rattraper le retard
m2_s_danwu | 耽误了两个小时 | dan-wu le liang ge xiao-shi | 1 0 0 3 0 3 2 | | On a perdu deux heures
m2_s_anquanma | 安全吗 | an-quan ma | 1 2 0 | | C’est sans danger ?
''', st=0),
 pairs=[pair(('点', 'dian', 3, 'heure, point'), ('电', 'dian', 4, 'électricité')), pair(('油', 'you', 2, 'huile, carburant'), ('有', 'you', 3, 'avoir'))],
 chars=chars('''
修 | xiū | réparer | 亻 | personne
坏 | huài | cassé | 土 | terre
灯 | dēng | lampe | 火 | feu
油 | yóu | huile | 氵 | eau
断 | duàn | couper | 斤 | hache
换 | huàn | changer | 扌 | main
'''),
 convs=[conv('metier-pannes-coupure', 'Coupure en plein travail', '组长', 'Chef d’équipe', 'Milieu de l’après-midi : d’un coup, plus de lumière, les machines s’arrêtent.', {
  'a': node('停电了！大家别动。', 'Tíngdiàn le! Dàjiā bié dòng.', 'Coupure de courant ! Ne bougez pas.', [
     o('机器要先关吗？', 'Jīqì yào xiān guān ma?', 'Il faut d’abord éteindre les machines ?', True, 'b'),
     o('好，我下班了。', 'Hǎo, wǒ xiàbān le.', 'D’accord, je rentre chez moi.', fix='La journée n’est pas finie ! Demande plutôt s’il faut éteindre les machines : « 机器要先关吗？ »')]),
  'b': node('对，先关机器，再断电。', 'Duì, xiān guān jīqì, zài duàn diàn.', 'Oui : d’abord on éteint les machines, ensuite on coupe le courant.', [
     o('好，我先关机器。', 'Hǎo, wǒ xiān guān jīqì.', 'D’accord, j’éteins d’abord ma machine.', True, 'c'),
     o('我先开机器。', 'Wǒ xiān kāi jīqì.', 'J’allume d’abord ma machine.', fix='Non : 先关 (d’abord éteindre). Une machine restée allumée peut redémarrer d’un coup quand le courant revient.')]),
  'c': node('发电机开了吗？', 'Fādiànjī kāi le ma?', 'Le groupe électrogène est allumé ?', [
     o('没有，没有油了。', 'Méiyǒu, méiyǒu yóu le.', 'Non, il n’y a plus de carburant.', True, 'd'),
     o('开了，很好吃。', 'Kāi le, hěn hǎochī.', 'Il est allumé, c’est délicieux.', fix='好吃 = bon à manger ! Ici : « 没有，没有油了 » (il n’y a plus de carburant).')]),
  'd': node('我去买柴油。你去叫维修工。', 'Wǒ qù mǎi cháiyóu. Nǐ qù jiào wéixiūgōng.', 'Je vais acheter du gazole. Toi, va chercher le technicien.', [
     o('好，我去叫师傅。', 'Hǎo, wǒ qù jiào shīfu.', 'D’accord, je vais chercher le technicien.', True, 'e'),
     o('我不知道。', 'Wǒ bù zhīdào.', 'Je ne sais pas.', fix='Il te donne une mission : réponds « 好，我去叫师傅 ».')]),
  'e': node('来电了！我们耽误了两个小时，今天要赶工。', 'Lái diàn le! Wǒmen dānwu le liǎng ge xiǎoshí, jīntiān yào gǎn gōng.', 'Le courant est revenu ! On a perdu deux heures, il faut rattraper aujourd’hui.', [
     o('没问题。我们先检查一下机器。', 'Méi wèntí. Wǒmen xiān jiǎnchá yíxià jīqì.', 'Pas de problème. Vérifions d’abord les machines.', True, 'end'),
     o('我现在下班。', 'Wǒ xiànzài xiàbān.', 'Je pars maintenant.', fix='Il faut rattraper le retard. Montre que tu es prête : « 没问题 », et propose de vérifier d’abord les machines.')]),
  'end': node('好，安全第一！', 'Hǎo, ānquán dì yī!', 'Bien, la sécurité d’abord !', end=True)}, st=0)],
 bonus=[{'h': '马上就好', 'p': 'mǎshàng jiù hǎo', 'fr': 'Ce sera prêt dans un instant', 'note': 'Ce que dit souvent le technicien… même quand ça prend une heure !'}]))

PACKS.append(dict(id='metier-conflits', file='metier-03-conflits.json', branch='travail', publish=False,
 title='Métier · Calmer un conflit',
 desc='Calmer une dispute, régler un malentendu avec le chef, t’excuser, proposer une solution, demander l’aide d’une tierce personne.',
 module={'icon': 'conflits', 'stage': 0, 'fiche': {'title': 'Quand ça chauffe', 'steps': [
  'Respire. Parle doucement : crier fait monter la colère des deux côtés.',
  'Commence par calmer : 「别生气，有话好好说」.',
  'Si tu t’es trompée, dis-le simplement : 「对不起，我错了」.',
  'Si c’est un malentendu, explique sans accuser : 「这是误会，你听我解释」.',
  'Propose une solution : 「我有一个办法」.',
  'Si ça ne s’arrange pas, demande l’aide du chef ou d’un interprète : 「我们去找经理吧」.']}},
 grammar={'title': 'Verbe + 一下 : adoucir',
  'explain': 'Après un verbe, 一下 (yíxià) veut dire « un peu, un moment ». Ça rend la phrase plus douce, moins un ordre. Parfait pour calmer quelqu’un ou proposer de discuter.',
  'examples': [ex('冷静一下。', 'Lěngjìng yíxià.', 'Calme-toi un peu.'), ex('我们商量一下。', 'Wǒmen shāngliang yíxià.', 'Discutons-en un peu.'), ex('我解释一下。', 'Wǒ jiěshì yíxià.', 'Je t’explique (rapidement).'), ex('你等一下。', 'Nǐ děng yíxià.', 'Attends un instant.')],
  'tip': 'Sans 一下, 冷静！ sonne comme un ordre sec. Avec 一下, c’est une demande gentille.'},
 items=items('''
m3_chaojia | 吵架 | chao jia | 3 4 | | Se disputer
m3_shengqi | 生气 | sheng qi | 1 4 | | Être en colère, se fâcher
m3_wuhui | 误会 | wu-hui | 4 4 | | Malentendu
m3_daoqian | 道歉 | dao qian | 4 4 | | S’excuser
m3_lengjing | 冷静 | leng-jing | 3 4 | | Calme
m3_jieshi | 解释 | jie-shi | 3 4 | | Expliquer
m3_banfa | 办法 | ban-fa | 4 3 | | Solution, moyen
m3_shangliang | 商量 | shang-liang | 1 0 | | Discuter ensemble, se concerter
m3_jingli | 经理 | jing-li | 1 3 | | Directeur, manager
m3_s_biechao | 别吵了 | bie chao le | 2 3 0 | | Arrêtez de vous disputer
m3_s_lengjing | 冷静一下 | leng-jing yi-xia | 3 4 2 4 | | Calme-toi un peu
m3_s_bieshengqi | 别生气 | bie sheng qi | 2 1 4 | | Ne te fâche pas
m3_s_haohaoshuo | 有话好好说 | you hua hao-hao shuo | 3 4 3 3 1 | 3 4 2 3 1 | Parlons calmement | Si deux collègues se disputent près de toi, essaie : 别生气，有话好好说。
m3_s_wodecuo | 是我的错 | shi wo de cuo | 4 3 0 4 | | C’est ma faute
m3_s_wocuole | 我错了 | wo cuo le | 3 4 0 | | J’ai eu tort
m3_s_shiwuhui | 这是误会 | zhe shi wu-hui | 4 4 4 4 | | C’est un malentendu
m3_s_niwuhui | 你误会了 | ni wu-hui le | 3 4 4 0 | | Tu as mal compris
m3_s_yisi | 我不是这个意思 | wo bu shi zhe-ge yi-si | 3 2 4 4 0 4 0 | | Ce n’est pas ce que je voulais dire
m3_s_tingcuo | 我听错了 | wo ting cuo le | 3 1 4 0 | | J’ai mal entendu
m3_s_tingwo | 你听我解释 | ni ting wo jie-shi | 3 1 3 3 4 | 3 1 2 3 4 | Écoute-moi, je t’explique
m3_s_shangliang | 我们商量一下 | wo-men shang-liang yi-xia | 3 0 1 0 2 4 | | Discutons-en
m3_s_nibanfa | 你有什么办法 | ni you shen-me ban-fa | 3 3 2 0 4 3 | 2 3 2 0 4 3 | Tu as une solution ?
m3_s_wobanfa | 我有一个办法 | wo you yi ge ban-fa | 3 3 2 0 4 3 | 2 3 2 0 4 3 | J’ai une solution | Pendant un problème à l’atelier, propose une idée à ton chef d’équipe : 我有一个办法。
m3_s_zhaojingli | 我们去找经理吧 | wo-men qu zhao jing-li ba | 3 0 4 3 1 3 0 | | Allons voir le directeur
m3_s_bangwomen | 请你帮我们 | qing ni bang wo-men | 3 3 1 3 0 | 2 3 1 3 0 | Aide-nous, s’il te plaît
m3_s_fanyi | 我需要翻译 | wo xu-yao fan-yi | 3 1 4 1 4 | | J’ai besoin d’un interprète
m3_s_xiaci | 下次我会注意 | xia ci wo hui zhu-yi | 4 4 3 4 4 4 | | Je ferai attention la prochaine fois
m3_s_lijie | 谢谢你的理解 | xie-xie ni de li-jie | 4 0 3 0 3 3 | 4 0 3 0 2 3 | Merci de ta compréhension
''', st=0),
 pairs=[pair(('钱', 'qian', 2, 'argent'), ('歉', 'qian', 4, 'excuse')), pair(('起', 'qi', 3, 'se lever'), ('气', 'qi', 4, 'colère, air'))],
 chars=chars('''
吵 | chǎo | bruyant, se disputer | 口 | bouche
气 | qì | air, colère | 气 | souffle
误 | wù | erreur | 讠 | parole
歉 | qiàn | excuse | 欠 | bâiller
解 | jiě | défaire, expliquer | 角 | corne
办 | bàn | faire, régler | 力 | force
静 | jìng | calme | 青 | bleu-vert
'''),
 convs=[conv('metier-conflits-chef', 'La couleur n’est pas bonne', '组长', 'Chef d’équipe', 'Ton chef d’équipe arrive, fâché, avec une paire de chaussures à la main.', {
  'a': node('这些鞋的颜色不对！你怎么做的？', 'Zhèxiē xié de yánsè bú duì! Nǐ zěnme zuò de?', 'La couleur de ces chaussures n’est pas bonne ! Tu as fait comment ?', [
     o('对不起，这是误会。你听我解释。', 'Duìbuqǐ, zhè shì wùhuì. Nǐ tīng wǒ jiěshì.', 'Pardon, c’est un malentendu. Laisse-moi t’expliquer.', True, 'b'),
     o('不是我的错！', 'Bú shì wǒ de cuò!', 'Ce n’est pas ma faute !', fix='Te défendre en criant énerve le chef. Commence calmement : « 对不起，这是误会。你听我解释 ».')]),
  'b': node('好，你说。', 'Hǎo, nǐ shuō.', 'D’accord, vas-y.', [
     o('早上我听错了，以为是白色。', 'Zǎoshang wǒ tīng cuò le, yǐwéi shì báisè.', 'Ce matin j’ai mal entendu, j’ai cru que c’était blanc.', True, 'c'),
     o('你说得不清楚！', 'Nǐ shuō de bù qīngchu!', 'Tu ne parles pas clairement !', fix='Accuser le chef lui fait perdre la face (面子). Dis plutôt « 我听错了 » : tu restes polie, et lui aussi.')]),
  'c': node('那现在怎么办？', 'Nà xiànzài zěnme bàn?', 'Alors, on fait comment maintenant ?', [
     o('我有一个办法：今天加班，重新做。', 'Wǒ yǒu yí ge bànfǎ: jīntiān jiābān, chóngxīn zuò.', 'J’ai une solution : je fais des heures sup aujourd’hui et je refais.', True, 'd'),
     o('我不知道。', 'Wǒ bù zhīdào.', 'Je ne sais pas.', fix='Montre que tu veux régler le problème : « 我有一个办法… » et propose quelque chose.')]),
  'd': node('好吧。下次要注意。', 'Hǎo ba. Xià cì yào zhùyì.', 'Bon. La prochaine fois, fais attention.', [
     o('好的，下次我会注意。谢谢你的理解。', 'Hǎo de, xià cì wǒ huì zhùyì. Xièxie nǐ de lǐjiě.', 'D’accord, je ferai attention. Merci de ta compréhension.', True, 'end'),
     o('没有下次。', 'Méiyǒu xià cì.', 'Il n’y aura pas de prochaine fois.', fix='Ça sonne insolent. Termine en douceur : « 下次我会注意。谢谢你的理解 ».')]),
  'end': node('没关系，加油！', 'Méi guānxi, jiāyóu!', 'Ce n’est pas grave, courage !', end=True)}),
  conv('metier-conflits-place', 'C’est ma place !', '同事', 'Collègue', 'Une collègue arrive en colère : elle dit que tu as pris son poste.', {
  'a': node('这是我的位置！你走开！', 'Zhè shì wǒ de wèizhi! Nǐ zǒu kāi!', 'C’est ma place ! Va-t’en !', [
     o('别生气，有话好好说。', 'Bié shēngqì, yǒu huà hǎohǎo shuō.', 'Ne te fâche pas, parlons calmement.', True, 'b'),
     o('你走开！', 'Nǐ zǒu kāi!', 'Va-t’en, toi !', fix='Répondre pareil, ça empire. Calme d’abord : « 别生气，有话好好说 ».')]),
  'b': node('组长让我在这儿工作。', 'Zǔzhǎng ràng wǒ zài zhèr gōngzuò.', 'Le chef d’équipe m’a dit de travailler ici.', [
     o('可能是误会。我们去找组长吧。', 'Kěnéng shì wùhuì. Wǒmen qù zhǎo zǔzhǎng ba.', 'C’est peut-être un malentendu. Allons voir le chef d’équipe.', True, 'end'),
     o('我不管。', 'Wǒ bù guǎn.', 'Je m’en fiche.', fix='Proposer l’aide du chef règle le problème sans dispute : « 我们去找组长吧 ».')]),
  'end': node('好吧，我们去问问。', 'Hǎo ba, wǒmen qù wènwen.', 'D’accord, allons demander.', end=True)}, st=0)],
 bonus=[{'h': '和气生财', 'p': 'héqi shēng cái', 'fr': 'La bonne entente fait prospérer', 'note': 'Proverbe de commerçants : ne pas se fâcher, c’est bon pour les affaires.'}]))

PACKS.append(dict(id='metier-chef', file='metier-04-chef-chinois.json', branch='travail', publish=False,
 title='Métier · Comprendre son chef chinois',
 desc='La « face » (面子), dire non poliment, entendre les critiques indirectes, remercier, demander un congé.',
 module={'icon': 'chef', 'stage': 0, 'fiche': {'title': 'Avec ton chef chinois', 'steps': [
  'La « face » (面子) compte beaucoup : ne contredis jamais ton chef devant les autres. Si tu n’es pas d’accord, va le voir seul à seul.',
  'Un « non » direct est impoli. Dis plutôt 「恐怕不行」 ou 「我尽量」.',
  'Les critiques sont souvent douces : 「还可以」 ou 「有点问题」 veut dire qu’il faut corriger. Demande quoi, sans te vexer.',
  '「再看看」 ou 「我考虑一下」 veut souvent dire non : n’insiste pas trop.',
  'Pour un congé, demande à l’avance avec une raison courte : 「我想请一天假，家里有事」.',
  'Dis 您 (vous) à ton chef et remercie souvent : 「谢谢您的指导」.']}},
 grammar={'title': '有点 + adjectif : adoucir une critique',
  'explain': '有点 (yǒudiǎn, « un peu ») devant un adjectif rend une remarque négative plus douce. Les chefs chinois l’utilisent beaucoup : 有点慢 veut souvent dire « c’est trop lent ». Toi aussi, utilise-le pour dire non sans vexer.',
  'examples': [ex('这个可能有点难。', 'Zhège kěnéng yǒudiǎn nán.', 'Ça risque d’être un peu difficile. (= plutôt non)'), ex('你做得有点慢。', 'Nǐ zuò de yǒudiǎn màn.', 'Tu travailles un peu lentement.'), ex('颜色有点深。', 'Yánsè yǒudiǎn shēn.', 'La couleur est un peu foncée.'), ex('今天我有点累。', 'Jīntiān wǒ yǒudiǎn lèi.', 'Aujourd’hui je suis un peu fatiguée.')],
  'tip': '有点 sert pour ce qui ne va pas. Pour un compliment, dis 很 : 很好 (très bien), pas 有点好.'},
 items=items('''
m4_mianzi | 面子 | mian-zi | 4 0 | | La face (l’honneur, la réputation)
m4_geimianzi | 给面子 | gei mian-zi | 3 4 0 | | Ménager la face de quelqu’un
m4_diulian | 丢脸 | diu lian | 1 3 | | Perdre la face, avoir honte
m4_keqi | 客气 | ke-qi | 4 0 | | Poli, faire des manières
m4_lingdao | 领导 | ling-dao | 3 3 | 2 3 | Chef, supérieur
m4_qingjia | 请假 | qing jia | 3 4 | | Demander un congé
m4_bingjia | 病假 | bing jia | 4 4 | | Congé maladie
m4_pizhun | 批准 | pi-zhun | 1 3 | | Accorder, autoriser
m4_yijian | 意见 | yi-jian | 4 4 | | Avis, remarque
m4_s_kaolv | 我考虑一下 | wo kao-lv yi-xia | 3 3 4 2 4 | 2 3 4 2 4 | Je vais y réfléchir
m4_s_jinliang | 我尽量 | wo jin-liang | 3 3 4 | 2 3 4 | Je ferai de mon mieux
m4_s_kongpa | 恐怕不行 | kong-pa bu xing | 3 4 4 2 | | J’ai bien peur que non
m4_s_younan | 这个可能有点难 | zhe-ge ke-neng you-dian nan | 4 0 3 2 3 3 2 | 4 0 3 2 2 3 2 | Ça risque d’être un peu difficile
m4_s_haikeyi | 还可以 | hai ke-yi | 2 3 3 | 2 2 3 | Ça peut aller (= pas terrible)
m4_s_zaikankan | 再看看 | zai kan-kan | 4 4 0 | | On verra (= souvent non)
m4_s_youdianwenti | 有点问题 | you-dian wen-ti | 3 3 4 2 | 2 3 4 2 | Il y a un petit souci
m4_s_gaigai | 你再改改 | ni zai gai-gai | 3 4 3 0 | | Retouche encore un peu
m4_s_shuodedui | 您说得对 | nin shuo de dui | 2 1 0 4 | | Vous avez raison
m4_s_mingbai | 我明白您的意思 | wo ming-bai nin de yi-si | 3 2 0 2 0 4 0 | | Je comprends ce que vous voulez dire
m4_s_xielingdao | 谢谢领导 | xie-xie ling-dao | 4 0 3 3 | 4 0 2 3 | Merci, chef
m4_s_zhidao | 谢谢您的指导 | xie-xie nin de zhi-dao | 4 0 2 0 3 3 | 4 0 2 0 2 3 | Merci pour vos conseils | Après une explication de ton chef, remercie-le : 谢谢您的指导。
m4_s_taikeqi | 您太客气了 | nin tai ke-qi le | 2 4 4 0 0 | | Vous êtes trop aimable
m4_s_xianmang | 您先忙 | nin xian mang | 2 1 2 | | Je vous laisse travailler | Quand tu quittes le bureau de ton chef, dis : 您先忙。
m4_s_yitianjia | 我想请一天假 | wo xiang qing yi tian jia | 3 3 3 4 1 4 | 2 2 3 4 1 4 | Je voudrais un jour de congé
m4_s_jialiyoushi | 家里有事 | jia-li you shi | 1 0 3 4 | | J’ai une affaire de famille
m4_s_huilai | 我明天回来上班 | wo ming-tian hui-lai shang ban | 3 2 1 2 0 4 1 | | Je reviens travailler demain
''', st=0),
 pairs=[pair(('棉', 'mian', 2, 'coton'), ('面', 'mian', 4, 'face, visage')), pair(('家', 'jia', 1, 'maison, famille'), ('假', 'jia', 4, 'congé'))],
 chars=chars('''
面 | miàn | visage, face | 面 | visage
脸 | liǎn | visage | 月 | chair
客 | kè | invité | 宀 | toit
领 | lǐng | diriger | 页 | tête
导 | dǎo | guider | 寸 | pouce
假 | jià | congé | 亻 | personne
谢 | xiè | remercier | 讠 | parole
'''),
 convs=[conv('metier-chef-conge', 'Demander un jour de congé', '经理', 'Directeur', 'Ton frère se marie vendredi au village. Tu vas voir le directeur pour demander un jour de congé.', {
  'a': node('{name}，有什么事？', '{name}, yǒu shénme shì?', '{name}, qu’est-ce qu’il y a ?', [
     o('经理，不好意思，我想请一天假。', 'Jīnglǐ, bù hǎoyìsi, wǒ xiǎng qǐng yì tiān jià.', 'Monsieur le directeur, excusez-moi, je voudrais un jour de congé.', True, 'b'),
     o('我明天不来。', 'Wǒ míngtiān bù lái.', 'Demain, je ne viens pas.', fix='Trop direct : on ne prévient pas, on demande. Dis « 不好意思，我想请一天假 ».')]),
  'b': node('为什么？这个星期很忙。', 'Wèishénme? Zhège xīngqī hěn máng.', 'Pourquoi ? Cette semaine, on a beaucoup de travail.', [
     o('家里有事。今天我会多做一点。', 'Jiāli yǒu shì. Jīntiān wǒ huì duō zuò yìdiǎn.', 'Une affaire de famille. Aujourd’hui, j’en ferai un peu plus.', True, 'c'),
     o('这不是你的事。', 'Zhè bú shì nǐ de shì.', 'Ça ne te regarde pas.', fix='Ça le vexe et il perd la face. Donne une raison courte et polie : « 家里有事 ».')]),
  'c': node('好吧，我批准。那星期六你能来加班吗？', 'Hǎo ba, wǒ pīzhǔn. Nà xīngqīliù nǐ néng lái jiābān ma?', 'Bon, j’accepte. Et samedi, tu peux venir faire des heures sup ?', [
     o('星期六恐怕不行，不好意思。下次我一定来。', 'Xīngqīliù kǒngpà bù xíng, bù hǎoyìsi. Xià cì wǒ yídìng lái.', 'Samedi, j’ai bien peur que non, désolée. La prochaine fois, je viendrai sans faute.', True, 'd'),
     o('不要！', 'Bú yào!', 'Non !', fix='Un « non » sec fait perdre la face au chef. Dis « 恐怕不行 », excuse-toi et propose une autre fois.')]),
  'd': node('没关系。路上小心。', 'Méi guānxi. Lùshang xiǎoxīn.', 'Pas de souci. Fais attention sur la route.', [
     o('谢谢经理！您先忙。', 'Xièxie jīnglǐ! Nín xiān máng.', 'Merci, monsieur le directeur ! Je vous laisse travailler.', True, 'end'),
     o('我知道。', 'Wǒ zhīdào.', 'Je sais.', fix='Un peu sec. Remercie : « 谢谢经理！ » Ça entretient une bonne relation.')]),
  'end': node('不客气。好好休息。', 'Bú kèqi. Hǎohǎo xiūxi.', 'De rien. Repose-toi bien.', end=True)}, st=0)],
 bonus=[{'h': '入乡随俗', 'p': 'rù xiāng suí sú', 'fr': 'À Rome, fais comme les Romains', 'note': 'Mot à mot « entrer au village, suivre ses coutumes ». Tes chefs le vivent au Togo… et toi avec eux !'}]))

PACKS.append(dict(id='metier-equipe', file='metier-05-equipe.json', branch='travail', publish=False,
 title='Métier · Diriger une équipe',
 desc='Donner une consigne, faire le planning, gérer une absence, féliciter, recadrer sans vexer, organiser les heures sup.',
 module={'icon': 'equipe', 'stage': 1, 'fiche': {'title': 'Bien diriger ton équipe', 'steps': [
  'Le matin, donne les consignes clairement : qui fait quoi, et l’objectif du jour. 「今天的任务是这些」',
  'Vérifie qu’on t’a comprise et dis que tu es là : 「有问题就问我」.',
  'Félicite devant tout le monde : 「做得很好！」',
  'Recadre en privé, calmement, sans humilier : 「下次注意就好」.',
  'Pour les heures sup, préviens tôt et demande qui peut : 「谁能加班？」',
  'Note les absences et préviens ton chef tout de suite.']}},
 grammar={'title': '让 + personne + verbe : faire faire',
  'explain': 'Pour dire « je fais faire quelque chose à quelqu’un » ou « on m’a dit de… », mets 让 (ràng) + la personne + l’action. Très utile quand tu organises le travail.',
  'examples': [ex('让他明天上夜班。', 'Ràng tā míngtiān shàng yèbān.', 'Mets-le de nuit demain.'), ex('我让小刘负责这条线。', 'Wǒ ràng Xiǎo Liú fùzé zhè tiáo xiàn.', 'Je confie cette ligne à Xiao Liu.'), ex('经理让我们加班。', 'Jīnglǐ ràng wǒmen jiābān.', 'Le directeur nous demande de faire des heures sup.'), ex('让我想一想。', 'Ràng wǒ xiǎng yi xiǎng.', 'Laisse-moi réfléchir.')],
  'tip': '让 sert aussi à dire « laisse-moi » : 让我来 (laisse-moi faire).'},
 items=items('''
m5_renwu | 任务 | ren-wu | 4 4 | | Tâche, mission
m5_anpai | 安排 | an-pai | 1 2 | | Organiser, organisation
m5_paiban | 排班 | pai ban | 2 1 | | Planning des équipes
m5_baiban | 白班 | bai ban | 2 1 | | Équipe de jour
m5_yeban | 夜班 | ye ban | 4 1 | | Équipe de nuit
m5_chidao | 迟到 | chi dao | 2 4 | | Être en retard
m5_biaoyang | 表扬 | biao-yang | 3 2 | | Féliciter
m5_mubiao | 目标 | mu-biao | 4 1 | | Objectif
m5_wancheng | 完成 | wan-cheng | 2 2 | | Terminer, atteindre
m5_peihe | 配合 | pei-he | 4 2 | | Coopérer, travailler ensemble
m5_kaihui | 开会 | kai hui | 1 4 | | Faire une réunion
m5_s_renwu | 今天的任务是这些 | jin-tian de ren-wu shi zhe-xie | 1 1 0 4 4 4 4 1 | | Voici les tâches du jour
m5_s_fuze | 你负责这条线 | ni fu-ze zhe tiao xian | 3 4 2 4 2 4 | | Tu t’occupes de cette ligne
m5_s_xianzuo | 先做这个 | xian zuo zhe-ge | 1 4 4 0 | | Fais celui-ci d’abord
m5_s_yeban | 让他明天上夜班 | rang ta ming-tian shang ye ban | 4 1 2 1 4 4 1 | | Mets-le de nuit demain
m5_s_sheimeilai | 谁没来 | shei mei lai | 2 2 2 | | Qui est absent ?
m5_s_qingjia | 他今天请假了 | ta jin-tian qing jia le | 1 1 1 3 4 0 | | Il est en congé aujourd’hui
m5_s_henhao | 做得很好 | zuo de hen hao | 4 0 3 3 | 4 0 2 3 | C’est très bien fait | Quand un collègue fait du bon travail, dis-le-lui : 做得很好！
m5_s_xinku | 你们辛苦了 | ni-men xin-ku le | 3 0 1 3 0 | | Merci pour votre travail
m5_s_gaiyixia | 这儿要改一下 | zhe-r yao gai yi-xia | 4 0 4 3 2 4 | | Ici, il faut corriger un peu
m5_s_zhuyi | 下次注意就好 | xia ci zhu-yi jiu hao | 4 4 4 4 4 3 | | Fais attention la prochaine fois, c’est tout
m5_s_biechidao | 别再迟到了 | bie zai chi dao le | 2 4 2 4 0 | | Ne sois plus en retard
m5_s_jiaban | 今晚要加班 | jin-wan yao jia ban | 1 3 4 1 1 | | Ce soir, on fait des heures sup
m5_s_liangxiaoshi | 加班两个小时 | jia ban liang ge xiao-shi | 1 1 3 0 3 2 | | Deux heures supplémentaires
m5_s_sheineng | 谁能加班 | shei neng jia ban | 2 2 1 1 | | Qui peut faire des heures sup ?
m5_s_mubiao | 我们一起完成目标 | wo-men yi-qi wan-cheng mu-biao | 3 0 4 3 2 2 4 1 | | Atteignons l’objectif ensemble
m5_s_wenwo | 有问题就问我 | you wen-ti jiu wen wo | 3 4 2 4 4 3 | | Si tu as un problème, demande-moi
m5_s_peihe | 谢谢大家的配合 | xie-xie da-jia de pei-he | 4 0 4 1 0 4 2 | | Merci à tous pour votre coopération
''', st=1),
 pairs=[pair(('班', 'ban', 1, 'équipe (de travail)'), ('半', 'ban', 4, 'moitié')), pair(('也', 'ye', 3, 'aussi'), ('夜', 'ye', 4, 'nuit'))],
 chars=chars('''
班 | bān | équipe, poste | 王 | roi (jade)
任 | rèn | charge | 亻 | personne
务 | wù | tâche | 力 | force
排 | pái | ranger | 扌 | main
夜 | yè | nuit | 夕 | soir
迟 | chí | en retard | 辶 | marcher
标 | biāo | marque, but | 木 | arbre
'''),
 convs=[conv('metier-equipe-matin', 'Le briefing du matin', '小刘', 'Ouvrier de ton équipe', 'Tu es maintenant cheffe d’équipe. 7 h : Xiao Liu arrive en retard pendant que tu donnes les consignes.', {
  'a': node('{name}姐，对不起，我迟到了。', '{name} jiě, duìbuqǐ, wǒ chídào le.', '{name}, pardon, je suis en retard.', [
     o('没事，下次注意就好。今天你负责这条线。', 'Méi shì, xià cì zhùyì jiù hǎo. Jīntiān nǐ fùzé zhè tiáo xiàn.', 'Ce n’est rien, fais attention la prochaine fois. Aujourd’hui, tu t’occupes de cette ligne.', True, 'b'),
     o('你又迟到了！你太差了！', 'Nǐ yòu chídào le! Nǐ tài chà le!', 'Encore en retard ! Tu es vraiment nul !', fix='Le gronder devant tout le monde lui fait perdre la face. Reste ferme mais calme : « 下次注意就好 ».')]),
  'b': node('好的。今天要做多少双？', 'Hǎo de. Jīntiān yào zuò duōshao shuāng?', 'D’accord. On doit faire combien de paires aujourd’hui ?', [
     o('今天的目标是五百双。', 'Jīntiān de mùbiāo shì wǔbǎi shuāng.', 'L’objectif du jour, c’est cinq cents paires.', True, 'c'),
     o('五百块。', 'Wǔbǎi kuài.', 'Cinq cents francs.', fix='块 = de l’argent. Pour des chaussures, on compte en paires : « 五百双 ».')]),
  'c': node('小王今天没来。', 'Xiǎo Wáng jīntiān méi lái.', 'Xiao Wang n’est pas venu aujourd’hui.', [
     o('他今天请假了。我们一起完成目标。', 'Tā jīntiān qǐngjià le. Wǒmen yìqǐ wánchéng mùbiāo.', 'Il est en congé aujourd’hui. On atteint l’objectif ensemble.', True, 'd'),
     o('那我们不做了。', 'Nà wǒmen bú zuò le.', 'Alors on arrête.', fix='Une absence, ça s’organise ! Rassure l’équipe : « 我们一起完成目标 ».')]),
  'd': node('做完了！五百双。', 'Zuò wán le! Wǔbǎi shuāng.', 'Fini ! Cinq cents paires.', [
     o('做得很好！你们辛苦了。', 'Zuò de hěn hǎo! Nǐmen xīnkǔ le.', 'Très bien fait ! Merci pour votre travail.', True, 'end'),
     o('才五百双？', 'Cái wǔbǎi shuāng?', 'Seulement cinq cents ?', fix='Ils ont atteint l’objectif : félicite-les ! « 做得很好！ » Une équipe remerciée travaille mieux.')]),
  'end': node('谢谢{name}姐！明天见！', 'Xièxie {name} jiě! Míngtiān jiàn!', 'Merci, {name} ! À demain !', end=True)}, st=1)],
 bonus=[{'h': '众人拾柴火焰高', 'p': 'zhòng rén shí chái huǒyàn gāo', 'fr': 'L’union fait la force', 'note': 'Mot à mot « quand tout le monde ramasse du bois, la flamme monte haut ».'}]))

PACKS.append(dict(id='metier-chiffres', file='metier-06-chiffres.json', branch='travail', publish=False,
 title='Métier · Les chiffres du travail',
 desc='Heures, primes, fiche de paie, stock, factures : les grands nombres avec 万 et les pourcentages.',
 module={'icon': 'chiffres', 'stage': 1, 'fiche': {'title': 'Vérifier ta fiche de paie', 'steps': [
  'Chaque jour, note tes heures et tes heures sup dans un carnet.',
  'Le jour de paie, compare avec ta fiche (工资单) : heures, 加班费, 奖金.',
  'Si un chiffre ne correspond pas, reste calme : 「对不上，我算一下」.',
  'Pour une retenue, demande poliment pourquoi : 「为什么扣钱？」',
  'Garde tes fiches de paie dans un endroit sûr.']}},
 grammar={'title': '万 et 百分之 : grands nombres et pourcentages',
  'explain': 'En chinois, on compte les grands nombres par paquets de 10 000 : 一万 (yíwàn). Donc 50 000 = 五万 (5 × 10 000), et 100 000 = 十万. Pour les pourcentages, on dit d’abord « cent parts », puis le nombre : 百分之十 = 10 %.',
  'examples': [ex('一万双', 'yíwàn shuāng', '10 000 paires'), ex('两万五千', 'liǎngwàn wǔqiān', '25 000'), ex('一百万', 'yìbǎi wàn', '1 000 000 (un million)'), ex('百分之二十', 'bǎi fēn zhī èrshí', '20 %')],
  'tip': 'Pour lire un grand nombre, sépare-le par 4 chiffres depuis la droite : 2|3000 = 两万三千.'},
 items=items('''
m6_wan | 万 | wan | 4 | | Dix mille (10 000)
m6_yiwan | 一万 | yi-wan | 2 4 | | Dix mille (10 000)
m6_shiwan | 十万 | shi-wan | 2 4 | | Cent mille (100 000)
m6_liangwanwu | 两万五 | liang-wan-wu | 3 4 3 | | Vingt-cinq mille (25 000)
m6_yiban | 一半 | yi-ban | 2 4 | | La moitié
m6_baifenzhishi | 百分之十 | bai-fen-zhi shi | 3 1 1 2 | | Dix pour cent (10 %)
m6_baifenzhiwushi | 百分之五十 | bai-fen-zhi wu-shi | 3 1 1 3 2 | | Cinquante pour cent (50 %)
m6_yidianwu | 一点五 | yi dian wu | 1 3 3 | 1 2 3 | Un virgule cinq (1,5)
m6_jiangjin | 奖金 | jiang-jin | 3 1 | | Prime
m6_gongzidan | 工资单 | gong-zi dan | 1 1 1 | | Fiche de paie
m6_dixin | 底薪 | di-xin | 3 1 | | Salaire de base
m6_jiabanfei | 加班费 | jia-ban fei | 1 1 4 | | Paiement des heures sup
m6_kouqian | 扣钱 | kou qian | 4 2 | | Faire une retenue (sur le salaire)
m6_kucun | 库存 | ku-cun | 4 2 | | Stock
m6_fapiao | 发票 | fa-piao | 1 4 | | Facture
m6_gongshi | 工时 | gong-shi | 1 2 | | Heures de travail
m6_jianshao | 减少 | jian-shao | 3 3 | 2 3 | Diminuer
m6_s_zengjia | 增加了百分之十 | zeng-jia le bai-fen-zhi shi | 1 1 0 3 1 1 2 | | Ça a augmenté de 10 %
m6_s_ershi | 这个月加班二十个小时 | zhe-ge yue jia ban er-shi ge xiao-shi | 4 0 4 1 1 4 2 0 3 2 | | Ce mois-ci, vingt heures sup | À la fin du mois, compte tes heures sup et dis-le en chinois : 这个月加班…个小时。
m6_s_jiangjin | 奖金有多少 | jiang-jin you duo-shao | 3 1 3 1 0 | | La prime, c’est combien ?
m6_s_kouqian | 为什么扣钱 | wei-shen-me kou qian | 4 2 0 4 2 | | Pourquoi cette retenue ?
m6_s_gongzi | 工资什么时候发 | gong-zi shen-me shi-hou fa | 1 1 2 0 2 0 1 | | Le salaire est versé quand ?
m6_s_kucun | 库存还有多少 | ku-cun hai you duo-shao | 4 2 2 3 1 0 | | Il reste combien en stock ? | Au magasin, demande combien de colle il reste : 库存还有多少？
m6_s_yigong | 一共两万三千双 | yi-gong liang-wan san-qian shuang | 2 4 3 4 1 1 1 | | Au total, 23 000 paires
m6_s_kaifapiao | 请开发票 | qing kai fa-piao | 3 1 1 4 | | Faites une facture, s’il vous plaît
m6_s_fapiaohao | 发票号码 | fa-piao hao-ma | 1 4 4 3 | | Numéro de facture
m6_s_suanyixia | 我算一下 | wo suan yi-xia | 3 4 2 4 | | Je fais le calcul
m6_s_duibushang | 对不上 | dui bu shang | 4 0 4 | | Ça ne correspond pas (les comptes)
''', st=1),
 pairs=[pair(('晚', 'wan', 3, 'soir'), ('万', 'wan', 4, 'dix mille')), pair(('千', 'qian', 1, 'mille'), ('钱', 'qian', 2, 'argent'))],
 chars=chars('''
万 | wàn | dix mille | 一 | un
奖 | jiǎng | récompense | 大 | grand
资 | zī | ressources | 贝 | coquillage (argent)
扣 | kòu | retenir | 扌 | main
库 | kù | entrepôt | 广 | abri
票 | piào | ticket, billet | 示 | autel
费 | fèi | frais | 贝 | coquillage (argent)
算 | suàn | calculer | 竹 | bambou
'''),
 convs=[conv('metier-chiffres-paie', 'Le jour de paie', '会计', 'Comptable', 'C’est le jour de paie. Tu vérifies ta fiche avec la comptable.', {
  'a': node('{name}，这是你的工资单。', '{name}, zhè shì nǐ de gōngzīdān.', '{name}, voici ta fiche de paie.', [
     o('谢谢。我这个月加班二十个小时。', 'Xièxie. Wǒ zhège yuè jiābān èrshí ge xiǎoshí.', 'Merci. Ce mois-ci, j’ai fait vingt heures sup.', True, 'b'),
     o('我不要。', 'Wǒ bú yào.', 'Je n’en veux pas.', fix='Prends-la et vérifie tes heures : « 我这个月加班二十个小时 ».')]),
  'b': node('对，加班费在这儿。', 'Duì, jiābānfèi zài zhèr.', 'Oui, le paiement des heures sup est ici.', [
     o('奖金有多少？', 'Jiǎngjīn yǒu duōshao?', 'La prime, c’est combien ?', True, 'c'),
     o('请开发票。', 'Qǐng kāi fāpiào.', 'Faites une facture, s’il vous plaît.', fix='Pas de facture pour un salaire ! Pour la prime, demande : « 奖金有多少？ »')]),
  'c': node('奖金是一万。', 'Jiǎngjīn shì yíwàn.', 'La prime est de dix mille.', [
     o('好的。这儿为什么扣钱？', 'Hǎo de. Zhèr wèishénme kòu qián?', 'D’accord. Pourquoi il y a une retenue ici ?', True, 'd'),
     o('一万是一千吗？', 'Yíwàn shì yìqiān ma?', 'Dix mille, c’est mille ?', fix='一万 = 10 000 (dix mille). 一千 = 1 000.')]),
  'd': node('你请了一天假。', 'Nǐ qǐng le yì tiān jià.', 'Tu as pris un jour de congé.', [
     o('明白了。我算一下……对，没问题。', 'Míngbai le. Wǒ suàn yíxià… duì, méi wèntí.', 'Je comprends. Je fais le calcul… oui, c’est bon.', True, 'end'),
     o('我没请假！你错了！', 'Wǒ méi qǐngjià! Nǐ cuò le!', 'Je n’ai pas pris de congé ! Tu te trompes !', fix='Avant d’accuser, vérifie calmement : « 我算一下 ». Si ça ne correspond pas, dis poliment « 对不上 ».')]),
  'end': node('好，有问题再来找我。', 'Hǎo, yǒu wèntí zài lái zhǎo wǒ.', 'Bien, si tu as un souci, reviens me voir.', end=True)}, st=1)],
 bonus=[{'h': '一分钱一分货', 'p': 'yì fēn qián yì fēn huò', 'fr': 'On en a pour son argent', 'note': 'Mot à mot « un centime, une part de marchandise » : la qualité a un prix.'}]))

# ---------------- écriture ----------------
HSK1 = '''爱 八 爸爸 杯子 北京 本 不 不客气 菜 茶 吃 出租车 打电话 大 的 点 电脑 电视 电影 东西 都 读 对不起 多 多少 儿子 二 饭店 飞机 分钟 高兴 个 工作 狗 汉语 好 号 喝 和 很 后面 回 会 几 家 叫 今天 九 开 看 看见 块 来 老师 了 冷 里 六 吗 妈妈 买 猫 没关系 没有 米饭 名字 明天 哪 哪儿 那 呢 能 你 年 女儿 朋友 漂亮 苹果 七 前面 钱 请 去 热 人 认识 三 商店 上 上午 少 谁 什么 十 时候 是 书 水 水果 睡觉 说 四 岁 他 她 太 天气 听 同学 喂 我 我们 五 喜欢 下 下午 下雨 先生 现在 想 小 小姐 些 写 谢谢 星期 学生 学习 学校 一 一点儿 衣服 医生 医院 椅子 有 月 在 再见 怎么 怎么样 这 中国 中午 住 桌子 字 昨天 坐 做'''.split()

# Mots nouveaux du HSK 2 (ancien format, 150 mots ; 虽然…但是 et 因为…所以 comptés en deux).
HSK2 = '''吧 白 百 帮助 报纸 比 别 宾馆 长 唱歌 出 穿 船 次 从 错 打篮球 大家 到 得 等 弟弟 第一 懂 对 房间 非常 服务员 高 告诉 哥哥 给 公共汽车 公斤 公司 贵 过 还 孩子 好吃 黑 红 欢迎 回答 机场 鸡蛋 件 教室 姐姐 介绍 进 近 就 觉得 咖啡 开始 考试 可能 可以 课 快 快乐 累 离 两 零 路 旅游 卖 慢 忙 每 妹妹 门 面条 男 您 牛奶 女 旁边 跑步 便宜 票 妻子 起床 千 铅笔 晴 去年 让 日 上班 身体 生病 生日 时间 事情 手表 手机 说话 送 虽然 但是 它 踢足球 题 跳舞 外 完 玩 晚上 往 为什么 问 问题 西瓜 希望 洗 小时 笑 新 姓 休息 雪 颜色 眼睛 羊肉 药 要 也 一下 一起 已经 意思 因为 所以 阴 游泳 右边 鱼 远 运动 再 早上 丈夫 找 着 真 正在 知道 准备 走 最 左边 号 元'''.split()
# Déjà enseignés ailleurs : dans le contenu de base de index.html, ou dans un mot plus long (男人, 女人, 生日).
HSK2_AILLEURS = ('公司', '机场', '休息', '上班', '男', '女', '日')

# Mots nouveaux du HSK 3 (ancien format, liste de 300 mots ; 不但…而且 compté en deux).
HSK3 = '''阿姨 啊 矮 爱好 安静 把 班 搬 办法 办公室 半 帮忙 包 饱 北方 被 鼻子 比较 比赛 笔记本 必须 变化 别人 冰箱 不但 而且 菜单 参加 草 层 差 超市 衬衫 成绩 城市 迟到 出现 除了 厨房 春
词语 聪明 打扫 打算 带 担心 蛋糕 当然 地 灯 地方 地铁 地图 电梯 电子邮件 东 冬 动物 短 段 锻炼 多么 饿 耳朵 发 发烧 发现 方便 放 放心 分 复习 附近 干净 敢 感冒 刚才 跟 根据 更 公园
故事 刮风 关 关系 关心 关于 国家 果汁 过去 还是 害怕 河 黑板 护照 花 画 坏 还 环境 换 黄河 会议 或者 几乎 机会 极 记得 季节 检查 简单 见面 健康 讲 教 角 脚 接 街道 节目 节日 结婚
结束 解决 借 经常 经过 经理 久 旧 句子 决定 可爱 渴 刻 客人 空调 口 哭 裤子 筷子 蓝 老 离开 礼物 历史 脸 练习 辆 聊天 了解 邻居 留学 楼 绿 马 马上 满意 帽子 米 面包 明白 拿 奶奶
南 难 难过 年级 年轻 鸟 努力 爬山 盘子 胖 皮鞋 啤酒 瓶子 其实 其他 奇怪 骑 起飞 起来 清楚 请假 秋 裙子 然后 热情 认为 认真 容易 如果 伞 上网 生气 声音 世界 试 瘦 叔叔 舒服 树 数学
刷牙 双 水平 司机 太阳 特别 疼 提高 体育 甜 条 同事 同意 头发 突然 图书馆 腿 完成 碗 万 忘记 为 为了 位 文化 西 习惯 洗手间 洗澡 夏 先 相信 香蕉 向 像 小心 校长 新闻 新鲜 信 行李箱
兴趣 熊猫 需要 选择 要求 爷爷 一般 一边 一定 一共 一会儿 一样 一直 以前 以后 以为 音乐 银行 饮料 应该 影响 用 游戏 有名 又 遇到 愿意 越 月亮 云 站 张 长 着急 照顾 照片 照相机 只 中间
终于 种 重要 周末 主要 祝 注意 字典 自己 自行车 总是 最近 最后 作业 作用 才 眼镜'''.split()
# Déjà enseignés avant le parcours HSK 3 (HSK 1–2, Vie quotidienne, Métier, contenu de base).
HSK3_AILLEURS = ('办法', '饱', '菜单', '迟到', '饿', '发', '发烧', '感冒', '护照', '检查', '脚', '经理', '渴', '筷子', '面包', '请假',
                 '生气', '舒服', '双', '司机', '疼', '甜', '同事', '完成', '碗', '万', '香蕉', '小心', '站', '张', '自行车')
# Mot HSK 3 enseigné dans un mot plus long, pour la bonne lecture ou pour la voix (还 huán, 长 zhǎng, 只 zhǐ…).
HSK3_DANS = {'还': '还钱', '长': '长大', '只': '只有', '种': '这种', '花': '花钱', '教': '教书', '地': '一步步地'}

if __name__ == '__main__':
    # Version dépôt : régénère les chapitres sans jamais toucher à packs/packs.json.
    # Un chapitre déjà publié est réécrit dans packs/ (pense à augmenter "v" dans packs.json),
    # un chapitre non publié est écrit dans a-publier/.
    published = {p['id'] for p in json.load(open(os.path.join(OUT_PUB, 'packs.json'), encoding='utf-8'))['packs']}
    covered = set()
    for p in PACKS:
        data = {k: v for k, v in p.items() if k not in ('file', 'publish', 'id')}
        for it in p['items']:
            han = len(re.findall(r'[\u3400-\u9fff]', it['h'])); syl = len(re.split(r'[ -]', it['p']))
            assert han == syl == len(it['t']) and len(it.get('s', it['t'])) == syl, it['id']
            covered.add(it['h'])
        dest = OUT_PUB if p['id'] in published else OUT_QUEUE
        json.dump(data, open(os.path.join(dest, p['file']), 'w'), ensure_ascii=False, indent=1)
        print(('publié   ' if dest == OUT_PUB else 'en file  ') + p['file'])
    print('Mots HSK 1 non couverts :', [w for w in HSK1 if w not in covered and w not in ('谢谢', '对不起')])
    print('Mots HSK 2 non couverts :', [w for w in HSK2 if w not in covered and w not in HSK2_AILLEURS])
    print('Mots HSK 3 non couverts :', [w for w in HSK3 if w not in covered and w not in HSK3_AILLEURS and HSK3_DANS.get(w) not in covered])
