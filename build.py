#!/usr/bin/env python3
"""Generate the English and Arabic pages of the portfolio site."""
import os, re, json, html

ROOT = os.path.dirname(os.path.abspath(__file__))
PHOTO = "/images/ammar.jpg" if os.path.exists(os.path.join(ROOT, "images", "ammar.jpg")) else None

WA = "https://wa.me/201116290728"
MAIL = "mailto:3mmarysalem@gmail.com"

EN = dict(
    lang="en", dir="ltr", other="/ar/", other_label="AR", other_name="العربية",
    title="Ammar Salem — Performance Media Buyer | Egypt & Saudi Arabia",
    desc="Performance media buyer in Egypt. EGP 13M in sales in 3 months, 47x ROAS and SAR 7.7M for a Saudi client, EGP 2.28M in 90 days. Meta, TikTok, Google, LinkedIn and Snapchat.",
    og="/og.jpg",
    nav=[("about", "About"), ("experience", "Experience"), ("cases", "Case studies"),
         ("accounts", "Accounts"), ("approach", "Approach"), ("faq", "FAQ"), ("contact", "Contact")],
    cta="Let's talk",
    hero=dict(
        eyebrow="Performance Media Buyer · Egypt & Saudi Arabia",
        h1a="Ammar", h1b="Salem",
        role="6th of October City, Giza — Egypt",
        lead="I run paid media for e-commerce and lead-generation brands in Egypt and Saudi Arabia: tracking, creative testing and scaling, done hands-on inside the account.",
        b1="See the case studies", b2="WhatsApp me", b3="Download CV",
        badge="Open to freelance projects",
        photo_note="Photo slot — ready for your portrait",
    ),
    kpis=[("EGP 13M", "Sales in 3 months"), ("47x", "ROAS — Saudi market"),
          ("SAR 7.7M", "Sales from one account"), ("EGP 2.28M", "Sportswear in 90 days")],
    marquee="EGP 13M in 3 months · 47x ROAS · SAR 7.7M · EGP 2.28M in 90 days · Meta · TikTok · Google · LinkedIn · Snapchat ·",
    about=dict(
        num="01", label="About", title="Six years in marketing|paid media since 2022",
        p=["I'm a performance media buyer based in 6th of October City, Egypt. Six years in marketing, with paid media since 2022 across Meta, TikTok, Google, LinkedIn and Snapchat — for e-commerce and lead-generation brands in Egypt and Saudi Arabia.",
           "Most of the work is structure. Tracking that actually reports purchases, campaigns separated so each one proves something, creative tested in small batches instead of guessed, and budget moved every day toward whatever is returning money. I've built that from scratch on accounts that started with nothing: no pixel history, no audience, no team.",
           "The results I'm proudest of aren't one good week. A watch brand from zero to EGP 13M in sales in three months. A Saudi campaign at 47x ROAS and SAR 7.7M in sales. A sportswear brand at EGP 2.28M in 90 days."],
        facts=[("Based in", "6th of October City, Giza, Egypt"), ("Focus", "E-commerce & lead generation"),
               ("Markets", "Egypt · Saudi Arabia · GCC"),
               ("Platforms", "Meta · TikTok · Google · LinkedIn · Snapchat"),
               ("Available for", "Freelance projects & full-time roles")],
        quote="Treat every ad budget as a high-yield investment, not an expense.",
        chips_title="What I work with",
        chips=["Meta Ads", "TikTok Ads", "Google Ads", "Performance Max", "LinkedIn Ads", "Snapchat Ads",
               "Pixel & CAPI", "GA4", "Data Studio", "Excel reporting", "A/B testing", "CRO",
               "Budget scaling", "Team leadership"],
    ),
    exp=dict(num="02", label="Experience", title="Where I've worked",
             items=[
                 ("Since Feb 2026", "Marketing team leader",
                  "Paid media across platforms: budget allocation, audience targeting, creative testing and performance reporting."),
                 ("Since Mar 2025", "Media buyer — Saudi market, remote",
                  "Remote paid campaigns for Saudi clients, including the 47x ROAS campaign that generated SAR 7.7M in sales. Budgets scaled on ROAS, CPC and CTR data."),
                 ("Since Dec 2024", "Media buyer — real-estate lead generation",
                  "Meta and TikTok lead-generation campaigns, plus market research to support the sales pipeline."),
                 ("Since Sep 2022", "Junior media buyer — agency, multi-account",
                  "Meta and TikTok campaigns across multiple client accounts. Built a watch e-commerce brand from scratch to EGP 13M in three months and delivered EGP 2.28M for a sportswear brand in 90 days."),
                 ("Since May 2019", "Social media specialist",
                  "Social content and early paid campaigns — the foundation for the media buying work that came after."),
             ],
             edu_title="Education & training",
             edu=[("Minufiya University", "Bachelor of Business Administration, Faculty of Commerce — Marketing major."),
                  ("AmCham Egypt", "Digital Marketing Specialization (Marketing Professional). Performance media buying courses with Ahmed Sobhi, P-Shift and E-Gulf. Internships at Faisal Islamic Bank (2022) and GASTEC (2021).")]),
    cases_title=dict(num="03", label="Case studies", title="Five accounts, five outcomes",
                     lead="Every number below comes from an account I worked in. Industries only — no client names."),
    cases=[
        dict(num="01", industry="E-commerce · Watches & accessories", market="Egypt",
             title="From zero to EGP 13M in three months",
             role="Media buyer on a brand-new launch account",
             kpis=[("EGP 13M", "sales in 3 months"), ("EGP 8.8M+", "cumulative revenue by stage two"), ("90", "days")],
             challenge="A brand-new watch store with no purchase history, no pixel data and no audience. Every pound of budget had to prove itself from the first week, and there was no existing customer base to fall back on.",
             approach=["Tracking first: pixel and conversion events set up and checked before the first campaign went live, so orders were attributed from day one.",
                       "Order volume and revenue reviewed daily, not weekly, so a bad day was corrected the next morning.",
                       "Creatives tested in small batches — only the combinations that held their numbers moved into scaling.",
                       "Budget pushed toward what was selling, product by product, instead of being split evenly across the catalogue."],
             result="EGP 13M in sales inside three months, with more than EGP 8.8M in cumulative revenue already tracked by the second stage of the scale-up. Growth held week after week instead of spiking once and dropping.",
             takeaway="On a launch account the tracking and the daily habit matter more than the first creative.",
             shots=[("/images/watch1.jpg", "Stage 1 — daily order snapshot in the first weeks"),
                    ("/images/watch2.jpg", "Stage 2 — revenue and order trends during the scale-up"),
                    ("/images/watch3.jpg", "Stage 3 — order performance checked from mobile")]),
        dict(num="02", industry="E-commerce · Saudi market", market="Saudi Arabia",
             title="47x ROAS and SAR 7.7M for a Saudi client",
             role="Media buyer — remote, Saudi account",
             kpis=[("47x", "ROAS"), ("SAR 7.7M", "in sales"), ("Remote", "cross-market account")],
             challenge="Running a Saudi account from Cairo: a different audience, different buying habits, and a client who measures spend in riyals returned, not in impressions.",
             approach=["Budgets scaled campaign by campaign on ROAS, CPC and CTR instead of one account-wide increase.",
                       "Daily trend checks on the key metrics, so a drop was caught while it was still small.",
                       "Reporting built around what the client could act on: where the money went and what came back."],
             result="A 47x ROAS campaign that generated SAR 7.7M in sales for the Saudi client.",
             takeaway="A cross-market account works when the numbers decide the budget, not the habits from your home market.",
             shots=[("/images/saudi.jpg", "Daily trend tracking across the key metrics — Saudi account")]),
        dict(num="03", industry="E-commerce · Sportswear & apparel", market="Egypt",
             title="EGP 2.28M in 90 days for a sportswear brand",
             role="Media buyer — agency, multi-account",
             kpis=[("EGP 2.28M", "in sales"), ("90", "days"), ("Meta + TikTok", "platforms")],
             challenge="Apparel sells on creative and speed. The audience was young and living on TikTok, and scaling too fast risked burning the budget on the wrong creative.",
             approach=["Account-level tracking through the scaling phase to decide where the budget goes next, campaign by campaign.",
                       "Order trends reviewed by day and by creative, to see what actually converted rather than what looked good.",
                       "Budget shifted in real time instead of waiting for the weekly report."],
             result="EGP 2.28M in sales in 90 days, with budget concentrated on the creatives that were converting.",
             takeaway="On apparel, the creative is the targeting.",
             shots=[("/images/sportswear.jpg", "Sales tracker — order trends across the campaign")]),
        dict(num="04", industry="Local cosmetics & skincare", market="Egypt",
             title="Fixing the tracking before spending more",
             role="Media buyer — account and tracking",
             kpis=[("91.6K", "total users"), ("3.2K", "new users"), ("EGP 93.3K", "tracked revenue")],
             challenge="The brand could see how much was spent, but not who was actually buying. Without that, increasing the budget would have been guesswork.",
             approach=["Rebuilt tracking around GA4 so purchases and users were attributed properly.",
                       "Broadened targeting based on real user behaviour instead of assumptions.",
                       "Kept testing creatives against the new data before increasing spend."],
             result="For the reported period: 91.6K total users, 3.2K new users and EGP 93.3K in tracked revenue — and a picture of the account that could actually be acted on.",
             takeaway="Better tracking is what makes deliberate audience expansion possible.",
             shots=[("/images/cosmetics.jpg", "GA4 — users, new users and tracked revenue")]),
        dict(num="05", industry="E-commerce · Cosmetics", market="Egypt",
             title="From 40 units a month to EGP 341K in one month",
             role="Media buyer — account and tracking",
             kpis=[("EGP 610,452", "tracked sales, Mar–Dec 2026"), ("940", "orders"),
                   ("341,774", "best month — April")],
             challenge="An Egyptian cosmetics brand starting from zero: around 40 units a month, after more than one agency had already tried. The product was not the problem. The account was spending without knowing who was buying or where the orders came from.",
             approach=["Tracking first: purchase events and order values fixed in GA4 and checked before any budget went up.",
                       "The account split into prospecting and retargeting, each ad set testing one idea so it was clear which one worked.",
                       "Targeting widened on the behaviour of people who actually bought, not on guesses.",
                       "Creatives published in small batches — whatever held its numbers took the budget.",
                       "Daily review instead of weekly, so a bad day was corrected the next morning.",
                       "Orders arriving in messages turned into real orders instead of ending in a question."],
             result="The account moved from 40 units a month to EGP 341,774 in tracked sales in April, its strongest month: 515 orders at roughly EGP 664 per order. Over the whole period it tracked EGP 610,452 from 940 orders and 24,530 site users, with about 75% of sales coming from paid social. A large share of orders came through messages, so the GA4 figure is the floor, not the whole picture.",
             takeaway="Tracking before spend: an account that does not know who is buying turns every pound of budget into a guess. And once it grows, the ceiling moves to the creative, not the targeting.",
             table=[("March 2026, from 9 March", "EGP 248,253", "397"),
                    ("April 2026", "EGP 341,774", "515"),
                    ("May 2026", "EGP 20,425", "28"),
                    ("Total, 9 Mar – 14 Dec 2026", "EGP 610,452", "940")],
             shots=[]),
    ],
    gallery=dict(num="04", label="Evidence", title="Inside the accounts",
                 lead="Ten screenshots straight from Ads Manager and GA4. Click any one to open it full size.",
                 items=[
                     ("/images/perfumes.jpg", "Fragrances & perfumes — weekly breakdown by ad set"),
                     ("/images/skincare.jpg", "Personal care & skincare — creative testing"),
                     ("/images/home.jpg", "Home & living — campaign view in Ads Manager"),
                     ("/images/footwear.jpg", "Footwear & youth fashion — account view during scaling"),
                     ("/images/saudi.jpg", "Saudi market — daily analytics trends"),
                     ("/images/watch1.jpg", "Luxury watches — stage 1 order tracker"),
                     ("/images/sportswear.jpg", "Sportswear — sales tracker, order trends"),
                     ("/images/watch2.jpg", "Luxury watches — stage 2 revenue data"),
                     ("/images/watch3.jpg", "Luxury watches — stage 3, mobile check"),
                     ("/images/cosmetics.jpg", "Local cosmetics & skincare — GA4 analytics"),
                 ]),
    approach=dict(num="05", label="Method", title="How I work",
                  lead="Five steps, in this order. Skipping the first one is why most accounts stall.",
                  steps=[
                      ("01", "Tracking before spend", "Pixel, CAPI and GA4 events verified before a pound goes out. If the numbers lie, every decision after them is wrong."),
                      ("02", "Structure the account", "Campaigns and ad sets separated so each one answers a question, and budget mapped to what each part is meant to prove."),
                      ("03", "Test creative, not guesses", "Hooks, formats and audiences tested in small controlled batches. Only proven combinations get real budget."),
                      ("04", "Scale on data", "Budget moved campaign by campaign on ROAS, CPC and CTR — checked daily, not weekly."),
                      ("05", "Report and repeat", "A weekly report on what was spent, what came back, and the next three actions."),
                  ]),
    faq=dict(num="06", label="FAQ", title="Questions I get asked", items=[
        ("Which platforms do you work on?",
         "Meta, TikTok, Google (including Performance Max), LinkedIn and Snapchat. The mix depends on where the buyer actually is, not on what is trending."),
        ("Do you work outside Egypt?",
         "Yes. I've run accounts for clients in Egypt and Saudi Arabia, remotely. The 47x ROAS campaign on this page was a Saudi account run from Cairo."),
        ("What budget do I need to start?",
         "I usually work with brands spending EGP 30,000 a month on ads or more. Below that the data comes too slowly to optimise properly, and I'd rather point you to someone who fits better than take the retainer."),
        ("Do you set up tracking?",
         "Yes — pixel and CAPI setup, GA4 events, and reporting that turns them into decisions. Tracking is the first thing I check in any account, mine or yours."),
        ("How do you report?",
         "A weekly report: spend, revenue, ROAS, CPC and CTR by campaign, plus what I'm changing next week. No forty-page decks."),
        ("How do we start?",
         "Send a message on WhatsApp with what you sell and what you spend on ads. If your account is already running, I'll look at it and give you three points on what I'd fix — free, one call."),
    ]),
    contact=dict(num="07", label="Contact", title="Let's talk about your account",
                   lead="Send a message on WhatsApp with what you sell and what you spend on ads. I answer in Arabic or English.",
                   b1="WhatsApp · +20 111 629 0728", b2="3mmarysalem@gmail.com", b3="Download CV",
                   meta=["6th of October City, Giza, Egypt", "Remote across Egypt & Saudi Arabia", "Freelance projects & full-time roles"],
                   quote="Treat every ad budget as a high-yield investment, not an expense."),
    footer_left="Performance · Strategy · Growth",
    cv="/cv/Ammar-Salem-CV.pdf",
    menu_label="Menu", close_label="Close",
    img_alt_prefix="Ammar Salem — ",
)

AR = dict(
    lang="ar", dir="rtl", other="/", other_label="EN", other_name="English",
    title="عمار سالم — Performance Media Buyer | مصر والسعودية",
    desc="Performance Media Buyer في مصر. 13 مليون جنيه مبيعات في 3 شهور، 47x ROAS و7.7 مليون ريال لعميل سعودي، و2.28 مليون جنيه في 90 يوم على Meta وTikTok وGoogle وLinkedIn وSnapchat.",
    og="/og-ar.jpg",
    nav=[("about", "نبذة"), ("experience", "المسار"), ("cases", "دراسات حالة"),
         ("accounts", "من الحسابات"), ("approach", "المنهجية"), ("faq", "أسئلة"), ("contact", "تواصل")],
    cta="كلمني",
    hero=dict(
        eyebrow="Performance Media Buyer · مصر والسعودية",
        h1a="عمار", h1b="سالم",
        role="6 أكتوبر، الجيزة — مصر",
        lead="بشتغل Paid Media لبراندات E-commerce وLead Generation في مصر والسعودية: تتبع، Creative Testing، وScaling — بإيدي جوه الأكونت.",
        b1="دراسات الحالة", b2="واتساب", b3="تحميل الـCV",
        badge="متاح لشغل Freelance",
        photo_note="مكان الصورة — جاهز لصورتك",
    ),
    kpis=[("13M EGP", "مبيعات في 3 شهور"), ("47x", "ROAS — السوق السعودي"),
          ("7.7M SAR", "مبيعات من أكونت واحد"), ("2.28M EGP", "سبورت وير في 90 يوم")],
    marquee="13 مليون جنيه في 3 شهور · 47x ROAS · 7.7 مليون ريال · 2.28 مليون جنيه في 90 يوم · Meta · TikTok · Google · LinkedIn · Snapchat ·",
    about=dict(
        num="01", label="نبذة", title="6 سنين في التسويق|وPaid Media من 2022",
        p=["أنا Performance Media Buyer مقيم في 6 أكتوبر، مصر. 6 سنين في التسويق، وPaid Media من 2022 على Meta وTikTok وGoogle وLinkedIn وSnapchat — لبراندات E-commerce وLead Generation في مصر والسعودية.",
           "أغلب الشغل تنظيم. Tracking بيقرا الأوردرات فعلًا، وCampaigns مفصولة كل واحدة بتثبت حاجة، وCreative بيتختبر على دفعات صغيرة بدل التخمين، وBudget بيتحرك كل يوم ناحية اللي بيرجّع فلوس. عملت ده من الصفر في أكونتات مفيهاش حاجة: لا تاريخ Pixel ولا Audience ولا Team.",
           "النتايج اللي بفتخر بيها مش أسبوع حلو وخلاص. براند ساعات من صفر لـ 13 مليون جنيه مبيعات في 3 شهور. كامبين سعودي بـ 47x ROAS و7.7 مليون ريال. وبراند سبورت وير بـ 2.28 مليون جنيه في 90 يوم."],
        facts=[("المكان", "6 أكتوبر، الجيزة، مصر"), ("التخصص", "E-commerce وLead Generation"),
               ("الأسواق", "مصر · السعودية · الخليج"),
               ("المنصات", "Meta · TikTok · Google · LinkedIn · Snapchat"),
               ("متاح لـ", "شغل Freelance ووظائف Full-time")],
        quote="اتعامل مع كل ميزانية إعلانية كاستثمار بيرجّع فلوس، مش كمصروف.",
        chips_title="بشتغل بإيه",
        chips=["Meta Ads", "TikTok Ads", "Google Ads", "Performance Max", "LinkedIn Ads", "Snapchat Ads",
               "Pixel & CAPI", "GA4", "Data Studio", "تقارير Excel", "A/B Testing", "CRO",
               "Scaling الميزانية", "قيادة فريق"],
    ),
    exp=dict(num="02", label="المسار", title="شغلت فين",
             items=[
                 ("من فبراير 2026", "Marketing Team Leader",
                  "Paid Media على أكتر من منصة: توزيع الميزانية، الاستهداف، Creative Testing، وتقارير الأداء."),
                 ("من مارس 2025", "Media Buyer — السوق السعودي، عن بُعد",
                  "إدارة كامبينات لعملاء سعوديين عن بُعد، منها كامبين 47x ROAS اللي عمل 7.7 مليون ريال مبيعات. رفع الميزانيات على أرقام ROAS وCPC وCTR."),
                 ("من ديسمبر 2024", "Media Buyer — Lead Generation عقاري",
                  "كامبينات Lead Generation على Meta وTikTok، مع بحث سوق لدعم خط البيع."),
                 ("من سبتمبر 2022", "Junior Media Buyer — وكالة، أكتر من أكونت",
                  "كامبينات Meta وTikTok لأكتر من أكونت عميل. بنيت براند ساعات E-commerce من الصفر لـ 13 مليون جنيه في 3 شهور، وعملت 2.28 مليون جنيه لبراند سبورت وير في 90 يوم."),
                 ("من مايو 2019", "Social Media Specialist",
                  "محتوى سوشيال وكامبينات مدفوعة في البداية — الأساس اللي بنى عليه شغل الـMedia Buying بعد كده."),
             ],
             edu_title="التعليم والتدريب",
             edu=[("جامعة المنوفية", "بكالوريوس إدارة أعمال، كلية التجارة — شعبة تسويق."),
                  ("AmCham Egypt", "دبلومة Digital Marketing (Marketing Professional). كورسات Performance Media Buying مع أحمد صبحي وP-Shift وE-Gulf. تدريب صيفي في بنك فيصل الإسلامي (2022) وGASTEC (2021).")]),
    cases_title=dict(num="03", label="دراسات حالة", title="5 أكونتات، 5 نتايج",
                     lead="كل رقم تحت جاي من أكونت شغلت فيه فعلًا. القطاع بس — من غير أسماء عملاء."),
    cases=[
        dict(num="01", industry="E-commerce · ساعات وإكسسوارات", market="مصر",
             title="من صفر لـ 13 مليون جنيه في 3 شهور",
             role="Media Buyer على أكونت لانش جديد",
             kpis=[("13M EGP", "مبيعات في 3 شهور"), ("+8.8M EGP", "إيراد تراكمي لحد المرحلة التانية"), ("90", "يوم")],
             challenge="متجر ساعات جديد تمامًا، مفيهوش تاريخ شراء ولا بيانات Pixel ولا Audience. كل جنيه ميزانية كان لازم يثبت نفسه من أول أسبوع، ومفيش قاعدة عملاء قديمة تتسند عليها.",
             approach=["Tracking الأول: Pixel وConversion Events اتظبطوا واتأكدوا قبل ما أول كامبين يشتغل، فالأوردرات اتقرت من اليوم الأول.",
                       "مراجعة الأوردرات والإيراد كل يوم مش كل أسبوع، فاليوم الوحش بيتصلح تاني يوم الصبح.",
                       "Creatives بتتختبر على دفعات صغيرة — والتركيبات اللي بتثبت أرقامها بس هي اللي بتدخل Scaling.",
                       "الميزانية بتتحرك ناحية اللي بيبيع، منتج منتج، بدل ما تتقسم بالتساوي على الكتالوج."],
             result="13 مليون جنيه مبيعات في 3 شهور، وأكتر من 8.8 مليون جنيه إيراد تراكمي متسجل لحد المرحلة التانية من التوسع. النمو ثبت أسبوع ورا أسبوع بدل ما يطلع مرة وينزل.",
             takeaway="في أكونت لانش، الـTracking والعادة اليومية أهم من أول Creative.",
             shots=[("/images/watch1.jpg", "المرحلة 1 — سنابشوت الأوردرات اليومية في أول أسابيع"),
                    ("/images/watch2.jpg", "المرحلة 2 — الإيراد وترند الأوردرات وقت التوسع"),
                    ("/images/watch3.jpg", "المرحلة 3 — متابعة الأوردرات من الموبايل")]),
        dict(num="02", industry="E-commerce · السوق السعودي", market="السعودية",
             title="47x ROAS و7.7 مليون ريال لعميل سعودي",
             role="Media Buyer — أكونت سعودي عن بُعد",
             kpis=[("47x", "ROAS"), ("7.7M SAR", "مبيعات"), ("Remote", "أكونت سوق تاني")],
             challenge="إدارة أكونت سعودي من القاهرة: جمهور مختلف، عادات شراء مختلفة، وعميل بيقيس المصروف بالريال اللي رجع مش بالـImpressions.",
             approach=["الميزانيات بتترفع كامبين كامبين على ROAS وCPC وCTR، مش زيادة واحدة على الأكونت كله.",
                       "متابعة يومية للترند في المؤشرات الأساسية، فأي هبوط يتلقط وهو لسه صغير.",
                       "تقارير مبنية على اللي العميل يقدر يتصرف بيه: الفلوس راحت فين ورجع منها إيه."],
             result="كامبين بـ 47x ROAS عمل 7.7 مليون ريال مبيعات للعميل السعودي.",
             takeaway="الأكونت في سوق تاني بينجح لما الأرقام هي اللي تحدد الميزانية، مش عادات سوقك.",
             shots=[("/images/saudi.jpg", "متابعة الترند اليومي للمؤشرات — الأكونت السعودي")]),
        dict(num="03", industry="E-commerce · سبورت وير وملابس", market="مصر",
             title="2.28 مليون جنيه في 90 يوم لبراند سبورت وير",
             role="Media Buyer — وكالة، أكتر من أكونت",
             kpis=[("2.28M EGP", "مبيعات"), ("90", "يوم"), ("Meta + TikTok", "المنصات")],
             challenge="الملابس بتتبيع بالـCreative والسرعة. الجمهور صغير وعايش على TikTok، والتوسع السريع كان ممكن يحرق الميزانية على Creative غلط.",
             approach=["تتبع على مستوى الأكونت طول مرحلة التوسع، عشان نحدد الميزانية تروح فين بعد كده، كامبين كامبين.",
                       "مراجعة ترند الأوردرات باليوم وبالـCreative، لنشوف اللي حوّل فعلًا مش اللي شكله حلو.",
                       "تحريك الميزانية في نفس الوقت بدل انتظار تقرير الأسبوع."],
             result="2.28 مليون جنيه مبيعات في 90 يوم، والميزانية مركزة على الـCreatives اللي كانت بتحوّل.",
             takeaway="في الملابس، الـCreative هو الاستهداف.",
             shots=[("/images/sportswear.jpg", "تراكر المبيعات — ترند الأوردرات على الكامبين")]),
        dict(num="04", industry="كوزماتيكس وسكين كير محلي", market="مصر",
             title="نظّف الـTracking قبل ما تزوّد المصروف",
             role="Media Buyer — الأكونت والـTracking",
             kpis=[("91.6K", "إجمالي المستخدمين"), ("3.2K", "مستخدمين جداد"), ("93.3K EGP", "إيراد متسجل")],
             challenge="البراند شايف بيصرف كام، بس مش شايف مين بيشتري فعلًا. وبدون ده، زيادة الميزانية كانت هتبقى تخمين.",
             approach=["إعادة بناء الـTracking على GA4 عشان الشراء والمستخدمين يتسجلوا صح.",
                       "توسيع الاستهداف بناءً على سلوك المستخدم الحقيقي بدل الافتراضات.",
                       "الاستمرار في اختبار الـCreatives على البيانات الجديدة قبل رفع المصروف."],
             result="في الفترة المتسجلة: 91.6 ألف مستخدم إجمالي، 3.2 ألف مستخدم جديد، و93.3 ألف جنيه إيراد متسجل — وصورة واضحة للأكونت تقدر تتصرف عليها.",
             takeaway="الـTracking الأحسن هو اللي بيخلي التوسع في الجمهور قرار مش مغامرة.",
             shots=[("/images/cosmetics.jpg", "GA4 — المستخدمين، الجداد، والإيراد المتسجل")]),
        dict(num="05", industry="E-commerce · كوزماتيكس", market="مصر",
             title="من 40 قطعة في الشهر لـ 341,774 جنيه في شهر واحد",
             role="Media buyer — الأكونت والتراكينج",
             kpis=[("610,452 جنيه", "مبيعات متسجلة، مارس–ديسمبر 2026"), ("940", "أوردر"),
                   ("341,774", "أحسن شهر — أبريل")],
             challenge="براند كوزماتيكس مصري بدأ من الصفر: حوالي 40 قطعة في الشهر، بعد ما أكتر من شركة تسويق جربت قبله. المشكلة ما كانتش في المنتج. الأكونت كان بيصرف من غير ما يعرف مين بيشتري ولا الأوردر جاي منين.",
             approach=["التراكينج الأول: أحداث الشراء وقيمة الأوردر اتظبطوا على GA4 واتأكدت منهم قبل ما أزود أي ميزانية.",
                       "قسّمت الأكونت: كامبين للـprospecting وكامبين للـretargeting، وكل ad set بيختبر فكرة واحدة عشان يبان أنهي فكرة شغالة.",
                       "وسّعت الاستهداف على سلوك الناس اللي اشترت فعلًا، مش على تخمين.",
                       "الكرييتف بيتنشر في باتشات صغيرة، واللي بيثبت أرقامه هو اللي بياخد الميزانية.",
                       "مراجعة يومية بدل الأسبوعية، عشان اليوم الوحش يتصلح تاني يوم.",
                       "الأوردرات اللي جاية في الرسايل اتظبطت عشان الرسالة تتحول لأوردر مش تسأل وتقفل."],
             result="الأكونت طلع من 40 قطعة في الشهر لـ 341,774 جنيه مبيعات متسجلة في أبريل، أقوى شهر: 515 أوردر بمتوسط حوالي 664 جنيه للأوردر. وعلى الفترة كلها الأكونت سجّل 610,452 جنيه من 940 أوردر و24,530 مستخدم على الموقع، وحوالي 75% من المبيعات جاية من Paid Social. وجزء كبير من الأوردرات كان جاي في الرسايل، فاللي على GA4 ده الحد الأدنى مش الحقيقة كلها.",
             takeaway="التراكينج قبل الصرف: الأكونت اللي مش عارف مين بيشتري منه، أي ميزانية بتحطها فيه بتبقى تخمين. ولما الأكونت كبر، السقف بقى في الكرييتف مش في الاستهداف.",
             table=[("مارس 2026، من 9 مارس", "248,253 جنيه", "397"),
                    ("أبريل 2026", "341,774 جنيه", "515"),
                    ("مايو 2026", "20,425 جنيه", "28"),
                    ("الإجمالي، 9 مارس – 14 ديسمبر 2026", "610,452 جنيه", "940")],
             shots=[]),
    ],
    gallery=dict(num="04", label="الدليل", title="من جوه الأكونتات",
                 lead="10 سكرين شوتس من Ads Manager وGA4 من غير تعديل. اضغط على أي واحدة تفتح بحجمها الكامل.",
                 items=[
                     ("/images/perfumes.jpg", "عطور — تحليل أسبوعي لكل Ad Set"),
                     ("/images/skincare.jpg", "العناية الشخصية والسكين كير — اختبار Creatives"),
                     ("/images/home.jpg", "المنزل والمعيشة — عرض الكامبين في Ads Manager"),
                     ("/images/footwear.jpg", "أحذية وملابس شبابية — عرض الأكونت وقت التوسع"),
                     ("/images/saudi.jpg", "السوق السعودي — ترند التحليلات اليومي"),
                     ("/images/watch1.jpg", "ساعات فاخرة — المرحلة 1 تراكر الأوردرات"),
                     ("/images/sportswear.jpg", "سبورت وير — تراكر المبيعات وترند الأوردرات"),
                     ("/images/watch2.jpg", "ساعات فاخرة — المرحلة 2 بيانات الإيراد"),
                     ("/images/watch3.jpg", "ساعات فاخرة — المرحلة 3 متابعة من الموبايل"),
                     ("/images/cosmetics.jpg", "كوزماتيكس محلي — تحليلات GA4"),
                 ]),
    approach=dict(num="05", label="المنهجية", title="بشتغل إزاي",
                  lead="5 خطوات بالترتيب ده. تخطي أول واحدة هو سبب وقوف أغلب الأكونتات.",
                  steps=[
                      ("01", "Tracking قبل المصروف", "Pixel وCAPI وأحداث GA4 متأكدة قبل ما جنيه يطلع. لو الأرقام كدابة، كل قرار بعدها غلط."),
                      ("02", "ترتيب الأكونت", "كامبينات وAd Sets مفصولة كل واحدة تجاوب على سؤال، والميزانية متوزعة على اللي كل جزء المفروض يثبته."),
                      ("03", "اختبار Creative مش تخمين", "Hooks وفورمات وجماهير بتتختبر على دفعات صغيرة محكومة. والتركيبات اللي بتثبت هي اللي تاخد ميزانية حقيقية."),
                      ("04", "Scaling على البيانات", "الميزانية بتتحرك كامبين كامبين على ROAS وCPC وCTR — متابعة يومية مش أسبوعية."),
                      ("05", "تقرير وتكرار", "تقرير أسبوعي: اتصرف كام، رجع كام، وإيه الـ3 خطوات الجاية."),
                  ]),
    faq=dict(num="06", label="أسئلة", title="أسئلة بتتكرر", items=[
        ("بتشتغل على أنهي منصات؟",
         "Meta وTikTok وGoogle (بما فيها Performance Max) وLinkedIn وSnapchat. الخلطة بتتحدد حسب الجمهور بيقعد فين فعلًا، مش حسب الترند."),
        ("بتشتغل بره مصر؟",
         "أيوه. أدرت أكونتات لعملاء في مصر والسعودية عن بُعد. كامبين الـ47x ROAS اللي في الصفحة دي أكونت سعودي اتدار من القاهرة."),
        ("محتاج ميزانية قد إيه أبدأ؟",
         "عادةً بشتغل مع براندات بتصرف من 30 ألف جنيه شهريًا على الإعلانات أو أكتر. أقل من كده البيانات بتيجي بطيئة جدًا لدرجة إن التحسين بيبقى تخمين، وساعتها أدلّك على حد مناسب أكتر بدل ما آخد الشغل."),
        ("بتظبط الـTracking؟",
         "أيوه — Pixel وCAPI وأحداث GA4 وتقارير تحوّلهم لقرارات. الـTracking أول حاجة بفحصها في أي أكونت، بتاعي أو بتاعك."),
        ("بتعمل تقارير إزاي؟",
         "تقرير أسبوعي: المصروف، الإيراد، ROAS، CPC وCTR لكل كامبين، ومعاه إيه اللي هغيّره الأسبوع الجاي. من غير عروض 40 صفحة."),
        ("نبدأ إزاي؟",
         "ابعت رسالة على واتساب فيها بتبيع إيه وبتصرف كام على الإعلانات. لو الأكونت شغال أصلًا، هبص عليه وأديك 3 نقاط في اللي هصلحه — مجانًا، في مكالمة واحدة."),
    ]),
    contact=dict(num="07", label="تواصل", title="نتكلم عن أكونتك",
                   lead="ابعت رسالة على واتساب فيها بتبيع إيه وبتصرف كام على الإعلانات. برد بالعربي أو الإنجليزي.",
                   b1="واتساب · 01116290728", b2="3mmarysalem@gmail.com", b3="تحميل الـCV",
                   meta=["6 أكتوبر، الجيزة، مصر", "شغل عن بُعد في مصر والسعودية", "Freelance ووظائف Full-time"],
                   quote="اتعامل مع كل ميزانية إعلانية كاستثمار بيرجّع فلوس، مش كمصروف."),
    footer_left="Performance · Strategy · Growth",
    cv="/cv/Ammar-Salem-CV.pdf",
    menu_label="القائمة", close_label="إغلاق",
    img_alt_prefix="عمار سالم — ",
)

FONTS_EN = ("https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600;700&display=swap")
FONTS_AR = ("https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&display=swap")


_LAT = re.compile(r"[A-Za-z0-9][A-Za-z0-9&+%/\.\-·:_,]*(?:[ ][A-Za-z0-9][A-Za-z0-9&+%/\.\-·:_,]*)*")
_LANG = "en"


def esc(s):
    """Attribute-safe escape (never wraps runs)."""
    return html.escape(s, quote=True)


def _bidi(s):
    out, pos = [], 0
    for m in _LAT.finditer(s):
        out.append(html.escape(s[pos:m.start()], quote=True))
        run = m.group(0)
        trail = ""
        while run and run[-1] in ".,:;-·":
            trail = run[-1] + trail
            run = run[:-1]
        if run:
            out.append('<span class="ltr" dir="ltr">' + html.escape(run, quote=True) + "</span>")
        out.append(html.escape(trail, quote=True))
        pos = m.end()
    out.append(html.escape(s[pos:], quote=True))
    return "".join(out)


def T(s):
    """Visible text: isolates Latin runs when the page is Arabic."""
    return _bidi(s) if _LANG == "ar" else html.escape(s, quote=True)


def brk(s):
    parts = s.split("|")
    return "<br>".join(T(p) for p in parts)


def build(c):
    global _LANG
    _LANG = c["lang"]
    nav_links = "\n".join(
        f'<li><a href="#{i}">{T(t)}</a></li>' for i, t in c["nav"])
    sheet_links = "\n".join(
        f'<a class="sheet-link" href="#{i}"><i>{n:02d}</i>{T(t)}</a>'
        for n, (i, t) in enumerate(c["nav"], 1))
    kpis = "\n".join(f'<div class="kpi"><b>{T(a)}</b><small>{T(b)}</small></div>' for a, b in c["kpis"])
    facts = "\n".join(f'<div class="fact"><dt>{T(a)}</dt><dd>{T(b)}</dd></div>' for a, b in c["about"]["facts"])
    chips = "\n".join(f'<span class="chip">{T(x)}</span>' for x in c["about"]["chips"])
    about_p = "\n".join(f"<p>{T(x)}</p>" for x in c["about"]["p"])
    exp_items = "\n".join(
        f'<div class="tl-item rv"><div class="when">{T(w)}</div><h3>{T(t)}</h3><p>{T(d)}</p></div>'
        for w, t, d in c["exp"]["items"])
    edu = "\n".join(
        f'<div class="card rv"><h3>{T(a)}</h3><p>{T(b)}</p></div>' for a, b in c["exp"]["edu"])

    cases = []
    for cs in c["cases"]:
        kp = "\n".join(f'<div><b>{T(a)}</b><small>{T(b)}</small></div>' for a, b in cs["kpis"])
        bullets = "\n".join(f"<li>{T(x)}</li>" for x in cs["approach"])
        shot_cls = " solo" if len(cs["shots"]) == 1 else ""
        shots = "\n".join(
            f'<figure class="shot"><img src="{src}" alt="{esc(c["img_alt_prefix"] + cap)}" loading="lazy" decoding="async">'
            f'<span class="zoom">+</span><figcaption>{T(cap)}</figcaption></figure>'
            for src, cap in cs["shots"])
        tbl = ""
        if cs.get("table"):
            th = TH[c["lang"]]
            rows = "\n".join(f'<tr><td>{T(a)}</td><td>{T(b)}</td><td>{T(d)}</td></tr>' for a, b, d in cs["table"])
            tbl = (f'<div class="case-table"><div class="case-table-h">{T(TABLE_CAP[c["lang"]])}</div>'
                   f'<table><thead><tr><th>{T(th[0])}</th><th>{T(th[1])}</th><th>{T(th[2])}</th></tr></thead>'
                   f'<tbody>{rows}</tbody></table></div>')
        shots_html = f'<div class="case-shots{shot_cls}">{shots}</div>' if cs["shots"] else ""
        cases.append(f'''
      <article class="case rv" id="case-{cs["num"]}">
        <div class="case-meta">
          <div class="num">{cs["num"]}</div>
          <div class="ind">{T(cs["industry"])} · {T(cs["market"])}</div>
          <h3>{T(cs["title"])}</h3>
          <div class="role">{T(cs["role"])}</div>
          <div class="case-kpis">{kp}</div>
        </div>
        <div class="case-body">
          <div class="block"><h4>{T(BLOCK_CHALLENGE[c["lang"]])}</h4><p>{T(cs["challenge"])}</p></div>
          <div class="block"><h4>{T(BLOCK_APPROACH[c["lang"]])}</h4><ul>{bullets}</ul></div>
          <div class="block"><h4>{T(BLOCK_RESULT[c["lang"]])}</h4><p>{T(cs["result"])}</p>{tbl}</div>
          <div class="takeaway">{T(cs["takeaway"])}</div>
        </div>
        {shots_html}
      </article>''')

    gal = "\n".join(
        f'<figure class="shot"><img src="{src}" alt="{esc(c["img_alt_prefix"] + cap)}" loading="lazy" decoding="async">'
        f'<span class="zoom">+</span><figcaption>{T(cap)}</figcaption></figure>'
        for src, cap in c["gallery"]["items"])

    steps = "\n".join(
        f'<div class="step rv"><div class="n">{n}</div><h3>{T(t)}</h3><p>{T(d)}</p></div>'
        for n, t, d in c["approach"]["steps"])
    faqs = "\n".join(
        f'<details class="rv"><summary>{T(q)}</summary><div class="ans"><p>{T(a)}</p></div></details>'
        for q, a in c["faq"]["items"])
    cmeta = "".join(f"<span>{T(m)}</span>" for m in c["contact"]["meta"])

    photo = (f'<img src="{PHOTO}" alt="{esc(c["img_alt_prefix"] + "portrait")}" fetchpriority="high">'
             if PHOTO else
             f'<div class="ph"><div class="mono-big">AS</div>'
             f'<div class="ph-name">{T(PH_NAME[c["lang"]])}</div>'
             f'<div class="ph-role">{T(PH_ROLE[c["lang"]])}</div></div>'
)

    ld = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "Ammar Salem" if c["lang"] == "en" else "عمار سالم",
        "jobTitle": "Performance Media Buyer",
        "url": "https://ammarsalemportfolio.vercel.app/" + ("" if c["lang"] == "en" else "ar/"),
        "email": "mailto:3mmarysalem@gmail.com",
        "telephone": "+201116290728",
        "address": {"@type": "PostalAddress", "addressLocality": "6th of October City",
                    "addressRegion": "Giza", "addressCountry": "EG"},
        "knowsAbout": ["Meta Ads", "TikTok Ads", "Google Ads", "GA4", "Conversion tracking", "Performance marketing"],
    }

    return f'''<!DOCTYPE html>
<html lang="{c["lang"]}" dir="{c["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(c["title"])}</title>
<meta name="description" content="{esc(c["desc"])}">
<link rel="canonical" href="https://ammarsalemportfolio.vercel.app{'/' if c["lang"] == 'en' else '/ar/'}">
<link rel="alternate" hreflang="en" href="https://ammarsalemportfolio.vercel.app/">
<link rel="alternate" hreflang="ar" href="https://ammarsalemportfolio.vercel.app/ar/">
<link rel="alternate" hreflang="x-default" href="https://ammarsalemportfolio.vercel.app/">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Ammar Salem">
<meta property="og:title" content="{esc(c["title"])}">
<meta property="og:description" content="{esc(c["desc"])}">
<meta property="og:url" content="https://ammarsalemportfolio.vercel.app{'/' if c["lang"] == 'en' else '/ar/'}">
<meta property="og:image" content="https://ammarsalemportfolio.vercel.app{c["og"]}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(c["title"])}">
<meta property="og:locale" content="{'en_US' if c["lang"] == 'en' else 'ar_EG'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(c["title"])}">
<meta name="twitter:description" content="{esc(c["desc"])}">
<meta name="twitter:image" content="https://ammarsalemportfolio.vercel.app{c["og"]}">
<meta name="theme-color" content="#08090b">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS_EN if c["lang"] == 'en' else FONTS_AR}" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{T(SKIP[c["lang"]])}</a>

<header class="nav">
  <div class="wrap nav-in">
    <a class="brand" href="#top" aria-label="Ammar Salem">
      <span class="mono">AS</span>
      <span>{T(NAME_TOP[c["lang"]])}</span>
    </a>
    <nav aria-label="{esc(c["menu_label"])}">
      <ul class="nav-links">
        {nav_links}
      </ul>
    </nav>
    <div class="nav-right">
      <div class="lang"><a href="{c["other"]}" hreflang="{'ar' if c["lang"] == 'en' else 'en'}">{T(c["other_label"])}</a><span>/</span><span class="current" aria-current="true">{c["lang"].upper()}</span></div>
      <a class="btn sm" href="#contact">{T(c["cta"])}</a>
      <button class="burger" aria-label="{esc(c["menu_label"])}" aria-expanded="false" aria-controls="menu"><span></span></button>
    </div>
  </div>
</header>

<div class="sheet" id="menu" aria-hidden="true">
  {sheet_links}
  <div class="sheet-foot">
    <a class="btn solid" href="{WA}" target="_blank" rel="noopener">WhatsApp</a>
    <a class="btn" href="{c["other"]}">{T(c["other_name"])}</a>
  </div>
</div>

<main id="main">
  <section class="hero" id="top">
    <div class="wrap hero-in">
      <div class="hero-copy">
        <span class="eyebrow">{T(c["hero"]["eyebrow"])}</span>
        <h1>{T(c["hero"]["h1a"])}<span class="out">{T(c["hero"]["h1b"])}</span></h1>
        <div class="role">{T(c["hero"]["role"])}</div>
      </div>
      <div class="hero-side">
        <div class="portrait">{photo}</div>
        <div class="badge"><span class="dot"></span>{T(c["hero"]["badge"])}</div>
      </div>
      <div class="hero-body">
        <p class="lead">{T(c["hero"]["lead"])}</p>
        <div class="hero-cta">
          <a class="btn solid" href="#cases">{T(c["hero"]["b1"])} <span class="ar">→</span></a>
          <a class="btn" href="{WA}" target="_blank" rel="noopener">{T(c["hero"]["b2"])}</a>
          <a class="btn" href="{c["cv"]}" download>{T(c["hero"]["b3"])}</a>
        </div>
      </div>
    </div>
    <div class="wrap">
      <div class="kpis"><div class="kpis-in">{kpis}</div></div>
    </div>
  </section>

  <div class="marquee" aria-hidden="true">
    <div class="marquee-track">
      <span>{T(c["marquee"])}<i>◆</i>{T(c["marquee"])}<i>◆</i></span>
    </div>
  </div>

  <section id="about">
    <div class="wrap">
      <div class="sec-head rv">
        <div class="row"><span class="sec-num">{c["about"]["num"]}</span><span class="eyebrow">{T(c["about"]["label"])}</span><span class="rule"></span></div>
        <h2>{brk(c["about"]["title"])}</h2>
      </div>
      <div class="about-grid">
        <div class="about-copy rv">
          {about_p}
          <div class="pull">{T(c["about"]["quote"])}</div>
          <div class="chips">{chips}</div>
        </div>
        <dl class="facts rv">
          {facts}
        </dl>
      </div>
    </div>
  </section>

  <section id="experience">
    <div class="wrap">
      <div class="sec-head rv">
        <div class="row"><span class="sec-num">{c["exp"]["num"]}</span><span class="eyebrow">{T(c["exp"]["label"])}</span><span class="rule"></span></div>
        <h2>{T(c["exp"]["title"])}</h2>
      </div>
      <div class="tl">
        {exp_items}
      </div>
      <div class="sec-head rv" style="margin-block:26px 18px"><h3 style="font-size:1.1rem">{T(c["exp"]["edu_title"])}</h3></div>
      <div class="two">
        {edu}
      </div>
    </div>
  </section>

  <section id="cases">
    <div class="wrap">
      <div class="sec-head rv">
        <div class="row"><span class="sec-num">{c["cases_title"]["num"]}</span><span class="eyebrow">{T(c["cases_title"]["label"])}</span><span class="rule"></span></div>
        <h2>{T(c["cases_title"]["title"])}</h2>
        <p class="lead">{T(c["cases_title"]["lead"])}</p>
      </div>
      {"".join(cases)}
    </div>
  </section>

  <section id="accounts">
    <div class="wrap">
      <div class="sec-head rv">
        <div class="row"><span class="sec-num">{c["gallery"]["num"]}</span><span class="eyebrow">{T(c["gallery"]["label"])}</span><span class="rule"></span></div>
        <h2>{T(c["gallery"]["title"])}</h2>
        <p class="lead">{T(c["gallery"]["lead"])}</p>
      </div>
      <div class="gallery rv">
        {gal}
      </div>
    </div>
  </section>

  <section id="approach">
    <div class="wrap">
      <div class="sec-head rv">
        <div class="row"><span class="sec-num">{c["approach"]["num"]}</span><span class="eyebrow">{T(c["approach"]["label"])}</span><span class="rule"></span></div>
        <h2>{T(c["approach"]["title"])}</h2>
        <p class="lead">{T(c["approach"]["lead"])}</p>
      </div>
      <div class="steps">
        {steps}
      </div>
    </div>
  </section>

  <section id="faq">
    <div class="wrap">
      <div class="sec-head rv">
        <div class="row"><span class="sec-num">{c["faq"]["num"]}</span><span class="eyebrow">{T(c["faq"]["label"])}</span><span class="rule"></span></div>
        <h2>{T(c["faq"]["title"])}</h2>
      </div>
      <div class="faq rv">
        {faqs}
      </div>
    </div>
  </section>

  <section class="contact" id="contact">
    <div class="wrap">
      <div class="sec-head rv" style="align-items:center;text-align:center;margin-inline:auto">
        <div class="row"><span class="sec-num">{c["contact"]["num"]}</span><span class="eyebrow">{T(c["contact"]["label"])}</span></div>
        <h2>{T(c["contact"]["title"])}</h2>
        <p class="lead">{T(c["contact"]["lead"])}</p>
      </div>
      <div class="contact-links">
        <a class="btn solid" href="{WA}" target="_blank" rel="noopener">{T(c["contact"]["b1"])}</a>
        <a class="btn" href="{MAIL}">{T(c["contact"]["b2"])}</a>
        <a class="btn" href="{c["cv"]}" download>{T(c["contact"]["b3"])}</a>
      </div>
      <div class="contact-meta">{cmeta}</div>
      <div class="contact-quote">{T(c["contact"]["quote"])}</div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap foot-in">
    <span>{T(c["footer_left"])}</span>
    <span>© <span id="year">2026</span> Ammar Salem</span>
  </div>
</footer>

<script src="/assets/app.js" defer></script>
</body>
</html>
'''


BLOCK_CHALLENGE = {"en": "The challenge", "ar": "التحدي"}
BLOCK_APPROACH = {"en": "What I did", "ar": "اللي عملته"}
BLOCK_RESULT = {"en": "The result", "ar": "النتيجة"}
TABLE_CAP = {"en": "Tracked sales by month — Google Analytics 4", "ar": "المبيعات المتسجلة بالشهر — Google Analytics 4"}
TH = {"en": ("Month", "Tracked sales", "Orders"), "ar": ("الشهر", "مبيعات متسجلة", "أوردرات")}
SKIP = {"en": "Skip to content", "ar": "تخطي للمحتوى"}
NAME_TOP = {"en": "Ammar Salem", "ar": "عمار سالم"}
PH_NAME = {"en": "Ammar Salem", "ar": "عمار سالم"}
PH_ROLE = {"en": "Performance media buyer", "ar": "Performance Media Buyer"}

if __name__ == "__main__":
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(build(EN))
    os.makedirs(os.path.join(ROOT, "ar"), exist_ok=True)
    with open(os.path.join(ROOT, "ar", "index.html"), "w", encoding="utf-8") as f:
        f.write(build(AR))
    print("built", PHOTO or "placeholder")
