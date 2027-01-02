# Makes ../index.html and ../nl/index.html from page.html. The words come from the app's free pack (the app's folder sits next to this one).
# Run: python3 make.py   (in this folder)
import json,base64,re,random,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W='../../30-Seconds/Packages/ThirtySecondsKit/Sources/WordKit/Resources/Words/'
b64=lambda f,m:'data:%s;base64,%s'%(m,base64.b64encode(open(f,'rb').read()).decode())
CHECK='<svg viewBox="0 0 26 22" aria-hidden="true"><path d="M3 12l7 7L23 3" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
digits=[l.rstrip('\n').split('\t')[3] for l in open('digits.tsv')]
OUT={'nl':'Babysit Barbie Batman Bluetooth Bovenbuur Deelscooter Efteling Kuifje Marktplaats Minecraft Netflix Pikachu Sesamstraat Shrek Superman Tikkie Vaccin Spam Octopus Napoleon Rembrandt Frankenstein Buitenspel Eikel',
     'en':'Adele|Batman|Bitcoin|Disneyland|Madonna|Minecraft|Nutella|Starbucks|Superman|Tetris|Wikipedia|Zoom call|Frisbee|Vaccine|Spam|Titanic|Home run|Drooling|Cheating|Impatient|Good morning|Cricket bat|Barbie|Beethoven|Beyoncé|Bluetooth|Ferrari|Frozen|Godzilla|Scrabble|Mozart|App|Screaming fan|Clay|Old-fashioned'}
def words(l):
    random.seed(41); w=[x for x in json.load(open(W+l+'/general.json')) if len(x)<=14 and not any(c.isupper() for c in x[1:]) and not any(c.isdigit() for c in x)]
    s=sorted(random.sample(w,420)); bad=set(re.split(r'\|',OUT[l]) if '|' in OUT[l] else OUT[l].split())
    random.seed(7); return sorted(random.sample([x for x in s if x not in bad],250))
STORE='https://apps.apple.com/app/id1547869005'
P={
'en':dict(path='',up='',otherhref='nl/',otherlang='nl',other='Nederlands',file='index.html',shots=['en-US',('2','Two to four teams play on one phone'),('4','The winner gets a cup'),('3','Taboo: five words you can\u2019t say')],
 title='Random words with a 30-second timer: describe 5 words',desc='Five random words and a 30-second clock, free and without an account. Describe the words, your team guesses. For game night, family and class.',
 h1='Describe 5\u00a0words in 30\u00a0seconds',sub='Five random words and a clock, free.',start='Start the clock',mute='Turn sound off',gamelabel='Five random words and a clock',get='Get the app',
 sample=['Wheelbarrow','Treehouse','Jet lag','Penguin','Magic wand'],hint='An example. Start gives you five new words.',
 texts=dict(tap='Tap a word when your team says it',stop='Stop',time='Time! # of 5 guessed',all='All guessed!',next='Write down the points and pass the phone to the next team.',fix='Wrong word? Tap it to correct it',again='Start the next turn',mute='Turn sound off',unmute='Turn sound on'),
 howh='How to play',steps=[('Make teams','Two or more teams, with at least two players each.'),('Describe','One player looks at the words and describes them. Any order is fine.'),('Guess','The team calls out answers. Tap each word they get.'),('Count','Every guessed word is a point. Then the next team plays. First to 30 wins.')],
 yesh='You can',yes=['describe what it is, does or looks like','give an example or the opposite','skip a word and come back to it'],noh='You can\u2019t',no=['say the word, or a part of it','spell it, or translate it','say what it rhymes with or sounds like'],
 apph='Playing all night? Let the app keep score',app='In the 30 Seconds app you play with two to four teams on one phone. It counts the points, has about 1,100 free words, and also plays Taboo with forbidden words.',price='Free to play. Pro opens every word pack for the whole family. The first week of the yearly plan is free, then $8.99 a year in the US. Prices differ by country.',get2='Download in the App Store',
 listh='Words to make your own cards',list='Making cards by hand? Write five words on each card and mix easy and hard ones.',
 lists=[('Around the house','Apron|Candlestick|Corkscrew|Doorbell|Feather duster|Fireplace|Light bulb|Rocking chair|Tape measure|Teapot|Vacuum cleaner|Welcome mat'),('Animals','Crocodile|Dolphin|Dragonfly|Flamingo|Hedgehog|Mosquito|Octopus|Panda|Parrot|Penguin|Tortoise|Woodpecker'),('Parties and games','Bouncy castle|Chess|Conga line|Dominoes|Hopscotch|Hula hoop|Musical chairs|Photo booth|Quiz|Sack race|Surprise party|Tic-tac-toe'),('Harder','Boredom|Curiosity|Daydreaming|Domino effect|Freedom|Homesick|Jealousy|Luck|Midlife crisis|Patience|Second chance|Superstition')],
 support='Support',privacy='Privacy policy'),
'nl':dict(path='nl/',up='../',otherhref='../',otherlang='en',other='English',file='nl/index.html',shots=['nl-NL',('2','Twee tot vier teams spelen op één telefoon'),('4','De winnaar krijgt een beker'),('3','Taboe: vijf woorden die je niet mag zeggen')],
 title='Willekeurige woorden met een klok van 30 seconden',desc='Vijf willekeurige woorden en een klok van 30 seconden, gratis en zonder account. Omschrijf de woorden, je team raadt. Voor spelavond, familie en klas.',
 h1='Omschrijf 5\u00a0woorden in 30\u00a0seconden',sub='Vijf willekeurige woorden en een klok, gratis.',start='Start de klok',mute='Geluid uitzetten',gamelabel='Vijf willekeurige woorden en een klok',get='Naar de app',
 sample=['Kruiwagen','Hangmat','Ochtendhumeur','Nijlpaard','Toverstaf'],hint='Voorbeeld. Start geeft vijf nieuwe woorden.',
 texts=dict(tap='Tik op een woord als je team het zegt',stop='Stop',time='Tijd! # van de 5 geraden',all='Alles geraden!',next='Schrijf de punten op en geef de telefoon aan het volgende team.',fix='Fout? Tik op het woord',again='Start de volgende beurt',mute='Geluid uitzetten',unmute='Geluid aanzetten'),
 howh='Zo speel je',steps=[('Maak teams','Twee of meer teams, met minstens twee spelers per team.'),('Omschrijf','Eén speler ziet de woorden en omschrijft ze. De volgorde maakt niet uit.'),('Raad','Het team roept wat het denkt. Tik op elk woord dat goed is.'),('Tel','Elk geraden woord is een punt. Daarna is het volgende team. Wie eerst 30 punten heeft, wint.')],
 yesh='Dit mag wel',yes=['vertellen wat het is, doet of hoe het eruitziet','een voorbeeld of het tegenovergestelde noemen','een woord overslaan en later terugkomen'],noh='Dit mag niet',no=['het woord zeggen, of een deel ervan','het woord spellen of vertalen','zeggen waar het op rijmt of op lijkt'],
 apph='Een hele avond spelen? Laat de app de punten tellen',app='In de app 30 Seconds speel je met twee tot vier teams op één telefoon. De app telt de punten, heeft ruim 1.000 gratis woorden en speelt ook Taboe, met verboden woorden.',price='Gratis te spelen. Met Pro open je alle woordpakketten, voor het hele gezin. De eerste week van het jaarabonnement is gratis, daarna € 9,99 per jaar in Nederland.',get2='Download in de App Store',
 listh='Woorden voor je eigen kaartjes',list='Maak je zelf kaartjes? Schrijf vijf woorden op elk kaartje en gebruik makkelijke en moeilijke door elkaar.',
 lists=[('In huis','Badjas|Bezem|Broodrooster|Hangmat|Kapstok|Koekjestrommel|Koelkast|Rookmelder|Stofzuiger|Strijkijzer|Tandenborstel|Wasknijper'),('Dieren','Eekhoorn|Giraffe|Kameleon|Kolibrie|Nijlpaard|Octopus|Papegaai|Pauw|Reuzenpanda|Slak|Uil|Zeepaardje'),('Feest en spel','Bordspel|Confetti|Kermis|Kwartet|Pubquiz|Stoelendans|Trampoline|Verjaardag|Verstoppertje|Vuurwerk|Woordzoeker|Zweefmolen'),('Moeilijker','Bijgeloof|Déjà vu|Excuses|Heimwee|Hoogtevrees|Humor|Ochtendhumeur|Puberteit|Stilte|Toekomst|Toeval|Zwaartekracht')],
 support='Hulp (Engels)',privacy='Privacybeleid (Engels)')}
tpl=open('page.html').read(); font=b64('rubik.woff2','font/woff2'); icon=b64('icon.png','image/png'); base='https://ziyabal.github.io/30-seconds/'
os.makedirs('../nl',exist_ok=True)
for l,p in P.items():
    w=words(l); v=dict(p,lang=l,font=font,icon=icon,base=base,store=STORE)
    v['sample']=''.join(f'<li><button type="button" disabled>{x}{CHECK}</button></li>' for x in p['sample'])
    v['steps']=''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in p['steps'])
    v['yes']=''.join(f'<li>{x}</li>' for x in p['yes']); v['no']=''.join(f'<li>{x}</li>' for x in p['no'])
    d=p['shots'][0]; v['shots']=''.join(f'<img src="{b64(f"img/{d}-{i}.jpg","image/jpeg")}" alt="{a}" width="414" height="900" loading="lazy">' for i,a in p['shots'][1:])
    v['lists']=''.join(f'<div class="card"><h3>{a}</h3><ul>'+''.join(f'<li>{x}</li>' for x in b.split('|'))+'</ul></div>' for a,b in p['lists'])
    js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    v['words'],v['texts'],v['digits']=js(w),js(p['texts']),js(digits)
    v['ld']=js({"@context":"https://schema.org","@type":"MobileApplication","name":"30 Seconds","operatingSystem":"iOS","applicationCategory":"GameApplication","url":STORE,"offers":{"@type":"Offer","price":"0","priceCurrency":"EUR" if l=='nl' else "USD"}})
    h=re.sub(r'\[\[(\w+)\]\]',lambda m:str(v[m[1]]),tpl); assert '[[' not in h.replace('[[784','').replace('[[420','').replace('[[900','').replace('[[1000','').replace('[[2300','')
    open('../'+p['file'],'w').write(h); print(l,len(h)//1024,'KB',len(w),'words'); print(', '.join(w))
