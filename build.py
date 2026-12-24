"""Builds the CitySchool site twice from one source:
   public/  - separate .html pages, for a web host
   preview/ - one page with #links, for the hosted preview
Run: python3 build.py"""
import html, os, re, shutil
from posts import POSTS
E = html.escape
MAP = 'https://www.google.com/maps/search/?api=1&amp;query='
EMAIL = '<a href="mailto:info@cityschoolmm.com">info@cityschoolmm.com</a>'
tel = lambda n: f'<a href="tel:{n.replace(" ", "")}">{n}</a>'
YGN = '7th Floor, Office Tower 1, Times City, Kamayut, Yangon'
TGI = 'No. 72/9 Kanbawza Street, Yay Aye Kwin Quarter, Taunggyi, Myanmar'

def campus(name, tag, text, img, alt, addr, phones, q, fb, ratio, h='h3'):
    return f'''<article>
<img class="pic" src="img/{img}" alt="{alt}" style="aspect-ratio:{ratio}">
<{h} style="font-size:36px;margin-top:26px">{name}</{h}><p class="tag">{tag}</p><p style="margin-top:10px">{text}</p>
<address><span>{addr}<a class="link" href="{MAP}{q}">Open in Google Maps</a></span><span>{''.join(map(tel, phones))}{EMAIL}{fb}</span></address></article>'''

def campuses(photo, fb=False, h='h3'):
    f = lambda p, n: f'<a href="https://www.facebook.com/{p}">Facebook: CitySchool {n}</a>' if fb else ''
    a = [('yangon.jpg', 'Primary students at their desks at the Yangon campus'), ('timescity.jpg', 'Times City in Yangon at night')][photo]
    b = [('bookday.jpg', 'Students dressed as book characters outside the Taunggyi campus'), ('taunggyi.jpg', 'The Taunggyi campus building')][photo]
    r = ['3/2', '16/7'][photo]
    return '<div class="grid" style="--c:440px;gap:56px 40px">' + campus('Yangon', "The city's heart of learning",
        'Located in the heart of the amazing city of Yangon. Students can enjoy the city life experience in our school.', *a, YGN,
        ['+95 9 786 029 585', '+95 9 786 029 586'], 'Times+City+Office+Tower+1+Kamayut+Yangon', f('cityschoolyangon', 'Yangon'), r, h) + campus('Taunggyi', 'Achieve new heights',
        'Nestled among the serene peaks of Taunggyi, our school in the mountains inspires learning at new heights.', *b, TGI,
        ['+95 9 786 029 589', '+95 9 786 029 588'], 'City+School+Taunggyi+Kanbawza+Street', f('cityschoolmm', 'Taunggyi'), r, h) + '</div>'

STAGES = [
 ('Pre-School', 'Ages 3–5', 'preschool.jpg', 'Three young children reading picture books together', 'In our preschool haven, little ones embark on a magical journey of discovery and gentle guidance that cultivates a joyous introduction to the wonders of early education.'),
 ('Primary', 'Ages 5–11', 'primary.jpg', 'Two smiling primary students', 'In our primary program, young minds bloom with curiosity and thrive in an engaging environment, laying the foundation for lifelong learning.'),
 ('Secondary', 'Ages 11–14', 'secondary.jpg', 'Two students studying with a book and a laptop', 'At our secondary level, students embark on an enriching educational voyage, where rigorous academics meet personal growth, fostering critical thinking and collaboration.'),
 ('IGCSE', 'Ages 14–16', 'igcse.jpg', 'Two IGCSE students in school blazers', 'Our IGCSE program offers a comprehensive curriculum that prepares students for the challenges of higher education.')]
items = lambda xs: ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in xs)
def card(p, big=False, h='h3'):
    return f'''<article class="post{' big' if big else ''}"><img class="pic" src="img/{p['img']}" alt="{E(p['alt'])}"><div><p class="date">{p['date']}</p><{h} {'style="font-size:34px;letter-spacing:0;margin-top:4px"' if h=='h2' else ''}><a href="{{{{{p['slug']}}}}}">{E(p['title'])}</a></{h}><p style="margin-top:10px">{E(p['sum'])}</p></div></article>'''

AGES = [('pre-school', 'Pre-School', (3, 4)), ('primary', 'Primary', range(5, 11)), ('secondary', 'Secondary', range(11, 14)), ('igcse', 'IGCSE', (14, 15, 16))]
PICK = ''.join(f'<div style="--n:{len(r)}"><p>{n}</p><span>' + ''.join(f'<a href="{{{{{k}}}}}" aria-label="Age {i}, {n}">{i}</a>' for i in r) + '</span></div>' for k, n, r in AGES)

HOME = f'''
<section class="hero"><img class="shot" src="img/hero.jpg" alt="Two smiling primary students in Taunggyi campus polo shirts"><div class="w"><div class="txt"><h1>Elevate your children's education</h1>
<p class="lead">Experience a vibrant educational environment that nurtures growth and excellence. Our IGCSE program offers a comprehensive curriculum designed to prepare students for success.</p>
<div class="btns"><a class="btn" href="#programs">Our programs</a><a class="btn line" href="{{{{message}}}}">Send us a message</a></div></div></div></section>
<section class="find" aria-labelledby="find"><div class="w"><h2 id="find">How old is your child?</h2><div class="nums">{PICK}</div></div></section>

<section class="band"><div class="w"><h2 style="margin-bottom:44px">Two campuses, one school</h2>{campuses(0)}</div></section>

<section class="blue band" id="programs"><div class="w">
<div class="split" style="align-items:flex-end;gap:20px 64px"><h2>Comprehensive educational programs for all ages</h2><p>Every student has the potential to excel. Our dedicated teachers and innovative teaching methods ensure that each student receives the individual attention they need to thrive.</p></div>
<div class="ages">{''.join(f'<button type="button" aria-pressed="false"><b>{s[0]}</b>{s[1]}</button>' for s in STAGES)}</div>
{''.join(f'<div class="stage" id="{n.lower()}"><img class="pic" src="img/{i}" alt="{a}"><div><h3>{n}</h3><p>{t}</p><a class="btn white" href="{{{{academics}}}}">See academics</a></div></div>' for n, _, i, a, t in STAGES)}
</div></section>

<section class="band"><div class="w split"><div><h2>We offer the Cambridge IGCSE program</h2>
<p class="mt">At CitySchool, we believe in nurturing the unique talents and abilities of each student. Our IGCSE program provides a well-rounded education that not only focuses on academic excellence but also promotes personal growth and development.</p>
<img src="img/p-cambridge.png" alt="Cambridge Assessment International Education, Cambridge International School" style="width:300px;margin-top:36px"></div>
<div class="panel">{items([('International recognition', 'IGCSE provides a consistent and globally accepted framework for secondary education.'), ('Broad and balanced curriculum', "It aims to develop students' critical thinking, problem-solving skills, and subject knowledge.")])}<a class="link" href="{{{{academics}}}}">Learn more about IGCSE</a></div></div></section>

<section class="band" style="padding-top:0"><div class="w"><img class="pic" src="img/teacher.jpg" alt="A teacher watches a student write on the whiteboard" style="height:clamp(280px,40vw,520px);object-position:50% 32%">
<h2 style="margin:48px 0 36px">Reasons to choose us</h2><div class="grid" style="--c:250px">{items([('Medium-sized classrooms', 'We have 15–20 students per class on the IGCSE program, so students get one-to-one interaction with their teachers.'), ('Experienced teachers', 'All our teachers are subject specialists with a passion for their respective fields.'), ('Flexible programs', 'We have different course durations available, depending on student needs.'), ('Tailored support', 'Dedicated professional care and support teams are always available for help and advice.')])}</div></div></section>

<section class="navy band"><div class="w split"><div class="duo"><img class="pic" src="img/science.jpg" alt="Student looking through a microscope" style="aspect-ratio:4/5"><img class="pic" src="img/lab.jpg" alt="Students in lab coats working with samples" style="aspect-ratio:2/3"></div>
<div><h2>Science and experiments</h2><p class="mt">We are proud to offer a robust science curriculum that emphasizes hands-on experimental learning, allowing students to connect classroom theories with real-world scientific phenomena.</p><p class="gold-t">State-of-the-art facilities<br>Expert guidance</p></div></div></section>

<section class="band"><div class="w"><h2 style="margin-bottom:44px">Beyond the classroom</h2><div class="grid" style="--c:320px">
<article><img class="pic" src="img/art.jpg" alt="Student mixing paint at an art table" style="aspect-ratio:1;margin-bottom:22px"><h3>Arts and craft</h3><p>Essential for personal development and cultural appreciation. Students get the tools and opportunities to express themselves creatively, think critically, and appreciate the artistic heritage in our community and beyond.</p></article>
<article><img class="pic" src="img/music.jpg" alt="Two students practising the ukulele" style="aspect-ratio:1;object-position:88% 50%;margin-bottom:22px"><h3>Music</h3><p>Learning to play an instrument or to understand music theory enhances students' cognitive abilities and fosters discipline, teamwork, and cultural appreciation.</p></article>
<article><img class="pic" src="img/pe.jpg" alt="Four students with badminton rackets" style="aspect-ratio:1;object-position:40% 50%;margin-bottom:22px"><h3>Physical education</h3><p>By integrating physical activity into daily routines, we aim to instill a love for fitness and a recognition of its benefits for mental and physical health.</p></article></div></div></section>

<section class="sky band"><div class="w"><div class="split top"><h2>Future career pathways and university programs</h2><div><p>Our career path program prepares students for success in their chosen fields. With a focus on practical skills and real-world experience, students gain the knowledge and confidence they need to excel.</p><p class="mt"><strong>Experienced counselors.</strong> Our experienced faculty provides personalized support and mentorship to help you succeed.</p><a class="link" style="margin-top:12px" href="{{{{pathways}}}}">Learn more about pathways</a></div></div>
<div class="partners"><p>We collaborate with 100+ leading universities and agencies</p><img src="img/p-acumen.png" alt="Acumen International College"><img src="img/p-kings.png" alt="Kings Education for Life"><img src="img/p-cambridge.png" alt="Cambridge International School" style="height:66px"></div></div></section>

<section class="yellow band"><div class="w"><h2 style="font-size:clamp(32px,3.4vw,42px)">What parents of our students say</h2>
<blockquote lang="my">“အရင်ကကြောက်တတ်တဲ့ကလေးက အခုဆိုရင်ကနေတာများ ကိုယ်ကကြည့်ပြီးတော့ မျက်ရည်တောင်ဝဲတယ်။ ဒီလိုမျိုးတိုးတက်လာတော့ ကိုယ့်သားလေးဒီလိုမှဖြစ်လာပါ့မလား၊ လူတောမှ တိုးပါ့မလား ဆိုပြီး စိုးရိမ်စိတ်ရှိခဲ့တာ။ အခုတော့ သူက ပွဲတိုင်းဆို ထိပ်ဆုံးက ကတယ်။”</blockquote>
<a class="btn" href="https://fb.watch/pmHPXhcDB2/"><svg aria-hidden="true" width="16" height="18" viewBox="0 0 16 18"><path d="M1 1l14 8-14 8z" fill="currentColor"/></svg>Watch the video</a></div></section>

<section class="band"><div class="w"><div class="row"><h2>News and resources</h2><a class="link" href="{{{{blogs}}}}">Read all blogs</a></div>
<div class="split top" style="gap:48px 56px">{card(POSTS[0], True)}<div class="side">{card(POSTS[1])}{card(POSTS[2])}</div></div></div></section>'''

SUBJ = 'English,Mathematics,Science,Social Studies,Myanmar,Chinese,ICT,History,Geography,Music,PE &amp; Health,PSHE,Life Skills,IQ &amp; EQ,Moral Education,Other Languages'.split(',')
ACAD = f'''
<section class="blue band"><div class="w split"><div><h1>Our academic programs</h1><p class="lead mt">The Cambridge IGCSE curriculum offers a variety of routes for learners with a wide range of abilities, including those whose first language is not English.</p></div>
<img class="pic" src="img/blocks.jpg" alt="A preschool student building a tower of blocks" style="aspect-ratio:4/3"></div></section>
<section class="yellow band"><div class="w"><div class="row"><div><h2>Admissions are open</h2><p class="lead" style="margin-top:14px">We are accepting students, and now is the best opportunity to enroll.</p></div><a class="btn" href="{{{{message}}}}">Ask about admission</a></div>
<div class="grid" style="--c:250px">{items([('Pre-School, ages 3–5', 'A nurturing and stimulating environment for the earliest learners, laying the foundation for future academic success.'), ('Primary, ages 5–11', 'A dynamic and engaging educational experience for young learners, focusing on a well-rounded curriculum.'), ('Secondary, ages 11–14', 'Designed to inspire and challenge students as they navigate the critical years of adolescence.'), ('IGCSE, ages 14–16', 'A deep understanding of subjects, with critical thinking and practical skills, in a well-rounded education.')])}</div></div></section>
<section class="band"><div class="w"><div class="split"><img class="pic" src="img/preschool.jpg" alt="Three young children reading picture books together" style="aspect-ratio:4/3"><div><h2>Childhood is our passion</h2><p class="mt">Our preschool is where curiosity meets creativity in a nurturing environment designed for our youngest learners. Our dedicated team of educators is committed to cultivating a love for learning through play and exploration.</p></div></div>
<div class="grid mt2" style="--c:250px">{items([('Play to learn', 'Interactive, play-based learning fosters creativity, critical thinking, and a lifelong love for knowledge.'), ('Easy to learn', 'Interactive activities engage young learners and make education easy and enjoyable.'), ('Professional educators', 'A team of dedicated professional educators ensures a top-notch and personalized educational experience.'), ('Sports program', 'A diverse range of activities instills teamwork and a passion for an active lifestyle.')])}</div></div></section>
<section class="navy band"><div class="w split"><div><h2>Age-appropriate activities</h2><p class="mt">We provide activities tailored to each child's developmental stage, from toddlers to pre-teens. Our engaging curriculum, led by experienced educators, fosters a love for learning through play-based exploration and structured lessons.</p></div><img class="pic" src="img/music.jpg" alt="Two students practising the ukulele" style="aspect-ratio:3/2"></div></section>
<section class="band" id="subjects"><div class="w"><h2>Our subjects</h2><ul class="subjects">{''.join(f'<li>{s}</li>' for s in SUBJ)}</ul></div></section>
<section class="sky band" id="pathways"><div class="w"><h2>Pathways after Cambridge IGCSE</h2><p class="lead mt">We provide a wide range of teaching support and resource materials for each Cambridge IGCSE subject.</p>
<div class="grid mt2" style="--c:320px">{items([('A-Levels', 'A two-year program that provides in-depth study of chosen subjects. A-Levels are widely recognized by universities around the world and serve as a common pathway to higher education.'), ('Foundation programs', 'Offered by universities, these programs provide additional academic support and preparation for entry into degree programs.'), ('Direct university entry', 'Some students may be eligible for direct entry based on their IGCSE results and other criteria set by the universities. This is more common in certain countries or for specific programs.'), ('Advanced Placement (AP) courses', 'In some regions, students may take AP courses, which are similar to A-Levels. Successful completion of AP exams can earn college credit and contribute to university admission.'), ('IB Diploma', 'An internationally recognized program that emphasizes a broad and balanced education. It is offered in many countries and is accepted by universities globally.'), ('SAT/ACT exams', 'Some universities, especially in the United States, may require or consider SAT or ACT scores. Students may choose to take these exams to enhance their university applications.')])}</div></div></section>'''

teacher = lambda n, r, i: f'<article><div class="face"><img src="img/{i}.png" alt="{n}"></div><h3>{n}</h3><p style="margin-top:4px">{r}</p></article>'
photo = lambda i, a, c, p='50%': f'<figure style="margin:0"><img class="pic" src="img/{i}.jpg" alt="{a}" style="aspect-ratio:4/3;object-position:{p}"><figcaption style="margin-top:12px;font-weight:600">{c}</figcaption></figure>'
ABOUT = f'''
<section class="yellow band" style="padding-top:40px"><div class="w split"><div><h1>About us</h1><p class="lead mt">We started with a dream that all children deserve quality education in a fun community that nurtures them.</p></div>
<img class="pic" src="img/bookday.jpg" alt="Students dressed as book characters outside City School Taunggyi" style="aspect-ratio:3/2;flex-basis:560px"></div></section>
<section class="navy band"><div class="w split top"><div><h2>Our mission</h2><p class="mt">Our mission is to provide a world-class education to our students through the International General Certificate of Secondary Education (IGCSE) curriculum. We believe in inspiring and empowering our students to become lifelong learners and global citizens who are confident, independent, and responsible.</p></div>
<ul class="goals"><li>Foster a love of learning in every student through a challenging, engaging, and well-rounded academic program.</li><li>Foster a culture of collaboration, communication, and creativity, both within the school and within the wider community.</li><li>Provide a safe, welcoming, and inclusive environment for all students, regardless of their background or ability.</li></ul></div></section>
<section class="band"><div class="w split"><img class="pic" src="img/founder.jpg" alt="San Zaw Htet speaking into a microphone" style="aspect-ratio:1;flex-basis:380px"><div><h2>Our founder, San Zaw Htet</h2><p class="tag">B.Sc (Hons) Information Technology Management in Business</p>
<p class="mt">San is a seasoned leader and cultivated education counsellor. He is a proud graduate of Northumbria University with a degree in Information Technology Management. Prior to launching City School in Taunggyi, he founded Acumen International College and Intel-Bridge Education Consultancy in Yangon.</p><p class="mt">He is passionate about delivering quality education to students as well as providing them with pathways towards their dream careers.</p></div></div></section>
<section class="band" style="padding-top:0"><div class="w"><h2>Meet our teachers</h2><p class="lead mt" style="margin-bottom:40px">Our hardworking, certified faculty and staff come together to provide the best educational services.</p>
<div class="grid">{teacher('Seamus O Corragain', 'Secondary teacher', 'seamus')}{teacher('Janfaye Capinpin', 'Primary homeroom teacher', 'janfaye')}{teacher('Gerald Capinpin', 'Secondary teacher', 'gerald')}</div></div></section>
<section class="sky band"><div class="w"><h2>Our school, our team, our triumph</h2><p class="lead mt" style="margin-bottom:40px">Led by visionary administrators, our faculty works collaboratively to create a positive and inclusive environment that nurtures the academic and personal growth of every student.</p>
<div class="grid">{photo('staff', 'Two staff members holding school leaflets', 'Staff conference')}{photo('faculty', 'Faculty members posing in front of balloons', 'Faculty party')}{photo('thadingyut', 'Staff in traditional dress at the Thadingyut festival', 'Thadingyut party')}</div></div></section>'''

field = lambda i, l, t='text', r='', c='', a='': f'<label{" class=full" if c else ""}>{l}<input id="{i}" name="{i}" type="{t}" autocomplete="{a or "off"}"{" required" if r else ""}></label>'
CONT = f'''
<section class="yellow band" id="message" style="padding-top:40px"><div class="w split top"><div><h1>Contact us</h1><p class="lead mt">Send us inquiries regarding admission and program details. Our representative will contact you soon.</p>
<p class="mt">You can also write to {EMAIL} or call either campus.</p></div>
<form style="flex-basis:520px">{field('name', 'Name', r=1, a='name')}<label>Campus<select id="campus" name="campus"><option>Yangon</option><option>Taunggyi</option></select></label>{field('email', 'Email', 'email', 1, a='email')}{field('phone', 'Phone (optional)', 'tel', a='tel')}{field('course', 'Course of study (optional)', c=1)}
<label class="full">Message<textarea id="msg" name="message" required></textarea></label><button class="btn full" type="submit">Prepare my message</button>
<div class="full done" hidden tabindex="-1" role="status"><strong>Your message is ready, but not sent yet.</strong><span>Open it in your email app and press send, or copy it and email it to info@cityschoolmm.com.</span><pre></pre><span class="btns" style="margin:0"><a class="btn" href="mailto:info@cityschoolmm.com">Open in email app</a><button class="btn line" type="button">Copy message</button></span></div></form></div></section>
<section class="band" id="campuses"><div class="w"><h2 style="margin-bottom:44px">Our campuses</h2>{campuses(1, True)}</div></section>'''

BLOGS = f'''
<section class="sky band" style="padding-block:56px"><div class="w"><h1>Blogs</h1><p class="lead mt">Read our latest news and activities.</p></div></section>
<section class="band"><div class="w"><div class="split top" style="gap:48px 56px">{card(POSTS[0], True, 'h2')}<div class="side">{card(POSTS[1])}{card(POSTS[2])}</div></div>
<div class="grid" style="--c:400px;margin-top:72px">{card(POSTS[3])}{card(POSTS[4])}</div></div></section>'''

def post(p):
    g = f'<h2>Photos</h2><div class="shots">{"".join(f"""<img src="img/{i}" alt="{a}" loading="lazy">""" for i, a in p['shots'])}</div>' if p['shots'] else ''
    return f'''<article class="band"><div class="art"><a class="link" href="{{{{blogs}}}}">All blogs</a><h1 style="font-size:clamp(36px,5vw,60px);margin:14px 0 18px">{E(p['title'])}</h1><p class="date">{p['date']}, by {p['by']}. Filed under {', '.join(p['tags'])}.</p>
<img class="pic" src="img/{p['img']}" alt="{E(p['alt'])}">{p['en']}<h2 lang="my" style="line-height:1.6">မြန်မာဘာသာ</h2><div lang="my">{p['my']}</div>{g}</div></article>'''

PAGES = [('home', 'index.html', 'CitySchool', HOME), ('academics', 'academics.html', 'Academics', ACAD), ('about', 'about.html', 'About us', ABOUT), ('contacts', 'contacts.html', 'Contacts', CONT), ('blogs', 'blogs.html', 'Blogs', BLOGS)] + [(p['slug'], p['slug'] + '.html', p['title'], post(p)) for p in POSTS]
SUB = {'pre-school': 'home', 'primary': 'home', 'secondary': 'home', 'igcse': 'home', 'programs': 'home', 'subjects': 'academics', 'message': 'contacts', 'pathways': 'academics', 'campuses': 'contacts'}
NAV = [('academics', 'Academics'), ('about', 'About us'), ('blogs', 'Blogs'), ('contacts', 'Contacts')]
def header(cur):
    link = lambda k, n: f'<a href="{{{{{k}}}}}"{" aria-current=page" if k == cur else ""}>{n}</a>'
    calls = lambda n, a: f'<span>{n} {tel(a)}</span>'
    ages = ''.join(f'<a class="age" href="{{{{{x[0].lower()}}}}}"><img src="img/{x[2]}" alt=""><span><b>{x[0]}</b>{x[1]}</span></a>' for x in STAGES)
    return f'''<header class="head"><div class="w"><a class="mark" href="{{{{home}}}}"><img src="img/shield.png" alt=""><span>CitySchool</span></a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav"><span>Menu</span><i aria-hidden="true"></i></button>
<nav id="nav" aria-label="Main"><div class="l">{link('home', 'Home')}<div class="drop"><button type="button" aria-expanded="false" aria-controls="pan">Academics<svg aria-hidden="true" width="12" height="8" viewBox="0 0 12 8"><path d="M1 1.5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
<div class="pan" id="pan"><div class="in"><div class="cards">{ages}</div><div class="more">{link('academics', 'Our academic programs')}<a href="{{{{subjects}}}}">Subjects</a><a href="{{{{pathways}}}}">Pathways after IGCSE</a></div></div></div></div>{link('about', 'About us')}</div>
<div class="r">{link('blogs', 'Blogs')}{link('contacts', 'Contacts')}<a class="btn gold" href="{{{{message}}}}">Ask about admission</a></div>
<div class="calls">{calls('Yangon', '+95 9 786 029 585')}{calls('Taunggyi', '+95 9 786 029 589')}</div></nav></div></header>'''
FOOT = f'''<footer class="navy band" style="padding-bottom:0"><div class="w"><div class="cta"><div><h2>Send us your inquiries</h2><p class="lead" style="margin-top:18px">We are always delighted to answer your questions!</p></div><a class="btn gold" href="{{{{message}}}}">Contact us</a></div>
<div class="foot grid"><div><p class="logo" style="margin:0;font-size:26px"><img src="img/shield.png" alt="" style="width:40px">CitySchool</p><p style="margin-top:16px">Empowering futures, igniting minds, and building tomorrow in the heart of the urban pulse!</p></div>
<div><h3>Quick links</h3>{''.join(f'<a href="{{{{{k}}}}}">{n}</a>' for k, n in NAV)}</div><div><h3>Campuses</h3><a href="{{{{campuses}}}}">Yangon campus</a><a href="{{{{campuses}}}}">Taunggyi campus</a></div>
<div><h3>Facebook</h3><a href="https://www.facebook.com/cityschoolyangon">CitySchool Yangon</a><a href="https://www.facebook.com/cityschoolmm">CitySchool Taunggyi</a></div></div><p class="copy">City School Education Company Limited. Copyright © 2025</p></div></footer>'''
FONT = 'https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&amp;family=Gabarito:wght@500;600;700&amp;family=Noto+Sans+Myanmar:wght@400;500&amp;display=swap'
def doc(title, desc, body): return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{E(title)}</title>
{desc}
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="img/shield.png">
<link rel="stylesheet" href="{FONT}">
<link rel="stylesheet" href="style.css">
</head>
<body>
{body}
<script src="site.js"></script>
</body>
</html>
'''
for d in ('public', 'preview'): shutil.rmtree(d, ignore_errors=True)
for d in ('public', 'preview'): shutil.copytree('web', d)
files = {k: f for k, f, *_ in PAGES}
multi = lambda s: re.sub(r'\{\{([\w-]+)\}\}', lambda m: f'{files[SUB[m[1]]]}#{m[1]}' if m[1] in SUB else files[m[1]], s)
single = lambda s: re.sub(r'\{\{([\w-]+)\}\}', r'#\1', s)
for k, f, t, b in PAGES:
    desc = '<meta name="description" content="CitySchool is a Cambridge IGCSE school in Yangon and Taunggyi, Myanmar, for ages 3 to 16.">'
    cur = 'blogs' if k.startswith('blog') else k
    open(f'public/{f}', 'w').write(multi(doc(t if k == 'home' else t + ' | CitySchool', desc, header(cur) + f'<main>{b}</main>' + FOOT)))
views = ''.join(f'<main id="{k}" data-view{"" if k == "home" else " hidden"}>{b}</main>' for k, _, _, b in PAGES)
desc = '<meta name="claude:search" content="School website for CitySchool, a Cambridge IGCSE school with campuses in Yangon and Taunggyi. Visitors browse programs by age, subjects, teachers, blog posts and campus contacts, and prepare an inquiry. Navy bar with collar stripes, a large student photo on sky blue, and a yellow row of ages to pick from. Also: school homepage, education site.">'
open('preview/index.html', 'w').write(single(doc('CitySchool website', desc, header('home') + views + FOOT)))
print(len(PAGES), 'pages')
p = 'preview/index.html'; s = open(p).read()
open(p, 'w').write(s.replace('</body>', open('preview-state.html').read() + '</body>'))
