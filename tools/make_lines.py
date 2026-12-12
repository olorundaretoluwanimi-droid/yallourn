#!/usr/bin/env python3
"""Works Town Episode 4 — Yallourn. Script from the Episode 4 plan ("follow the houses"), checked against FACTS.md.
The thread is one house, 21 Church Street (built 1930, moved 1977, still standing): cold open, middle, end.
Chapter cards are SILENT (no spoken chapter line): build_film.py gives each card its own hold.
Output: audio/lines.json and script.md. Entry: id, chapter, spoken text (numbers as words; names respelt for the voice by SAY), caption lines.
Quote cards (Q) carry real people's exact published words; the narrator reads them, saying who said them."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_nQrhhugoT2bDFBfb4NDd'   # the Works Town narrator (Australian)
VQ = {'fletcher': 'elevenlabs_XZaHzN3l87VsxLaaU01w',   # Bronwyn, warm Australian storyteller
      'resident': 'elevenlabs_AclSdf6Ra4BNbGqWCv3G',   # Mick, calm warm Australian
      'barfoot': 'elevenlabs_QW1sSL71Pw5oHbFDen25',    # Sally, kind Australian
      'george': 'elevenlabs_5oOUpLU3e4Q55YyHGbk0'}     # Julie, warm and casual Australian
C, CARDS = [], {}
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs), V))
def Q(ch, i, who_v, spoken, **card): C.append((ch, i, spoken, [], V)); CARDS[i] = card   # the narrator reads the quote, saying who said it

# ── cold open: the house that drove away ──
L('hook', 'h01', "In nineteen thirty, a house was built at twenty-one Church Street, Yallourn. For forty-seven years, the families who lived in it worked in the coal mine and the power station.",
  "In 1930, a house was built at 21 Church Street, Yallourn.", "For forty-seven years, the families who lived in it", "worked in the coal mine and the power station.")
L('hook', 'h02', "In nineteen seventy-seven, its roof tiles came off. It was cut into four pieces, loaded onto trucks, and driven sixty kilometres east.",
  "In 1977, its roof tiles came off.", "It was cut into four pieces, loaded onto trucks,", "and driven sixty kilometres east.")
L('hook', 'h03', "It's still standing. Church Street isn't.", "It's still standing. Church Street isn't.")
L('hook', 'h04', "Neither is the rest of the town. The ground it stood on was dug out, for the coal underneath.",
  "Neither is the rest of the town.", "The ground it stood on was dug out,", "for the coal underneath.")
L('hook', 'h05', "The state built this town to power the state. Then it fed the town to the power station. And in twenty twenty-eight, that power station shuts down too.",
  "The state built this town to power the state.", "Then it fed the town to the power station.", "And in 2028, that power station shuts down too.")
L('hook', 'h06', "This is Yallourn.", "This is Yallourn.")
L('hook', 'h07', "This is Works Town.", "This is Works Town.")

# ── 1 · A town on its own fuel · 1921 ──
L('c1', 'a01', "This is Braiakaulung Country, of the Gunaikurnai nation: the Latrobe Valley, about a hundred and twenty-five kilometres east of Melbourne.",
  "This is Braiakaulung Country, of the Gunaikurnai nation:", "the Latrobe Valley,", "about 125 kilometres east of Melbourne.")
L('c1', 'a02', "Under the valley lies brown coal. Soft, wet, and close to the surface.",
  "Under the valley lies brown coal.", "Soft, wet, and close to the surface.")
L('c1', 'a03', "In nineteen twenty-one, General Sir John Monash became chairman of Victoria's new State Electricity Commission, the SEC. That February, it turned the first soil for a power station beside the Latrobe River.",
  "In 1921, General Sir John Monash became chairman", "of Victoria's new State Electricity Commission, the SEC.", "That February, it turned the first soil", "for a power station beside the Latrobe River.")
L('c1', 'a04', "Beside the power station, the Commission planned a town. There were few cars, so the workers would walk: to the mine, the power station, and the briquette factory.",
  "Beside the power station, the Commission planned a town.", "There were few cars, so the workers would walk:", "to the mine, the power station, and the briquette factory.")
L('c1', 'a05', "The plan said every house should have room to grow vegetables. Monash wanted each block big enough for a garden, and a horse.",
  "The plan said every house should have room to grow vegetables.", "Monash wanted each block big enough", "for a garden, and a horse.")
L('c1', 'a06', "The name was thought to come from Aboriginal words meaning brown fire.",
  "The name was thought to come from Aboriginal words", "meaning “brown fire”.")
L('c1', 'a07', "On the twenty-fourth of June, nineteen twenty-four, electricity made from brown coal began to flow down the line to Melbourne. By then the town had two hundred houses and buildings.",
  "On 24 June 1924, electricity made from brown coal", "began to flow down the line to Melbourne.", "By then the town had two hundred houses and buildings.")
L('c1', 'a08', "It was a garden town, on the English model. A town square. A wide avenue called the Broadway, with parks along it. And a green belt all the way round.",
  "It was a garden town, on the English model.", "A town square. A wide avenue called the Broadway,", "with parks along it.", "And a green belt all the way round.")
L('c1', 'a09', "The bricks and the orange roof tiles came from the town's own brickworks. The houses were built to a handful of designs, all with the same steep roofs and deep eaves.",
  "The bricks and the orange roof tiles", "came from the town's own brickworks.", "The houses were built to a handful of designs,", "all with the same steep roofs and deep eaves.")
L('c1', 'a10', "But by the nineteen-thirties, the Commission had found a problem. Its town was sitting on top of the coal seam it had come to burn.",
  "But by the 1930s, the Commission had found a problem.", "Its town was sitting on top of the coal seam", "it had come to burn.")
L('c1', 'a11', "It kept building anyway. Between the nineteen-thirties and the nineteen-fifties, the town's population doubled.",
  "It kept building anyway.", "Between the 1930s and the 1950s,", "the town's population doubled.")

# ── 2 · The Commission's town · 1930s–1950s ──
L('c2', 'b01', "In Yallourn, the SEC was your employer, your landlord, and your council. There was no local government. You rented your house from the Commission.",
  "In Yallourn, the SEC was your employer,", "your landlord, and your council.", "There was no local government.", "You rented your house from the Commission.")
L('c2', 'b02', "Rents were low. The rules were strict. Commission staff kept an eye on front gardens and tidiness, and stepped in when they thought standards had slipped. For years, the SEC even chose the colour of the paint.",
  "Rents were low. The rules were strict.", "Commission staff kept an eye on front gardens and tidiness,", "and stepped in when they thought standards had slipped.", "For years, the SEC even chose the colour of the paint.")
L('c2', 'b03', "After the war, a town advisory council gave residents a say. Part of it was elected. Part of it was appointed.",
  "After the war, a town advisory council gave residents a say.", "Part of it was elected. Part of it was appointed.")
L('c2', 'b04', "Twenty-one Church Street was an attic house. A living room, a kitchen, a bedroom and a bathroom downstairs. Two bedrooms up the stairs. The toilet was out in the corner of the yard.",
  "21 Church Street was an attic house.", "A living room, a kitchen, a bedroom and a bathroom downstairs.", "Two bedrooms up the stairs.", "The toilet was out in the corner of the yard.")
L('c2', 'b05', "Joan Scott lived there from nineteen thirty-nine. Her father was a storeman with the SEC. At night, the family sat in the kitchen, round the briquette heater.",
  "Joan Scott lived there from 1939.", "Her father was a storeman with the SEC.", "At night, the family sat in the kitchen,", "round the briquette heater.")
L('c2', 'b06', "And over everything, the coal dust. On the washing, on the gardens, on the food. After the war, the SEC's maintenance men vacuumed it out of the roof spaces.",
  "And over everything, the coal dust.", "On the washing, on the gardens, on the food.", "After the war, the SEC's maintenance men", "vacuumed it out of the roof spaces.")
L('c2', 'b07', "But people remember the rest. Streets of trees that glowed in autumn. The picture theatre. The Kernot Hall. And from nineteen fifty-nine, an Olympic swimming pool.",
  "But people remember the rest.", "Streets of trees that glowed in autumn.", "The picture theatre. The Kernot Hall.", "And from 1959, an Olympic swimming pool.")
Q('c2', 'b08', 'fletcher', "As the historian Meredith Fletcher put it: whenever Yallourn people were together, they talked Yallourn.",
  q=['“Whenever Yallourn people were together', 'they talked Yallourn.”'], who='Meredith Fletcher', role='HISTORIAN, AUTHOR OF DIGGING PEOPLE UP FOR COAL', src='Latrobe Valley Express, 2017')
L('c2', 'b09', "In nineteen fifty-four, the census counted five thousand, five hundred and eighty people. It was the most the town would ever have.",
  "In 1954, the census counted 5,580 people.", "It was the most the town would ever have.")
L('c2', 'b10', "That same year, the royal tour came to Yallourn.", "That same year, the royal tour came to Yallourn.")

# ── 3 · The notice · October 1961 ──
L('c3', 'c01', "In October nineteen sixty-one, the Commission made an announcement. The coal under Yallourn should be taken from about nineteen ninety-five. And giving up the town altogether should be considered.",
  "In October 1961, the Commission made an announcement.", "The coal under Yallourn should be taken", "from about 1995.", "And giving up the town altogether should be considered.")
L('c3', 'c02', "Five thousand and ten people lived in Yallourn that year.", "5,010 people lived in Yallourn that year.")
L('c3', 'c03', "Patricia and James Dorgan were living at twenty-one Church Street when the news came. James was a rigger.",
  "Patricia and James Dorgan were living at 21 Church Street", "when the news came. James was a rigger.")
L('c3', 'c04', "At the end of the nineteen-sixties, the warning was confirmed. And the date came closer. The houses would not wait for the nineteen-nineties. They would start to go in the nineteen-seventies.",
  "At the end of the 1960s, the warning was confirmed.", "And the date came closer.", "The houses would not wait for the 1990s.", "They would start to go in the 1970s.")
L('c3', 'c05', "The model town was now talked about as old, run-down and out of date. In one phrase, quoted in Meredith Fletcher's history of the town, it was unattractive to modern housewives.",
  "The model town was now talked about", "as old, run-down and out of date.", "In one phrase, quoted in Meredith Fletcher's history of the town,", "it was “unattractive to modern housewives”.")
L('c3', 'c06', "People fought back. There was even an attempted green ban, to stop the town being pulled down.",
  "People fought back.", "There was even an attempted green ban,", "to stop the town being pulled down.")
L('c3', 'c07', "In nineteen seventy-four, the SEC made a film about the town. It called it Born to Die. And it let the people of Yallourn speak for themselves.",
  "In 1974, the SEC made a film about the town.", "It called it Born to Die.", "And it let the people of Yallourn speak for themselves.")
Q('c3', 'c08', 'resident', "In the film, one resident said: it's not born to die. It's born to live, and it's living now.",
  q=['“It\'s not born to die it\'s born to live', 'and it\'s living now”'], who='A Yallourn resident', role='IN THE SEC FILM BORN TO DIE, 1974', src='As quoted in Peter Read, Returning to Nothing (1996)')

# ── 4 · The houses leave · 1975 ──
L('c4', 'd01', "In nineteen seventy-five, the removals began. Yallourn houses were sold cheaply, to be taken away.",
  "In 1975, the removals began.", "Yallourn houses were sold cheaply, to be taken away.")
L('c4', 'd02', "Chimneys came down. Roof tiles were stacked for the trip. If a house was too big for the road, it was cut into pieces.",
  "Chimneys came down. Roof tiles were stacked for the trip.", "If a house was too big for the road,", "it was cut into pieces.")
L('c4', 'd03', "Many went just down the road, to Newborough. There the SEC set some up as examples, to show what a Yallourn house could become.",
  "Many went just down the road, to Newborough.", "There the SEC set some up as examples,", "to show what a Yallourn house could become.")
L('c4', 'd04', "Others became holiday houses on the Gippsland Lakes, or houses on dairy farms.",
  "Others became holiday houses on the Gippsland Lakes,", "or houses on dairy farms.")
L('c4', 'd05', "In March nineteen seventy-six, the town held one last Back to Yallourn. Fewer than two thousand people were left.",
  "In March 1976, the town held one last “Back to Yallourn”.", "Fewer than two thousand people were left.")
L('c4', 'd06', "In nineteen seventy-seven, twenty-one Church Street found a buyer. He paid four thousand dollars for the house, and another four thousand to move it.",
  "In 1977, 21 Church Street found a buyer.", "He paid four thousand dollars for the house,", "and another four thousand to move it.")
L('c4', 'd07', "He only wanted an attic house: the kind that said Yallourn. The chimney came down, the tiles came off, and the house was cut into four. Two trucks took the ground floor to Toongabbie, then came back for the top.",
  "He only wanted an attic house: the kind that said Yallourn.", "The chimney came down, the tiles came off,", "and the house was cut into four.", "Two trucks took the ground floor to Toongabbie,", "then came back for the top.")
L('c4', 'd08', "It was set down on a one-acre block in Stringers Road. A Christmas present, for its new owner. And the coal dust came too.",
  "It was set down on a one-acre block in Stringers Road.", "A Christmas present, for its new owner.", "And the coal dust came too.")
L('c4', 'd09', "In nineteen seventy-nine, the Lacey family's house left ten Boola Crescent, where they had lived since nineteen forty-six. It went to seven Fairway Drive, Yallourn Heights.",
  "In 1979, the Lacey family's house left 10 Boola Crescent,", "where they had lived since 1946.", "It went to 7 Fairway Drive, Yallourn Heights.")
Q('c4', 'd10', 'barfoot', "Their daughter and son-in-law remember it like this: it was the standard weatherboard, with tile roof design, and the SEC regulation all white plaster walls and ceiling.",
  q=['“It was the standard weatherboard with tile roof', 'design and the SEC regulation all white', 'plaster walls and ceiling.”'], who='Veronica and Rod Barfoot', role='DAUGHTER AND SON-IN-LAW OF SUE LACEY, ON 10 BOOLA CRESCENT', src='Virtual Yallourn, 2021')
L('c4', 'd11', "That same year, the machines started on the town's ground. The SEC called it the Township Field.",
  "That same year, the machines started on the town's ground.", "The SEC called it the Township Field.")

# ── 5 · The last house · 1984 ──
L('c5', 'e01', "A few things were saved. The bust of Sir John Monash went to the art centre in Morwell. Arthur Boyd's church mural went to Morwell's Anglican church. The golf club and the bowls club moved to Newborough.",
  "A few things were saved.", "The bust of Sir John Monash went to the art centre in Morwell.", "Arthur Boyd's church mural went to Morwell's Anglican church.", "The golf club and the bowls club moved to Newborough.")
L('c5', 'e02', "By nineteen eighty-three, the town was gone.", "By 1983, the town was gone.")
L('c5', 'e03', "In nineteen eighty-four, the last resident, an assistant chief engineer, moved out of the last house, to a new home in Yallourn Heights.",
  "In 1984, the last resident, an assistant chief engineer,", "moved out of the last house,", "to a new home in Yallourn Heights.")
L('c5', 'e04', "Next to where the town had been stood the new Yallourn W power station. The coal from under the town would feed it.",
  "Next to where the town had been", "stood the new Yallourn W power station.", "The coal from under the town would feed it.")
L('c5', 'e05', "The Township Field was dug for eighteen years. It stopped producing coal in nineteen ninety-seven.",
  "The Township Field was dug for eighteen years.", "It stopped producing coal in 1997.")

# ── 6 · Where the houses went · now ──
L('c6', 'f01', "But the houses didn't disappear. They're in Newborough, Yallourn Heights and Yallourn North. In Moe, Morwell and Traralgon. On farms, and by the lakes.",
  "But the houses didn't disappear.", "They're in Newborough, Yallourn Heights and Yallourn North.", "In Moe, Morwell and Traralgon.", "On farms, and by the lakes.")
L('c6', 'f02', "Most were reclad. Most kept their orange Yallourn tile roofs.", "Most were reclad.", "Most kept their orange Yallourn tile roofs.")
L('c6', 'f03', "One stands at Old Gippstown, the heritage park in Moe.", "One stands at Old Gippstown, the heritage park in Moe.")
L('c6', 'f04', "And twenty-one Church Street is on Stringers Road, Toongabbie. The Yallourn tiles are back on the roof. The same windows and the same front door face the street. It used to face south. Now it faces west, and the afternoon sun floods the living room.",
  "And 21 Church Street is on Stringers Road, Toongabbie.", "The Yallourn tiles are back on the roof.", "The same windows and the same front door face the street.", "It used to face south. Now it faces west,", "and the afternoon sun floods the living room.")
L('c6', 'f05', "For more than forty years, the people of Yallourn have held a reunion.", "For more than forty years,", "the people of Yallourn have held a reunion.")
Q('c6', 'f06', 'george', "Julie George, a former resident, said: there will be a strong connection to Yallourn until the last person has gone.",
  q=['“There will be a strong connection to Yallourn', 'until the last person has gone.”'], who='Julie George', role='FORMER RESIDENT, SECRETARY OF THE YALLOURN ASSOCIATION', src='Latrobe Valley Express, 2017')
L('c6', 'f07', "The power station that burned their town's coal, Yallourn W, still makes about a fifth of Victoria's electricity.",
  "The power station that burned their town's coal, Yallourn W,", "still makes about a fifth of Victoria's electricity.")
L('c6', 'f08', "In twenty twenty-one, its owner, EnergyAustralia, said it would close in mid twenty twenty-eight. Four years early.",
  "In 2021, its owner, EnergyAustralia,", "said it would close in mid-2028.", "Four years early.")
L('c6', 'f09', "When the digging stops, the plan is to fill the mine with water, and turn it into a lake.",
  "When the digging stops, the plan is to fill the mine with water,", "and turn it into a lake.")

# ── close ──
L('close', 'z01', "So the town where Yallourn stood will be under a lake. And its houses are all over Gippsland.",
  "So the town where Yallourn stood will be under a lake.", "And its houses are all over Gippsland.")
L('close', 'z02', "Do you live in a Yallourn house? Tell us the street it came from, and where it stands now, in the comments.",
  "Do you live in a Yallourn house?", "Tell us the street it came from, and where it stands now,", "in the comments.")
L('close', 'z03', "Next time on Works Town: Whyalla.", "Next time on Works Town: Whyalla.")

# spoken-text respellings for the voice (captions keep the real spelling). Order matters: longer names first.
SAY = {'Yallourn W': 'Yallawn Double-You', 'Yallourn': 'Yallawn', 'Braiakaulung': 'Bry-akka-lung', 'Gunaikurnai': 'Gunn-eye-kur-nye',
       'Latrobe': 'La-trobe', 'Traralgon': 'Truh-ral-gun', 'Toongabbie': 'Toon-gabby', 'Moe,': 'Mo-ee,', 'in Moe': 'in Mo-ee',
       'Kernot': 'Ker-not', 'Boola': 'Boolah', 'Monash': 'Mon-ash', 'Gippstown': 'Gips-town', 'Dorgan': 'Dor-gan'}
# per-line fixes found in the listen-check (whisper heard "Yellen" in d07 and "Yarlorn" in f06's voice)
SAY_LINE = {'d07': [('said Yallawn.', 'said, Yal-lawn.')]}
def say(s, i=None):
    for a, b in SAY.items(): s = s.replace(a, b)
    for a, b in SAY_LINE.get(i, []): s = s.replace(a, b)
    return s
os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=v, text=say(sp, i), subs=su, **({'card': CARDS[i]} if i in CARDS else {})) for ch, i, sp, su, v in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open · The house that drove away', 'c1': '1 · A town on its own fuel · 1921', 'c2': "2 · The Commission's town · 1930s–1950s",
         'c3': '3 · The notice · October 1961', 'c4': '4 · The houses leave · 1975', 'c5': '5 · The last house · 1984', 'c6': '6 · Where the houses went · Now', 'close': 'Close'}
out, last = ['# They Dug Up This Australian Town for the Coal Under It — script', '',
             'Works Town, Episode 4 (Yallourn). Follows the Episode 4 plan: follow the houses. Chapter cards are silent. Quote cards are real people\'s published words, read aloud by a second Australian voice.', ''], None
for ch, i, sp, su, v in C:
    if ch != last: out += ['', f'## {names[ch]}', '', '*[chapter card, silent, ~4.5 s]*' if ch.startswith('c') else '']; last = ch
    if su: out.append(f'**{i}** ' + ' '.join(su))
    else: c = CARDS[i]; out.append(f'**{i}** *[quote card, read aloud]* {" ".join(c["q"])} — {c["who"]}, {c["role"]} ({c["src"]})')
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 145:.1f} min of speech', 'chars', sum(len(sp) for _, _, sp, _, _ in C))
long = [(i, s) for _, i, _, su, _ in C for s in su if len(s) > 66]; print('long caption lines:', long)
