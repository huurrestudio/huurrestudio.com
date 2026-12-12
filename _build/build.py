#!/usr/bin/env python3
"""Builds the Huurre Studio website.

Every page is generated from the templates and the GAMES list below, so the
header, footer and all game pages stay consistent. Edit this file, then run:
    python3 _build/build.py        (from the site folder)

Adding a game: add an entry to GAMES, put its images in assets/<slug>/ and
add a colour theme `.game--<slug>` in assets/site.css. The game then appears
in the header's Games menu, on the home page, gets its own page (with its
Help section), a line on the Support page, a row in the privacy policy's
table and a sitemap entry. Nothing else grows: the header, footer, support
page and privacy policy are written to scale to any number of games.

Adding an app: the same, with 'kind': 'app'. Apps live on their own shelf
(SECTIONS): the Apps menu, the Apps section of the home page and the Apps
list on the Support page; the privacy policy's microphone section names them.
"""
import hashlib
from html import escape, unescape
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
BASE = 'https://huurrestudio.com'
EMAIL = 'hello@huurrestudio.com'
UPDATED = '12 December 2026'
FONTS = ('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,400'
         '&family=Lilita+One&family=Manrope:wght@400;500;600;700;800&family=Outfit:wght@900&family=Space+Grotesk:wght@700&display=swap')


def asset(path):
    """An asset's address with a version code taken from its contents.
    GitHub Pages lets browsers keep files for 10 minutes, so without this a
    browser could pair a new page with the stylesheet it saved before an
    update (a broken header). A changed file gets a new address instead."""
    digest = hashlib.sha1((SITE / path.lstrip('/')).read_bytes()).hexdigest()[:10]
    return f'{path}?v={digest}'


# Who a game is made for decides which privacy rules apply to it.
AUDIENCES = {
    'all': {'label': 'All ages, including children', 'anchor': 'all-ages-games',
            'ads': 'Child-directed, never personalised', 'ad_id': 'Not used'},
    'teen': {'label': '13 and over', 'anchor': 'teen-games',
             'ads': 'Personalised only with your consent', 'ad_id': 'Only if you allow tracking'},
}

# ---------------------------------------------------------------------------
# The games. Text may contain simple HTML (<strong>, <a>).
# ---------------------------------------------------------------------------
GAMES = [
    {
        'slug': 'deep-signal',
        'name': 'Deep Signal',
        'title_html': 'Deep<br>Signal',
        'subtitle': 'Space Shooter',
        'audience': 'teen',
        'status': 'Out now on Android · iOS coming soon',
        'store_note': 'iOS coming soon',
        'play': 'https://play.google.com/store/apps/details?id=com.huurrestudio.deepsignal',
        'summary': 'A fast, one-thumb space shooter. Steer while your ship fires on its own, pick upgrades as you level up, and survive the bosses.',
        'chips': ['One-thumb controls', 'Quick runs', '12 languages'],
        'shots': 'portrait',      # the home page banner's screenshot layout
        'images': [               # banner screenshots (the gallery shows these, plus any extras)
            ('upgrade.jpg', 720, 1558, 'Deep Signal level-up screen: choose one of three upgrades — Rapid Fire, Vitality Cell or Swift Drive.'),
            ('menu.jpg', 720, 1558, 'Deep Signal main menu: the title above a glowing signal trace, a ship rising past a blue planet, and a Play button.'),
            ('gameplay.jpg', 720, 1558, "Deep Signal gameplay: the player's ship firing at purple and red enemy ships, with glowing pickups and a x16 combo."),
        ],
        'gallery_extra': [],
        'og_image': '/assets/og-image.png',
        'features': [
            ('One thumb', 'Steer with one thumb. Your ship aims and fires by itself.'),
            ('Quick runs', 'A run takes a few minutes. Beat your best time and wave, with a boss every third wave.'),
            ('Your music', 'Play the soundtrack, or your own music from any app.'),
        ],
        'details': [
            ('Genre', 'Arcade space shooter'),
            ('Age', '13 and over'),
            ('Price', 'Free, with ads between runs'),
            ('Languages', '12'),
            ('Account', 'None needed; progress stays on your device'),
        ],
        'faq': [
            ('How do I play?', '<p>Drag the control wheel to steer. Your ship fires by itself. Collect orbs to level up and pick an upgrade each time.</p>'),
            ('Can I play my own music?', '<p>Yes: <strong>Settings → Background Music → Your Music</strong>, then play music from any app.</p>'),
            ('How do I change my name?', '<p><strong>Settings → Change Name</strong>.</p>'),
            ('How do I change my ad choices?', '<p>In the game: <strong>Settings → Privacy Choices</strong> (where available). On iPhone: <strong>Settings → Privacy &amp; Security → Tracking</strong>. On Android: <strong>Settings → Google → Ads</strong>. See the <a href="/privacy/#teen-games">privacy policy</a>.</p>'),
        ],
    },
    {
        'slug': 'goat-bash',
        'name': 'Goat Bash',
        'title_html': 'Goat<br>Bash',
        'subtitle': 'Fjord Trolls',
        'audience': 'all',
        'status': 'Out now on Android · iOS coming soon',
        'store_note': 'iOS coming soon',
        'play': 'https://play.google.com/store/apps/details?id=com.huurrestudio.goatbash',
        'summary': 'A physics puzzle game for the whole family. Pick your herd, then leap, head-butt and splash cheeky trolls into the fjord.',
        'chips': ['Physics puzzles', '30 levels', '12 languages'],
        'shots': 'landscape',
        'images': [
            ('action.jpg', 1280, 600, 'Goat Bash gameplay: Big Billy head-butts a troll with a BONK!, a barrel of troll potion explodes and trolls fly towards the water.'),
            ('herd.jpg', 1280, 600, 'The Pick your herd screen under the northern lights: two leaps for Pip, two for Bramble and one for Big Billy.'),
        ],
        'gallery_extra': [
            ('aim.jpg', 1280, 600, 'Goat Bash: Big Billy aims a leap at a wooden tower full of trolls, with a dotted arc showing the jump.'),
        ],
        'og_image': '/assets/goat-bash/og.jpg',
        'features': [
            ('Pick your herd', "Pip leaps the farthest and dashes mid-air, Bramble's bleat blows trolls away, and Big Billy hits the hardest."),
            ('Bonk! Boom! Splash!', 'Topple towers, set off barrels of troll potion and roll boulders down icy slopes.'),
            ('30 levels, 3 worlds', 'From the sunny Fjord Meadow through the Autumn Pines to the Frost Peaks under the northern lights.'),
        ],
        'details': [
            ('Genre', 'Physics puzzle'),
            ('Age', 'All ages'),
            ('Price', 'Free, with family-friendly ads between levels'),
            ('Languages', '12'),
            ('Account', 'None needed; progress stays on your device'),
        ],
        'faq': [
            ('How do I play?', "<p>Press anywhere, drag back and let go: the selected goat leaps the opposite way. Tap while it's in the air for its special move. Knock every troll into the water to clear the level.</p>"),
            ("Why can't I press Go?", '<p>Before a level you pick your herd, and every leap needs a goat. Tap the goats (or <strong>+</strong>) until all leaps are filled, then press <strong>Go!</strong></p>'),
            ('What do the goats do?', "<p><strong>Pip</strong> leaps the farthest and dashes to wherever you tap. <strong>Bramble</strong>'s bleat blows trolls away. <strong>Big Billy</strong> hits the hardest and slams down with a shockwave.</p>"),
            ('What about ads?', '<p>Goat Bash shows family-friendly ads between levels, and you can choose to watch a short video for 2 extra leaps. Ads are never personalised and the game doesn\'t use your advertising ID. Playing offline means no ads. See the <a href="/privacy/#all-ages-games">privacy policy</a>.</p>'),
        ],
    },
    {
        'slug': 'disc-golf-wilds',
        'name': 'Disc Golf Wilds',
        'title_html': 'Disc Golf<br>Wilds',
        'subtitle': '3D Disc Golf',
        'audience': 'teen',
        'status': 'Out now on Android · iOS coming soon',
        'store_note': 'iOS coming soon',
        'play': 'https://play.google.com/store/apps/details?id=com.huurrestudio.discgolfwilds',
        'summary': 'Real disc golf in 3D. Pull, tilt and let go, and watch your disc turn and fade like the real thing through parkland, spruce forest and granite coast.',
        'chips': ['Real flight physics', '27 holes', '13 languages'],
        'shots': 'portrait',
        'images': [
            ('chains.jpg', 720, 1280, 'Disc Golf Wilds: a gold disc caught in the chains of a basket, backlit by the sunset at Granite Bay.'),
            ('water.jpg', 720, 1280, 'Disc Golf Wilds: an orange disc flying low over a calm lake toward an island green, trees reflected in the water.'),
            ('island.jpg', 720, 1280, 'Disc Golf Wilds: an aerial view of the island green on Granite Bay hole 3, a wooden bridge leading across the water.'),
        ],
        'gallery_extra': [
            ('gameplay.jpg', 720, 1280, 'Disc Golf Wilds gameplay: aiming at the island green, 58 m to the basket, with the disc ready at the bottom of the screen.'),
            ('shop.jpg', 720, 1280, 'The Pro Shop: the Falcon distance driver with its flight numbers 9, 5, -2, 1 and a chart of its flight.'),
            ('birch.jpg', 720, 1280, 'Disc Golf Wilds: a disc flying over the Birch Park pond, with reeds and trees reflected in the water.'),
        ],
        'og_image': '/assets/disc-golf-wilds/og.jpg',
        'features': [
            ('Real flight', 'Every disc has speed, glide, turn and fade, and flies like the real ones. Tilt your release to bend the line.'),
            ('Three courses', 'Open Birch Park, the tight tunnels of Spruce Hollow and the sea wind of Granite Bay: 27 holes.'),
            ('Your pace', 'No energy timers and no account. Your bag, coins and best rounds stay on your phone.'),
        ],
        'details': [
            ('Genre', 'Sports, disc golf'),
            ('Age', '13 and over'),
            ('Price', 'Free, with ads between holes'),
            ('Languages', '13'),
            ('Account', 'None needed; progress stays on your device'),
        ],
        'faq': [
            ('How do I throw?', '<p>Put your finger on the disc at the bottom of the screen, pull it down for power and let go. Slide sideways while pulling to tilt the disc: it curves the way it\'s tilted. Drag anywhere else to look around.</p>'),
            ('Which disc should I use?', '<p>Drivers fly farthest but need a strong arm, putters are the most accurate. The number under each disc is how far it goes for you. Your arm gets stronger as you level up.</p>'),
            ('The game runs slowly on my phone', '<p>Open <strong>Settings → Graphics</strong> and choose <strong>Performance</strong>. It applies right away.</p>'),
            ('How do I change my ad choices?', '<p>In the game: <strong>Settings → Privacy Choices</strong> (where available). On iPhone: <strong>Settings → Privacy &amp; Security → Tracking</strong>. On Android: <strong>Settings → Google → Ads</strong>. See the <a href="/privacy/#teen-games">privacy policy</a>.</p>'),
        ],
    },

    {
        'slug': 'farkle',
        'name': 'Farkle',
        'title_html': 'Farkle',
        'subtitle': 'Classic Dice Game',
        'audience': 'teen',
        'status': 'Coming soon to Android',
        'store_note': 'Android',
        'summary': 'The classic push-your-luck dice game. Roll six dice, set aside the scorers, and bank your points before a Farkle wipes out the turn.',
        'chips': ['Real 3D dice', '9 AI rivals', 'Pass &amp; play'],
        'shots': 'portrait',
        'images': [
            ('play.jpg', 720, 1558, 'Farkle: six dice on a wooden tray, four of them set aside for 1,050 points this turn, with Bank and Roll buttons below.'),
            ('rivals.jpg', 720, 1558, 'New game: choose one to three AI rivals, from easy-going Pip and sensible Moss to Rook, who plays the odds exactly.'),
            ('daily.jpg', 720, 1558, 'Daily 10: turn 4 of 10, the same dice for everyone, with 600 points set aside this turn.'),
        ],
        'gallery_extra': [
            ('pass.jpg', 720, 1558, 'Pass &amp; play: pass the phone to Ben, who leads with 5,650 points against Ann and Cleo.'),
            ('style.jpg', 720, 1558, 'Style: wooden trays in oak, maple, walnut and rosewood, and ivory, obsidian, jade and brass dice.'),
            ('scoring.jpg', 720, 1558, 'The scoring table: every Farkle combination, from a single 5 for 50 points to two triplets for 2,500.'),
        ],
        'og_image': '/assets/farkle/og.jpg',
        'features': [
            ('Push your luck', 'Roll again for more, or bank your points before a Farkle wipes out the whole turn. Score with all six dice and you roll them all again.'),
            ('Rivals and friends', 'Nine AI rivals from easy-going Pip to Rook, or pass the phone around with two to four players.'),
            ('Your house rules', 'Classic or traditional scoring, 5,000 or 10,000 points, an opening minimum and the three-Farkle penalty.'),
        ],
        'details': [
            ('Genre', 'Dice game'),
            ('Players', '1 against AI, or 2–4 on one phone'),
            ('Age', '13 and over'),
            ('Price', 'Free, with ads between games'),
            ('Languages', 'English'),
            ('Account', 'None needed; progress stays on your device'),
        ],
        'faq': [
            ('How do I play?', '<p>Tap the dice to throw them. Tap scoring dice to set them aside, then <strong>Roll</strong> the rest for more points or <strong>Bank</strong> to keep them. A roll with nothing that scores is a Farkle: you lose that turn\'s points.</p>'),
            ('What scores?', '<p>Each 1 is 100 and each 5 is 50; three of a kind, straights, three pairs and more score higher. Tap <strong>?</strong> during a game, or open <strong>Rules</strong>, for the full table.</p>'),
            ('Can I change the rules?', '<p>Yes: <strong>Settings → House rules</strong> sets the scoring, the target, the points needed to get on the board and the three-Farkle penalty. Changes apply from your next game.</p>'),
            ('How do I change my ad choices?', '<p>In the game: <strong>Settings → Privacy options</strong> (where available). On Android: <strong>Settings → Google → Ads</strong>. See the <a href="/privacy/#teen-games">privacy policy</a>.</p>'),
        ],
    },
    # Music apps ('kind': 'app'): same layout, and the privacy policy's microphone section applies.
    {
        'slug': 'kalimba',
        'kind': 'app',
        'name': 'Kalimba',
        'title_html': 'Kalimba',
        'subtitle': 'Songs, Tabs &amp; Tuner',
        'audience': 'teen',
        'status': 'Out now on Android',
        'store_note': 'Free on Android',
        'play': 'https://play.google.com/store/apps/details?id=com.huurrestudio.kalimba',
        'summary': 'A 17-key kalimba, a song book and a tuner in one. Learn songs in number tabs on screen or on your own kalimba: the app hears every note you play.',
        'chips': ['Hears your kalimba', '30 songs', 'Free tuner'],
        'shots': 'portrait',
        'images': [
            ('play.jpg', 720, 1558, 'Kalimba: a 17-key kalimba in koa wood with steel tines, number tabs engraved on the tines and a round sound hole.'),
            ('song.jpg', 720, 1558, 'Kalimba: Hot Cross Buns in number tabs, with the next tine glowing on the kalimba below.'),
            ('tuner.jpg', 720, 1558, 'The kalimba tuner: tine 1 (C4) in tune, two cents sharp, with the 17 tines below.'),
        ],
        'gallery_extra': [
            ('songs.jpg', 720, 1558, 'The song list: Hot Cross Buns up next, then Mary Had a Little Lamb, Twinkle Twinkle, Ode to Joy and Jingle Bells.'),
            ('style.jpg', 720, 1558, 'Make it yours: six woods (koa, maple, walnut, ebony, sakura, ocean) and four tine finishes (steel, gold, rose gold, rainbow).'),
        ],
        'og_image': '/assets/kalimba/og.jpg',
        'features': [
            ('Play', 'A warm, ringing 17-key kalimba in C. Glide across the tines with as many fingers as you like, in 6 woods and 4 tine finishes.'),
            ('Learn songs', '30 songs in kalimba number tabs. Play your real kalimba and the app hears you, or tap along on screen. Play mode scores your timing.'),
            ('Tune and record', 'A free kalimba tuner that names each tine and shows how far off it is. Record what you play and save it as a song.'),
        ],
        'details': [
            ('Type', 'Music app: kalimba, songs and tuner'),
            ('Age', '13 and over'),
            ('Price', 'Free, with ads'),
            ('Languages', '13'),
            ('Microphone', 'Optional, for the tuner and for playing songs on your own kalimba. Never recorded or sent'),
        ],
        'faq': [
            ('Can the app hear my real kalimba?', '<p>Yes. Open the <strong>Tuner</strong>, or tap <strong>Use mic</strong> in a song. The app listens on your phone only to find the note you play; nothing is sent. Without the microphone you play the tines on screen.</p>'),
            ('My kalimba has 8 or 10 keys, or other numbers', '<p>Use the chips at the top of the Play screen: one switches the notation (1 2 3, C D E or Do Re Mi), the other the number of keys (17, 10 or 8).</p>'),
            ('How do I record my own song?', '<p>Tap <strong>Record</strong> on the Play screen, play, and tap it again. You can listen back and save it: it appears under <strong>My songs</strong> with its number tab, ready to learn.</p>'),
            ('The keys are small on my phone', '<p>Turn your phone sideways for bigger keys. In songs, the kalimba zooms in on just the tines the song uses.</p>'),
            ('How do I change my ad choices?', '<p>In the app: <strong>Settings → Privacy Choices</strong> (where available). On Android: <strong>Settings → Google → Ads</strong>. See the <a href="/privacy/#teen-games">privacy policy</a>.</p>'),
        ],
    },
    {
        'slug': 'ocarina',
        'kind': 'app',
        'name': 'Ocarina',
        'title_html': 'Ocarina',
        'subtitle': 'Songs &amp; Fingerings',
        'audience': 'teen',
        'status': 'Out now on Android',
        'store_note': 'Free on Android',
        'play': 'https://play.google.com/store/apps/details?id=com.huurrestudio.ocarina',
        'summary': 'Learn the 12-hole ocarina: every fingering, 30 songs you can play on your own ocarina while the app listens, and a breath tuner. For Alto, Soprano and Bass in C, F and G.',
        'chips': ['Hears your ocarina', '30 songs', 'Breath tuner'],
        'shots': 'portrait',
        'images': [
            ('play.jpg', 720, 1558, 'Ocarina: a terracotta 12-hole ocarina showing the fingering for C above two rows of note keys.'),
            ('song.jpg', 720, 1558, 'Ocarina: Hot Cross Buns on the on-screen ocarina, with yellow rings on the holes to cover and a Blow button.'),
            ('tuner.jpg', 720, 1558, 'The ocarina breath tuner: A in tune, two cents sharp, with a Steady light and the fingering for the note it hears.'),
        ],
        'gallery_extra': [
            ('fingerings.jpg', 720, 1558, 'The fingering chart: every note from A to C with its fingering picture, and a Quiz button.'),
            ('style.jpg', 720, 1558, 'Make it yours: six glazes, terracotta, midnight, cobalt, celadon, porcelain and rose.'),
        ],
        'og_image': '/assets/ocarina/og.jpg',
        'features': [
            ('Play it your way', 'Play songs on your own ocarina while the app listens, on note keys, or on the on-screen ocarina. Stuck? Show me plays the note and its fingering.'),
            ('Every fingering', 'A chart for every note from low A to high F, with subholes and half holes, and a quiz to learn them. Alto, Soprano and Bass in C, F and G.'),
            ('Breath tuner', 'On an ocarina, breath sets the pitch. The tuner shows your note, how far off you are, and a Steady light for an even breath.'),
        ],
        'details': [
            ('Type', 'Music app: fingerings, songs and tuner'),
            ('Ocarina', '12-hole Alto, Soprano or Bass, in C, F or G'),
            ('Age', '13 and over'),
            ('Price', 'Free, with ads'),
            ('Languages', '13'),
            ('Microphone', 'Optional, for the tuner and for playing songs on your own ocarina. Never recorded or sent'),
        ],
        'faq': [
            ('Which ocarina is this for?', '<p>12-hole ocarinas: Alto C, F or G, Soprano C, F or G, and Bass C, using the common (Asian) fingering system. Not sure which you have? In <strong>Settings → My ocarina</strong>, tap <strong>Detect</strong> and blow the low C fingering. Some makers put the second subhole by the right index finger, and Italian-system ocarinas can finger the high notes differently.</p>'),
            ('How do I play a song?', '<p>When you open a song, choose how to play it: on <strong>your own ocarina</strong> (the app listens through the microphone), on <strong>note keys</strong>, or on the <strong>on-screen ocarina</strong>. You can change the default in <strong>Settings → Play songs on</strong>. Stuck on a note? Tap <strong>Show me</strong>.</p>'),
            ('My notes are out of tune', '<p>On an ocarina, breath sets the pitch: blow harder to go sharper, softer to go flatter. The tuner tells you which, and its Steady light shows when your breath is even.</p>'),
            ('How do I change my ad choices?', '<p>In the app: <strong>Settings → Privacy Choices</strong> (where available). On Android: <strong>Settings → Google → Ads</strong>. See the <a href="/privacy/#teen-games">privacy policy</a>.</p>'),
        ],
    },
    {
        'slug': 'harmonica',
        'kind': 'app',
        'name': 'Harmonica',
        'title_html': 'Harmonica',
        'subtitle': 'Tabs &amp; Bend Trainer',
        'audience': 'teen',
        'status': 'Out now on Android',
        'store_note': 'Free on Android',
        'play': 'https://play.google.com/store/apps/details?id=com.huurrestudio.harmonica',
        'summary': 'A realistic 10-hole harmonica that teaches you songs, tabs and bends. Play on your own harmonica while the app listens, or on screen, in any key.',
        'chips': ['Hears your harmonica', '38 songs', 'Bend trainer'],
        'shots': 'portrait',
        'images': [
            ('play.jpg', 720, 1558, "Harmonica: a chrome 10-hole harmonica with blow notes above the comb and draw notes below; the -4' bend is playing."),
            ('song.jpg', 720, 1558, 'Harmonica: Oh! Susanna in harmonica tabs, played on your own harmonica while the app listens.'),
            ('bends.jpg', 720, 1558, "The bend trainer: a live pitch line bending down from -4 to the -4' target. You hit the bend!"),
        ],
        'gallery_extra': [
            ('showme.jpg', 720, 1558, "Show me: First Blues on the on-screen harmonica, with the -3' bend shown on hole 3."),
            ('style.jpg', 720, 1558, 'Make it yours: chrome, black, gold or vintage brass covers, and red, black, pearwood or ivory combs.'),
            ('songs.jpg', 720, 1558, 'The song list: 38 songs with Blues, Beginner, Holidays, Kids and Folk filters.'),
        ],
        'og_image': '/assets/harmonica/og.jpg',
        'features': [
            ('Play it your way', 'Play songs on your own harmonica while the app listens, or on screen: blow above the comb, draw below. Stuck? Show me plays the note and the bend.'),
            ('38 songs in tabs', 'Standard harmonica tabs (4 = blow, -4 = draw, -3\' = bend) for any key of harp: folk, carols, classics and a first cross-harp blues.'),
            ('Bend trainer', 'Pick a bend, hear the target and watch your pitch as a live line. A Steady light shows when you hold it.'),
        ],
        'details': [
            ('Type', 'Music app: tabs, songs and bend trainer'),
            ('Harmonica', '10-hole diatonic, any key'),
            ('Age', '13 and over'),
            ('Price', 'Free, with ads'),
            ('Languages', '13'),
            ('Microphone', 'Optional, for the bend trainer, tuner and playing songs on your own harmonica. Never recorded or sent'),
        ],
        'faq': [
            ('My harmonica is in G (or A, D…)', '<p>Tap the <strong>Key</strong> chip and pick your harp\'s key. The tabs stay the same; the sounds and note names follow your harmonica.</p>'),
            ('How do I play a song?', '<p>When you open a song, choose <strong>My harmonica</strong> (the app listens through the microphone) or <strong>On screen</strong>. You can change the default in <strong>Settings → Play songs on</strong>. Stuck on a note? Tap <strong>Show me</strong>.</p>'),
            ('How do I play on the screen?', '<p>Above the comb blows, below draws. Slide across the holes, and drag away from the comb to bend a note. Turn your phone sideways for bigger holes.</p>'),
            ('How do I change my ad choices?', '<p>In the app: <strong>Settings → Privacy Choices</strong> (where available). On Android: <strong>Settings → Google → Ads</strong>. See the <a href="/privacy/#teen-games">privacy policy</a>.</p>'),
        ],
    },
    {
        'slug': 'guzheng',
        'kind': 'app',
        'name': 'Guzheng',
        'title_html': 'Guzheng',
        'subtitle': 'Real Chinese Zither',
        'audience': 'teen',
        'status': 'Coming soon to Android',
        'store_note': 'Android',
        'summary': 'A real-sounding 21-string guzheng with moving bridges. Learn 38 songs in jianpu numbers, on screen or on your own guzheng, and tune it with the free tuner.',
        'chips': ['21 strings', '38 songs', 'Free tuner'],
        'shots': 'portrait',
        'images': [
            ('play.jpg', 720, 1558, 'Guzheng: a 21-string guzheng with its slanting row of bridges and jianpu numbers under the strings.'),
            ('song.jpg', 720, 1558, 'Guzheng: Twinkle Twinkle Little Star in jianpu, with a blue ring showing where to press string 9 for the next note.'),
            ('tuner.jpg', 720, 1558, 'The guzheng tuner in the key of G: string 6 (D5) in tune, one cent sharp, with the 21 strings below.'),
        ],
        'gallery_extra': [
            ('songs.jpg', 720, 1558, 'The song list: a three-day practice streak, the song of the day and Happy New Year (Xin Nian Hao) up next.'),
            ('style.jpg', 720, 1558, 'Make it yours: Ink, Paper or Classic app themes, and rosewood, red sandalwood, black lacquer, maple and jade.'),
            ('closeup.jpg', 720, 1558, 'Bigger strings for small phones: about ten strings up close, with a strip of all 21 strings above.'),
        ],
        'og_image': '/assets/guzheng/og.jpg',
        'features': [
            ('Play', '21 strings that ring like a real zheng. Glissando, tremolo, press notes and vibrato, upright, sideways or on a tablet.'),
            ('Learn songs', '38 songs in jianpu numbers, from Mo Li Hua and Kangding Love Song to Canon. Learn mode waits for you; Play mode gives stars for timing.'),
            ('Tune your guzheng', 'A free tuner that names each string, in any key from C to B♭, and tells you which bridges to move.'),
        ],
        'details': [
            ('Type', 'Music app: guzheng, songs and tuner'),
            ('Guzheng', '21 strings, pentatonic, any key from C to B♭'),
            ('Age', '13 and over'),
            ('Price', 'Free, with ads'),
            ('Languages', '15'),
            ('Microphone', 'Optional, for the tuner and for playing songs on your own guzheng. Never recorded or sent'),
        ],
        'faq': [
            ('My guzheng is tuned to G (or another key)', '<p>Tap the <strong>Key</strong> chip and pick your key. The jianpu numbers stay the same; the sounds and the tuner follow your guzheng.</p>'),
            ('How do I play a press note?', '<p>Songs show press notes with ↑½ or ↑1. A blue ring marks the spot left of the bridge: hold it, then pluck the string to its right.</p>'),
            ('The strings are small on my phone', '<p>Tap <strong>Bigger strings</strong> for a close-up of about ten strings, and drag the strip above to move along. Or turn your phone sideways.</p>'),
            ('Can the app hear my real guzheng?', '<p>Yes, in the <strong>Tuner</strong> and with <strong>Use mic</strong> in a song. The app listens on your phone only to find the note you play; nothing is recorded or sent.</p>'),
            ('How do I change my ad choices?', '<p>In the app: <strong>Settings → Privacy options</strong> (where available). On Android: <strong>Settings → Google → Ads</strong>. See the <a href="/privacy/#teen-games">privacy policy</a>.</p>'),
        ],
    },
    {
        'slug': 'koto',
        'kind': 'app',
        'name': 'Koto',
        'title_html': 'Koto',
        'subtitle': 'Japanese Zither &amp; Songs',
        'audience': 'teen',
        'status': 'Out now on Android',
        'store_note': 'Free on Android',
        'play': 'https://play.google.com/store/apps/details?id=com.huurrestudio.koto',
        'summary': 'A real-sounding 13-string koto. Learn Sakura Sakura and 30 more songs string by string, the way koto scores are written, and tune your own koto with the free tuner.',
        'chips': ['13 strings', '31 songs', 'Free tuner'],
        'shots': 'portrait',
        'images': [
            ('play.jpg', 720, 1558, 'Koto: a 13-string koto with its bridges placed by pitch and the string names 一 to 巾 below.'),
            ('song.jpg', 720, 1558, 'Koto: Sakura Sakura written in string names, with the next string glowing on the koto below.'),
            ('tuner.jpg', 720, 1558, 'The koto tuner in kumoi-jōshi: string 斗 in tune, one cent sharp, with the bridges to move listed.'),
        ],
        'gallery_extra': [
            ('tuned.jpg', 720, 1558, 'Tuned for this song: the app moves the bridges for Twinkle Twinkle Little Star, so every note is one pluck.'),
            ('songs.jpg', 720, 1558, 'The song list: a three-day practice streak, the song of the day and Hot Cross Buns up next.'),
            ('style.jpg', 720, 1558, 'Make it yours: Ink, Paper or Classic app themes, and paulownia, dark paulownia, sakura and gold lacquer.'),
        ],
        'og_image': '/assets/koto/og.jpg',
        'features': [
            ('Play', '13 strings with movable bridges and a warm, ringing sound. Glissando, tremolo and vibrato, plus optional oshide presses.'),
            ('Learn songs', 'Sakura Sakura and 30 more songs by string name (一 二 三) or number. Each song tunes the koto for itself, so every note is a single pluck.'),
            ('Tune your koto', 'A free tuner for hirajōshi, kumoi-jōshi and more, that shows which bridges to move.'),
        ],
        'details': [
            ('Type', 'Music app: koto, songs and tuner'),
            ('Koto', '13 strings: hirajōshi, kumoi-jōshi or pentatonic'),
            ('Age', '13 and over'),
            ('Price', 'Free, with ads'),
            ('Languages', '15'),
            ('Microphone', 'Optional, for the tuner and for playing songs on your own koto. Never recorded or sent'),
        ],
        'faq': [
            ('How do I read the songs?', '<p>Koto scores name the string, not the note: 一 is the string nearest you and 巾 the farthest. Prefer numbers or note names? Change the notation with the chip on the Play screen.</p>'),
            ('Why did the bridges move?', '<p>Like a koto player, the app retunes for each song, so every note is a plain pluck. It shows which bridges moved when the song opens.</p>'),
            ('Can the app hear my real koto?', '<p>Yes, in the <strong>Tuner</strong> and with <strong>Use mic</strong> in a song. The app listens on your phone only to find the note you play; nothing is recorded or sent.</p>'),
            ('How do I change my ad choices?', '<p>In the app: <strong>Settings → Privacy options</strong> (where available). On Android: <strong>Settings → Google → Ads</strong>. See the <a href="/privacy/#teen-games">privacy policy</a>.</p>'),
        ],
    },
]


def noun(g):
    """'app' for the music apps, 'game' for the games: used in page wording."""
    return g.get('kind', 'game')


# Two shelves: games and apps. Each gets its own home section, header menu and footer link;
# a shelf with nothing on it doesn't appear.
SECTIONS = [dict(s, items=[g for g in GAMES if noun(g) == s['kind']]) for s in (
    {'id': 'games', 'label': 'Games', 'kind': 'game'},
    {'id': 'apps', 'label': 'Apps', 'kind': 'app'},
)]
SECTIONS = [s for s in SECTIONS if s['items']]


def section_of(g):
    return next(s for s in SECTIONS if s['kind'] == noun(g))

# ---------------------------------------------------------------------------
# Shared pieces
# ---------------------------------------------------------------------------
ICON_PHONE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
              'stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2.5" width="12" height="19" rx="2.5"/>'
              '<path d="M12 7.5v7M9 11.5l3 3 3-3"/></svg>')
ICON_PLAY = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
             '<path d="M5 3.6v16.8c0 .8.9 1.3 1.6.9l14.1-8.4c.7-.4.7-1.4 0-1.8L6.6 2.7C5.9 2.3 5 2.8 5 3.6z"/></svg>')
ICON_ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
              'stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
ICON_CHEVRON = ('<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
                'stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>')
BRAND_MARK = ('<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="round" aria-hidden="true">'
              '<path d="M8 46H56M14 46 19 37M23 46 31.5 31.3M32 46 43 27M41 46 49 32.1M50 46 54 39.1"/></svg>')


def head(title, description, path, og_image='/assets/og-image.png'):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:image" content="{BASE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4F7F9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A111B" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="{asset('/assets/site.css')}">
<script src="{asset('/assets/site.js')}" defer></script>
</head>'''


def header(current):
    """Brand, then a menu per shelf (Games, Apps: every item, on every page) and Support.
    The menus grow downwards as games and apps are added, never sideways."""
    def menu(s):
        items = '\n'.join(
            f'''          <li><a href="/{g["slug"]}/"{' aria-current="page"' if current == g["slug"] else ''}>
            <img src="/assets/{g["slug"]}/icon.png" width="256" height="256" alt="">
            <span><strong>{g["name"]}</strong><small>{g["subtitle"]}</small></span>
          </a></li>''' for g in s['items'])
        cur = ' class="is-current"' if current in [g['slug'] for g in s['items']] else ''
        return f'''      <details class="menu">
        <summary{cur}>{s["label"]} {ICON_CHEVRON}</summary>
        <ul class="menu-list">
{items}
          <li class="menu-all"><a href="/#{s["id"]}">All {s["label"].lower()}</a></li>
        </ul>
      </details>'''
    menus = '\n'.join(menu(s) for s in SECTIONS)
    support_current = ' aria-current="page"' if current == 'support' else ''
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Huurre Studio, home">
      {BRAND_MARK}
      Huurre <span>Studio</span>
    </a>
    <nav class="nav" aria-label="Main">
{menus}
      <a href="/support/"{support_current}>Support</a>
    </nav>
  </div>
</header>
'''


def footer():
    return f'''
<footer class="site-footer">
  <div class="wrap">
    <p style="margin:0">© 2026 Huurre Studio · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <nav aria-label="Footer">
      {"".join(f'<a href="/#{s["id"]}">{s["label"]}</a>' for s in SECTIONS)}
      <a href="/support/">Support</a>
      <a href="/privacy/">Privacy Policy</a>
    </nav>
  </div>
</footer>
</body>
</html>
'''


def page(title, description, path, current, main, og_image='/assets/og-image.png'):
    return head(title, description, path, og_image) + header(current) + f'\n<main id="main">\n{main}\n</main>\n' + footer()


def badge(g, cls=''):
    if g.get('play'):
        return (f'<a class="badge-soon badge-store{cls}" href="{g["play"]}" rel="noopener">{ICON_PLAY}'
                f'<span>Get it on Google Play<small>{g["store_note"]}</small></span></a>')
    return (f'<span class="badge-soon{cls}" role="note">{ICON_PHONE}'
            f'<span>Coming soon<small>{g["store_note"]}</small></span></span>')


def banner_shots(g):
    items = []
    for i, (file, w, h, alt) in enumerate(g['images']):
        lazy = ' loading="lazy"' if i else ''
        items.append(f'<div class="shot"><img src="/assets/{g["slug"]}/{file}" width="{w}" height="{h}" alt="{escape(alt)}"{lazy}></div>')
    return f'<div class="shots shots--{g["shots"]}">\n          ' + '\n          '.join(items) + '\n        </div>'


def banner(g):
    """The game banner on the home page."""
    chips = ''.join(f'<li>{c}</li>' for c in g['chips'])
    return f'''<article class="game game--{g["slug"]}" aria-labelledby="{g["slug"]}-title">
        <div class="game-text">
          <img class="game-icon" src="/assets/{g["slug"]}/icon.png" width="256" height="256" alt="">
          <p class="eyebrow">{g["status"]}</p>
          <h3 id="{g["slug"]}-title" class="game-title">{g["title_html"]}</h3>
          <p class="game-sub">{g["subtitle"]}</p>
          <p class="game-summary">{g["summary"]}</p>
          <ul class="chips" aria-label="Highlights">{chips}</ul>
          <div class="btns">
            <a class="btn btn-primary" href="/{g["slug"]}/">Learn more</a>
            {badge(g)}
          </div>
        </div>
        {banner_shots(g)}
      </article>'''


def faq(items):
    return '<div class="faq">\n' + '\n'.join(f'''        <details>
          <summary>{q}</summary>
          <div>{a}</div>
        </details>''' for q, a in items) + '\n      </div>'


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
def home():
    shelves = '\n\n  '.join(f'''<section id="{s["id"]}" class="shelf" aria-labelledby="{s["id"]}-title">
    <div class="wrap">
      <div class="section-head">
        <h2 id="{s["id"]}-title">{s["label"]}</h2>
      </div>
      <div class="game-list">
      {"""

      """.join(banner(g) for g in s["items"])}
      </div>
    </div>
  </section>''' for s in SECTIONS)
    jump = ''.join(f'''
          <a class="btn {"btn-primary" if i == 0 else "btn-ghost"}" href="#{s["id"]}">See our {s["label"].lower()}{(chr(10) + "            " + ICON_ARROW) if i == 0 else ""}
          </a>''' for i, s in enumerate(SECTIONS))
    main = f'''  <div class="hero">
    <div class="wrap">
      <div>
        <div class="definition">
          <div class="term">huurre <em>· noun · Finnish</em></div>
          <p>rime frost — the fine, feathered crystals that grow on every branch on the coldest, clearest mornings.</p>
        </div>
        <h1>Small games and apps, made with care.</h1>
        <p class="lede">An independent studio making games and apps for Android, iPhone and iPad.</p>
        <div class="btns">{jump}
          <a class="btn btn-ghost" href="mailto:{EMAIL}">Say hello</a>
        </div>
      </div>
      <div class="hero-art" aria-hidden="true">
        <svg viewBox="2 16 60 33" fill="none" stroke-width="0.85" stroke-linecap="round">
          <path class="twig" stroke-width="1.2" d="M4 46H60"/>
          <path class="needle" d="M10 46 15.0 37.3M11.5 43.4 11.1 41.4M13.1 40.6 12.8 39.0"/>
          <path class="needle" d="M19 46 28.5 29.5M20.5 43.4 20.0 40.3M22.1 40.6 21.6 37.9M23.7 37.9 23.3 35.5M25.3 35.1 25.0 33.1M26.9 32.3 26.6 30.8"/>
          <path class="needle" d="M28 46 41.0 23.5M29.5 43.4 28.9 40.3M31.1 40.6 30.5 37.5M32.7 37.9 32.1 34.7M34.3 35.1 33.8 32.3M35.9 32.3 35.5 29.9M37.5 29.5 37.1 27.5M39.1 26.8 38.8 25.1"/>
          <path class="needle" d="M37 46 46.5 29.5M38.5 43.4 38.0 40.3M40.1 40.6 39.6 37.9M41.7 37.9 41.3 35.5M43.3 35.1 43.0 33.1M44.9 32.3 44.6 30.8"/>
          <path class="needle" d="M46 46 52.0 35.6M47.5 43.4 47.1 41.2M49.1 40.6 48.8 38.8M50.7 37.9 50.4 36.4"/>
          <path class="needle" d="M55 46 58.0 40.8M56.5 43.4 56.2 41.9"/>
          <circle class="crystal" cx="41" cy="23.5" r="1.1"/>
        </svg>
      </div>
    </div>
  </div>

  <hr class="rule">

  {shelves}'''
    return page('Huurre Studio — small games and apps, made with care',
                'Huurre Studio is an independent studio making games and apps for Android, iPhone and iPad.',
                '/', None, main)


def game_page(g):
    """A game's page, in the same calm layout as the home page: a hero with
    text beside the game's icon, a compact screenshot gallery, features,
    details, the game's Help (FAQ) and the other games."""
    chips = ''.join(f'<li>{c}</li>' for c in g['chips'])
    gallery = ''.join(
        f'<li><img src="/assets/{g["slug"]}/{f}" width="{w}" height="{h}" alt="{escape(alt)}" loading="lazy"></li>'
        for f, w, h, alt in g['images'] + g['gallery_extra'])
    features = ''.join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in g['features'])
    details = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in g['details'])
    aud = AUDIENCES[g['audience']]
    shelf = section_of(g)
    others = [o for o in shelf['items'] if o is not g]     # more of the same kind: games link games, apps link apps
    more = ''
    if others:
        cards = ''.join(f'''<a class="mini-game" href="/{o["slug"]}/">
          <img src="/assets/{o["slug"]}/icon.png" width="256" height="256" alt="" loading="lazy">
          <span><strong>{o["name"]}</strong><small>{o["subtitle"]}</small></span>
        </a>''' for o in others)
        more = f'''
  <section class="band" aria-labelledby="more-title">
    <div class="wrap">
      <h2 id="more-title">More {shelf["label"].lower()}</h2>
      <div class="mini-games">{cards}</div>
    </div>
  </section>'''
    main = f'''  <div class="hero game-hero">
    <div class="wrap">
      <div>
        <p class="crumbs"><a href="/#{shelf["id"]}">{shelf["label"]}</a> <span aria-hidden="true">/</span> {g["name"]}</p>
        <p class="eyebrow">{g["status"]}</p>
        <h1>{g["name"]}</h1>
        <p class="game-page-sub">{g["subtitle"]}</p>
        <p class="lede">{g["summary"]}</p>
        <ul class="chips chips--plain" aria-label="Highlights">{chips}</ul>
        <div class="btns">
          {badge(g, ' badge-soon--plain')}
          <a class="btn btn-ghost" href="#help">Help &amp; questions</a>
        </div>
      </div>
      <div class="game-art game--{g["slug"]}" aria-hidden="true">
        <img src="/assets/{g["slug"]}/icon.png" width="256" height="256" alt="">
      </div>
    </div>
  </div>

  <section class="band" aria-labelledby="shots-title">
    <div class="wrap">
      <h2 id="shots-title">Screenshots</h2>
    </div>
    <ul class="gallery" tabindex="0" aria-label="{g["name"]} screenshots, scroll sideways for more">{gallery}</ul>
  </section>

  <section class="band" aria-labelledby="about-title">
    <div class="wrap">
      <h2 id="about-title">About the {noun(g)}</h2>
      <div class="grid-3">{features}</div>
      <dl class="details" aria-label="{noun(g).capitalize()} details">{details}</dl>
    </div>
  </section>

  <section class="band" id="help" aria-labelledby="help-title">
    <div class="wrap narrow">
      <h2 id="help-title">Help &amp; questions</h2>
      {faq(g["faq"])}
      <p class="small-print">Still stuck? Email <a href="mailto:{EMAIL}?subject={g["name"].replace(" ", "%20")}">{EMAIL}</a>. Privacy: {g["name"]} is {'an app' if noun(g) == 'app' else 'a game'} for <a href="/privacy/#{aud["anchor"]}">{aud["label"].lower()}</a>.</p>
    </div>
  </section>
{more}'''
    title = f'{g["name"]}: {g["subtitle"]} | Huurre Studio'
    desc = f'{g["name"]}: {unescape(g["subtitle"])}. ' + g['summary']
    return page(title, desc, f'/{g["slug"]}/', g['slug'], main, g['og_image'])


GENERAL_FAQ = [
    ('Where is my progress saved?', '<p>On your device. Our games have no accounts, so progress stays on the phone or tablet you play on, and deleting a game deletes it.</p>'),
    ('Can I play offline?', '<p>Yes. All our games work without an internet connection; ads just don\'t load while you\'re offline.</p>'),
    ('Why are there ads, and can I change them?', '<p>Ads keep our games free. Games for all ages only ever show family-friendly, non-personalised ads. In games for 13 and over, you choose whether ads are personalised: in the game under <strong>Settings → Privacy Choices</strong>, on iPhone under <strong>Settings → Privacy &amp; Security → Tracking</strong>, and on Android under <strong>Settings → Google → Ads</strong>. More in our <a href="/privacy/">privacy policy</a>.</p>'),
    ('Which languages are supported?', '<p>Our games are available in 12 languages (Disc Golf Wilds and our music apps in 13, including Indonesian) and follow your device\'s language. You can also change it in the settings.</p>'),
    ('I found a bug. What should I send?', f'<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with the game\'s name, your phone or tablet model, and what happened. A screenshot helps. We usually reply within a few days.</p>'),
]


def support():
    lists = '\n        '.join(
        f'<h3 id="{s["id"]}-help">{s["label"]}</h3>\n        <ul class="link-list">'
        + ''.join(f'''<li><a href="/{g["slug"]}/#help"><span><strong>{g["name"]}</strong><small>{g["subtitle"]}</small></span>{ICON_ARROW}</a></li>''' for g in s['items'])
        + '</ul>' for s in SECTIONS)
    main = f'''  <div class="doc">
    <div class="wrap">
      <article class="prose">
        <h1>Support</h1>
        <p class="lede">Questions or problems with one of our games or apps? The answers below cover all of them, and each one's page has its own help section.</p>
        <div class="contact-card">
          <div><strong>Email us</strong><p>We read every message and usually reply within a few days.</p></div>
          <a class="btn btn-primary" href="mailto:{EMAIL}">{EMAIL}</a>
        </div>

        <h2 id="common">Common questions</h2>
        {faq(GENERAL_FAQ)}

        <h2 id="game-help">Help for a specific game or app</h2>
        {lists}
      </article>
    </div>
  </div>'''
    return page('Support | Huurre Studio', 'Help with Huurre Studio games and apps: answers to common questions and how to contact us.',
                '/support/', 'support', main)


def privacy():
    rows = ''.join(f'<tr><th scope="row"><a href="/{g["slug"]}/">{g["name"]}</a></th><td><a href="#{AUDIENCES[g["audience"]]["anchor"]}">{AUDIENCES[g["audience"]]["label"]}</a></td>'
                   f'<td>{AUDIENCES[g["audience"]]["ads"]}</td><td>{AUDIENCES[g["audience"]]["ad_id"]}</td></tr>' for g in GAMES)
    apps = [g['name'] for g in GAMES if noun(g) == 'app']
    mic_apps = 'Our music apps (' + ', '.join(apps[:-1]) + ' and ' + apps[-1] + ')' if len(apps) > 1 else 'Our music apps'
    main = f'''  <div class="doc">
    <div class="wrap">
      <article class="prose">
        <h1>Privacy Policy</h1>
        <p class="meta">Updated {UPDATED}</p>
        <p class="lede">The short version: no accounts, no personal information, your data stays on your device, and ads come from Google AdMob. Games for all ages only show child-directed, non-personalised ads. Our music apps can listen through the microphone, but only on your phone: nothing is recorded or sent.</p>

        <h2 id="who-we-are">Who we are</h2>
        <p>Our games and apps are made by Huurre Studio. This policy covers all of them. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

        <h2 id="games">Our games and apps</h2>
        <p>Each is made either for all ages, including children, or for people aged 13 and over. That decides how its ads work:</p>
        <div class="table-scroll">
        <table>
          <thead><tr><th scope="col">Game or app</th><th scope="col">Made for</th><th scope="col">Ads</th><th scope="col">Advertising ID</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
        </div>

        <h2 id="game-data">Your data</h2>
        <p>Your progress, scores, names and settings are stored only on your device. We never receive them, and deleting a game or app deletes them. Our games and apps have no accounts, chat or in-app purchases, and never ask for your name, email, photos or location.</p>

        <h2 id="microphone">Microphone (music apps)</h2>
        <p>{mic_apps} can use your device's microphone so that they can hear the instrument you play: for the tuner, the bend trainer and practising songs on your own instrument. They ask for permission the first time you turn listening on, and work without it (you then play on the screen).</p>
        <p>The sound is analysed on your device, as it happens, only to find which note you play. It is <strong>never recorded, stored or sent</strong> anywhere, not to us and not to anyone else. Listening stops when you leave the screen that uses it. You can take the permission back any time in Android: <strong>Settings → Apps → (the app) → Permissions → Microphone</strong>.</p>

        <h2 id="ads">Ads</h2>
        <p>Our games and apps are free and show ads from Google AdMob, for example between levels, runs or songs, and some games let you choose to watch a short video for a reward. To show and measure ads, Google's ad software sends Google some technical information: your IP address (used to estimate your general region), ad interactions such as an ad being shown or tapped, diagnostic information such as loading times, and a device identifier used to limit repeats and detect ad fraud. It is encrypted in transit and handled under the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>; see also <a href="https://policies.google.com/technologies/partner-sites">how Google uses data from apps</a>. We never sell information.</p>

        <h3 id="all-ages-games">Games for all ages</h3>
        <p>These games are played by children, so every ad request is marked as <strong>child-directed</strong>: ads are never personalised and are limited to content suitable for all ages, and the games don't use your device's advertising ID (the permission is removed from the app). We follow the Google Play Families Policy and design these games to comply with children's privacy laws such as COPPA (USA) and the GDPR (EU/EEA). Google handles this information under its rules for <a href="https://support.google.com/admob/answer/6223431">child-directed ad requests</a>.</p>

        <h3 id="teen-games">Games and apps for 13 and over</h3>
        <p>Ads may be personalised, but only with your consent. Your advertising identifier is used only if you allow tracking. In the EEA, UK and Switzerland, personalised ads are based on your consent; basic ads and fraud prevention on legitimate interest. These games and apps are not directed at children under 13.</p>

        <h2 id="choices">Your choices</h2>
        <ul>
          <li>Play offline: without an internet connection, no ads load and no information is sent.</li>
          <li>In games and apps for 13 and over, change your ad consent any time in the game or app: <strong>Settings → Privacy Choices</strong> (where available).</li>
          <li>Music apps: turn listening off in the app, or take back the microphone permission in Android's settings; everything except listening keeps working.</li>
          <li>iPhone and iPad: turn tracking off in <strong>Settings → Privacy &amp; Security → Tracking</strong>.</li>
          <li>Android: delete or reset your advertising ID in <strong>Settings → Google → Ads</strong> (on some phones <strong>Settings → Privacy → Ads</strong>).</li>
          <li>Uninstalling a game or app removes everything it stored on your device.</li>
        </ul>

        <h2 id="rights">Your rights</h2>
        <p>We don't hold personal information about you, so there is nothing for us to delete. You can ask us about your data any time, or contact your data protection authority. Parents with questions are welcome to <a href="mailto:{EMAIL}">email us</a>.</p>

        <h2 id="changes">Changes</h2>
        <p>If anything changes, we'll update this page and its date.</p>
      </article>
    </div>
  </div>'''
    return page('Privacy Policy | Huurre Studio', 'How Huurre Studio games and apps handle your information.', '/privacy/', 'privacy', main)


def not_found():
    main = '''  <section>
    <div class="wrap">
      <h1>Page not found.</h1>
      <p class="lede">The page you were looking for isn't here.</p>
      <div class="btns"><a class="btn btn-primary" href="/">Back to home</a><a class="btn btn-ghost" href="/#games">See our games</a></div>
    </div>
  </section>'''
    return page('Page not found | Huurre Studio', 'This page does not exist.', '/404.html', None, main)


# Old addresses that moved: each becomes a tiny page that forwards visitors
# (a static site can't send real redirects). Uploading overwrites them.
REDIRECTS = {
    'goat-bash/privacy/index.html': '/privacy/#all-ages-games',
}


def redirect(to):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved | Huurre Studio</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{BASE}{to.split('#')[0]}">
<meta http-equiv="refresh" content="0; url={to}">
</head>
<body><p>This page has moved to <a href="{to}">{BASE}{to}</a>.</p></body>
</html>
'''


def sitemap():
    paths = ['/'] + [f'/{g["slug"]}/' for g in GAMES] + ['/support/', '/privacy/']
    urls = '\n'.join(f'  <url><loc>{BASE}{p}</loc></url>' for p in paths)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n'


def write(rel, text):
    path = SITE / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')
    print('wrote', rel)


if __name__ == '__main__':
    write('index.html', home())
    for g in GAMES:
        write(f'{g["slug"]}/index.html', game_page(g))
    write('support/index.html', support())
    write('privacy/index.html', privacy())
    write('404.html', not_found())
    write('sitemap.xml', sitemap())
    for rel, to in REDIRECTS.items():
        write(rel, redirect(to))
