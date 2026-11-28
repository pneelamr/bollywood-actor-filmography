# Phase 3 batch 7, part A: article-backed rows (PERSON-271..315). Merged into b7.py with the search-backed rows.
WP = "https://en.wikipedia.org/wiki/"

SRC_A = {
 "harris": ("Harris Jayaraj", WP + "Harris_Jayaraj", "Born 8 January 1975, Madras; composer working mainly in Tamil, with some Telugu and Hindi films; programmer under more than twenty-five music directors before debuting with Gautham Vasudev Menon's Minnale (2001), which won him the Filmfare Award for Best Music Director – Tamil; also composed its Hindi remake Rehnaa Hai Terre Dil Mein; the soundtracks of 12B and Majunu 'met with high acclaim'; paired again with Jeeva on Ullam Ketkumae; Kaakha Kaakha won him Filmfare and Tamil Nadu State awards; 6 Filmfare Awards South from 20 nominations; Kalaimamani Award.", "a"),
 "hriday": ("Hriday Lani", WP + "Hriday_Lani", "Script and dialogue writer from Sandila, Uttar Pradesh; married to Meetam Asthana; shared the Filmfare Award for Best Dialogue with Pathik Vats for Sarfarosh (1999) at the 45th Filmfare Awards; scripts or dialogue for Shalimar (1978), Agni Sakshi (1996), Yeshwant (1997), Yugpurush (1998) and Sarfarosh, and for the parallel films Gaman (1978), Mirch Masala (1987), Salaam Bombay! (1988) and Salim Langde Pe Mat Ro (1989); visiting faculty at the Institute of Moving Images, Pune.", "a"),
 "imtiyaz": ("Imtiyaz Husain", WP + "Imtiyaz_Husain", "Indian film writer from Azamgarh, Uttar Pradesh (the article spells the name Imtiyaz Husain; the 'Imtiaz Hussain' disambiguation page links to it as the Indian film writer); co-wrote Astitva (2000) with Mahesh Manjrekar; writer credits Annarth (2002, screenplay and story), Astitva (Hindi dialogue), Vaastav: The Reality (1999, dialogue), Ghulam-E-Mustafa (1997, dialogue and screenplay), Is Raat Ki Subah Nahin (1996, dialogue) and Stunttman (1994, dialogue); acted in Parinda (1989) as Dara and Ghulam-E-Mustafa as Minister Imtiyaz.", "a"),
 "indra": ("Indra Kumar", WP + "Indra_Kumar", "Born Indra Irani in Botad, Gujarat; film director and producer; brother of the actress Aruna Irani; debut as director and producer with Dil (1990), followed by Beta (1992), Raja (1995) and Ishq (1997), all among the highest-grossing Hindi films of their years; Filmfare Best Director nominations for Beta and Raja, five Filmfare nominations in all; Masti (2004), Dhamaal (2007), Double Dhamaal (2011), Grand Masti (2013) and Total Dhamaal (2019), his highest-grossing release; Daddy Cool (2009) in his producer filmography; latest production Thank God (2022).", "a"),
 "ishita": ("Ishita Moitra", WP + "Ishita_Moitra", "Born 8 August 1983, Bareilly; Hindi screenwriter married to Neeraj Udhwani (2016); film credits from Kambakkht Ishq (2009) through Always Kabhi Kabhi, Mere Dad Ki Maruti, Ragini MMS 2, Noor, Half Girlfriend, Bank Chor, Shakuntala Devi, Rocky Aur Rani Kii Prem Kahaani (2023), Bad Newz (2024), Nadaaniyan and Sunny Sanskari Ki Tulsi Kumari (2025) and Alpha (2026); television including Bade Achhe Lagte Hain; web series Four More Shots Please! and Call Me Bae; Filmfare nominations in 2024, among them Best Screenplay; Forbes India W-Power list, 2026.", "a"),
 "ismail": ("Ismail Darbar", WP + "Ismail_Darbar", "Born 1 June 1964, Surat; film-score composer, violinist and music director; for years a session violinist for Laxmikant–Pyarelal, Kalyanji–Anandji, Bappi Lahiri, Rajesh Roshan, Anand–Milind, Nadeem–Shravan and Jatin–Lalit; break with Sanjay Leela Bhansali's Hum Dil De Chuke Sanam (1999), which won him the National Film Award for Best Music Direction and the Filmfare R. D. Burman Award; Devdas (2002) acclaimed, after which he and Bhansali parted over personal differences; seven of twelve tracks of Kisna (2005); joined the BJP in Gujarat in 2011; Baaz: A Bird in Danger (2003) in his filmography.", "a"),
 "jackky": ("Jackky Bhagnani", WP + "Jackky_Bhagnani", "Born 25 December 1984, Calcutta, to a Sindhi family; son of the producer Vashu Bhagnani and Pooja Bhagnani; trained at the Lee Strasberg Theatre and Film Institute; acting debut Kal Kissne Dekha (2009), then F.A.L.T.U (2011) and Youngistaan; producer with his sister Deepshikha Deshmukh under Pooja Entertainment of Sarbjit (2016), Dil Juunglee and Welcome to New York (2018), Jawaani Jaaneman and Coolie No. 1 (2020), Bell Bottom (2021) and Cuttputlli (2022); founder of the music label Jjust Music; married to Rakul Preet Singh (2024).", "a"),
 "jaideep": ("Jaideep Sahni", WP + "Jaideep_Sahni", "Screenwriter and lyricist, born and raised in New Delhi; worked as a computer engineer for NIIT; became a lyricist after jam sessions with Palash Sen; wrote both the screenplay and the lyrics for Ram Gopal Varma's Jungle (2000); Company (2002), also with Varma, won seven Filmfare Awards, among them his Best Dialogue and Best Story; Filmfare Best Screenplay for Khosla Ka Ghosla (2006); Bunty Aur Babli (2005), Chak De! India (2007; IIFA Best Story), Rocket Singh: Salesman of the Year (2009) and Shuddh Desi Romance (2013).", "a"),
 "jatinlalit": ("Jatin–Lalit", WP + "Jatin%E2%80%93Lalit", "Composer duo of the brothers Jatin and Lalit Pandit, active 1991–2006 and independently since; nephews of Pandit Jasraj; brothers of the actresses Sulakshana and Vijayta Pandit; debut Yaara Dildara (1991); first noticed for Khiladi and 'Pehla Nasha' from Jo Jeeta Wohi Sikandar; Dilwale Dulhania Le Jayenge, Khamoshi: The Musical, Yes Boss, Kuch Kuch Hota Hai, Pyaar To Hona Hi Tha, Sarfarosh, Mohabbatein and Kabhi Khushi Kabhie Gham; 12 Filmfare nominations without a win, the record for most nominations without winning.", "a"),
 "jdc": ("J. D. Chakravarthy", WP + "J._D._Chakravarthy", "Nagulapati Srinivasa Chakravarthy, born 16 April 1970, Hyderabad; actor, filmmaker, screenwriter and musician, mainly in Telugu with Hindi, Tamil and Malayalam films; debut in Ram Gopal Varma's Siva (1989) and its Hindi remake Shiva (1990); lead in Satya (1998); more than seventy films; Nandi Special Jury Award for Gulabi (1995), Screen Special Jury Award for Satya; directing debut Darwaaza Bandh Rakho; his filmography credits him with the Darna Zaroori Hai (2006) segment 'A Bride's Revenge'.", "a"),
 "jeeva": ("Jeeva (director)", WP + "Jeeva_(director)", "Born 21 September 1963, Thiruthuraipoondi; died of cardiac arrest in Russia on 26 June 2007, aged 43; cinematographer from Priyadarshan's Abhimanyu (1991), filming more than twenty films, among them Shankar's Gentleman (1993), Kaadhalan (1994; Tamil Nadu State Film Award for Best Cinematographer) and Indian (1996); directed 12B (2001), Run (2004), Ullam Ketkumae (2005) and Unnale Unnale (2007), and was shooting Dhaam Dhoom (2008) when he died; married to the costume designer Anees Tanveer.", "a"),
 "kabir": ("Kabir Sadanand", WP + "Kabir_Sadanand", "Actor and director from an Air Force family; educated at The Air Force School, Delhi, and Hansraj College; infobox names the actress Kunickaa as his sister and Deepak Tijori as his brother-in-law; actor in Rehnaa Hai Terre Dil Mein and Deewaanapan (2001), Ek Din 24 Ghante, Chameli, Charas and Popcorn Khao! Mast Ho Jao, and in television including Aahat, Shagun and Sanskar; director of Tum Milo Toh Sahi (2010), Fugly and Gollu Aur Pappu (2014).", "a"),
 "kader": ("Kader Khan", WP + "Kader_Khan", "Born 22 October 1937, Kabul; died 31 December 2018; raised in Kamathipura, Mumbai; taught civil engineering at M. H. Saboo Siddik College of Engineering before films; acting debut Daag (1973); more than 300 films as an actor and dialogue for about 200; wrote for Manmohan Desai (Dharam Veer, Amar Akbar Anthony, Suhaag, Coolie) and Prakash Mehra (Muqaddar Ka Sikandar, Lawaaris, Sharaabi); worked with David Dhawan and Govinda; Padma Shri announced posthumously on 26 January 2019; buried in Brampton, Canada.", "a"),
 "kailash": ("Kailash Kher", WP + "Kailash_Kher", "Born 7 July 1973 into a Kashmiri family in East Delhi; childhood in Meerut; moved to Mumbai in 2001; playback singer, live performer and composer blending folk and Sufi traditions with pop rock; breakthrough 'Allah Ke Bande' (Waisa Bhi Hota Hai Part II, 2003); band Kailasa, first album 2006; composed for Chandni Chowk to China, Dasvidaniya, Sacred Evil, Sangini and Desi Kattey; anthem of the Swachh Bharat Abhiyan; Padma Shri (2017).", "a"),
 "karan": ("Karan Johar", WP + "Karan_Johar", "Born Rahul Kumar Johar, 25 May 1972, Mumbai; son of the producer Yash Johar; producer, director and television host who has launched careers through Dharma Productions; directed Kuch Kuch Hota Hai (1998), Kabhi Khushi Kabhie Gham (2001), My Name Is Khan (2010), Ae Dil Hai Mushkil (2016) and Rocky Aur Rani Kii Prem Kahaani (2023); produced Raazi and Shershaah, both Filmfare Best Film; four National Film Awards, eight Filmfare Awards and the Padma Shri (2020); host of Koffee with Karan; Nadaaniyan (2025) in his producer filmography.", "a"),
 "razdan": ("Karan Razdan", WP + "Karan_Razdan", "Born 25 April 1961; actor, writer and director; a Kashmiri Pandit; began by writing and acting in the 1985 television series Rajani and wrote, produced and directed the detective series Tehkikaat; known for writing the hit films Dilwale (1994), Diljale and Deewane, and as script consultant on Qayamat; directed Girlfriend and Hawas (2004), Souten: The Other Woman and Umar (2006), Mittal v/s Mittal (2010), Mr. Bhatti on Chutti (2012) and Hindutva Chapter One (2022); married Priya Tendulkar (1988, separated 1995) and Arti Razdan (2002).", "a"),
 "duggal": ("Kartar Singh Duggal", WP + "Kartar_Singh_Duggal", "Born 1 March 1917, Dhamyal, Rawalpindi District; died 26 January 2012; wrote short stories, novels, dramas and plays in Punjabi, Urdu, Hindi and English, translated into many languages; career with All India Radio, which he later served as director; Secretary/Director of the National Book Trust (1966–1973); Padma Bhushan (1988); nominated to the Rajya Sabha in August 1997; Sahitya Akademi Fellowship (2007).", "a"),
 "karthik": ("Karthik Raja", WP + "Karthik_Raja", "Born 29 June 1973; composer and playback singer, mainly in Tamil with a few Hindi films; eldest son of Ilaiyaraaja, brother of Yuvan Shankar Raja and Bhavatharini; first song for Pandiyan (1992); full debut as composer with Alexander (1996); Ullaasam and other hits of the late 1990s; Hindi debut Grahan (audio 1997, released 2001), which won him the Filmfare R. D. Burman Award; Mukhbiir (2008) in his filmography.", "a"),
 "kavin": ("Kavin Dave", WP + "Kavin_Dave", "Born 12 November 1984; film and television actor; child roles in Junoon and Jai Hanuman; film debut Mumbai Meri Jaan (2008), then My Name Is Khan, I Hate Luv Storys, Crook, Shirin Farhad Ki Toh Nikal Padi and Kick, and the lead in Bumboo; Huzaifa in the sitcom Rishta.com; Rakesh Jhunjhunwala in Scam 1992 (2020). The article lists acting roles only and does not mention Ruslaan or any writing credit.", "a"),
 "bhagyaraj": ("K. Bhagyaraj", WP + "K._Bhagyaraj", "Krishnaswamy Bhagyaraj, born 7 January 1953, Vellankoil; died 27 June 2026; filmmaker, actor, musician and politician, mainly in Tamil cinema; assistant director to G. Ramakrishnan and Bharathiraja from the mid-1970s; wrote and directed more than 25 films and acted in over 75, 'one of the most influential writer-directors in Tamil cinema during the 1980s'; directed a few Hindi remakes of his films; Tamil Nadu State Film Award for Best Dialogue Writer (Puthiya Vaarpugal), Filmfare Award for Best Actor – Tamil (Mundhanai Mudichu) and the SIIMA Lifetime Achievement Award (2014); edited the weekly Bhagya.", "a"),
}

H = {}
H["PERSON-271"] = dict(
 f="Production banner",
 ind="Hindi cinema",
 cb="Akshay Kumar's production company, founded in March 2008 and based in Mumbai, under its earlier name. It now trades as Cape of Good Films, which has its own row (PERSON-081); its article opens 'Cape of Good Films, earlier known as Hari Om Entertainment Co.' Twinkle Khanna is named among its key people. The frozen roster lists the two names separately because the rename was not reconciled before the PERSON IDs were fixed.",
 deb="Singh Is Kinng (2008), among its first productions under this name.",
 mw="With Shetty: Thank You (2011). Elsewhere, under this name or as Cape of Good Films, Singh Is Kinng (2008), Khatta Meetha (2010), Holiday: A Soldier Is Never Off Duty (2014), Baby (2015), Airlift and Rustom (2016) and Pad Man (2018).",
 rt="Star vehicles built around Akshay Kumar: comedies first, then patriotic thrillers and social-issue dramas.",
 cs="An actor's own banner, usually co-producing with a studio.",
 aw="Produced the National Award-winning Rustom and Pad Man, as Cape of Good Films.",
 hi="The production arm of one of Hindi cinema's most prolific stars.",
 rel="One film under this name: Anees Bazmee's Thank You (2011), co-produced with UTV Motion Pictures, with Twinkle Khanna and Ronnie Screwvala as producers. Shetty is Yogi Mathur, the clumsiest of three philandering partners in a Toronto yacht business, exposed and betrayed before he is reconciled with his wife Maya; Box Office India rates it a Flop. As Cape of Good Films the same company later made The Shaukeens (2014) and Welcome to the Jungle (2026) with him, so its true count is three films.",
 mic="Thank You (2011)",
 bio="Hari Om Entertainment is the name under which Akshay Kumar's production company worked before it became Cape of Good Films. It was set up in 2008, and its early productions were Kumar comedies such as Singh Is Kinng and Priyadarshan's Khatta Meetha (2010), whose infobox still carries the old name. Thank You (2011), made with UTV, gave Suniel Shetty one of three adulterous husbands in Anees Bazmee's farce, outwitted by a detective, Kishan, who plays both sides. It flopped, and it is one of only five films after 2007 in which Shetty has a romantic pairing: a marriage under strain that survives. The company went on, under its new name, to Rustom and Pad Man and to two more Shetty films. This row and PERSON-081 describe the same company. Anees Bazmee, UTV Motion Pictures, Ronnie Screwvala, Twinkle Khanna and Cape of Good Films have rows of their own.",
 src=["SOURCE-449"], conf="High")

H["PERSON-272"] = dict(
 by=1975, ya="2001–present",
 ind="Tamil cinema; also Telugu and Hindi",
 cb="Born on 8 January 1975 in Madras, he worked as a keyboard programmer under more than twenty-five music directors across a dozen languages before becoming a composer. His first film, Gautham Vasudev Menon's Minnale (2001), won him the Filmfare Award for Best Music Director – Tamil, and he scored its Hindi remake, Rehnaa Hai Terre Dil Mein, as well. He has since worked mostly in Tamil, with some Telugu and Hindi films.",
 deb="Minnale (2001).",
 mw="With Shetty: 12B (2001). Elsewhere, Minnale and Rehnaa Hai Terre Dil Mein (2001), Majunu, Kaakha Kaakha (2003), Ullam Ketkumae (2005) and many later Tamil soundtracks.",
 rt="Romantic melody built on synthesised arrangements; the director-composer partnerships of 2000s Tamil cinema.",
 cs="A programmer-turned-composer, whose use of gibberish syllables in songs became a signature.",
 aw="Six Filmfare Awards South from twenty nominations, among them Minnale and Kaakha Kaakha; Tamil Nadu State Film Awards; the Kalaimamani.",
 hi="One of the leading Tamil film composers of the 2000s.",
 rel="One film: Jeeva's Tamil sliding-doors romance 12B (2001), his second soundtrack, which his article counts among his early acclaimed albums; the song 'Oru Punnagai Poove' became popular. Shetty has an extended special appearance as R. Aravind, the heroine's uncle, who wants to marry her himself and sets off the misunderstanding that separates the lovers.",
 mic="12B (2001)",
 bio="Harris Jayaraj spent his twenties as a programmer in other composers' studios, then made his name with a single year: Minnale and 12B, both released in 2001, established him in Tamil film music, and Minnale won him a Filmfare award at his first attempt. He went on to long partnerships with Gautham Vasudev Menon and with 12B's director Jeeva, for whom he also scored Ullam Ketkumae. 12B, the cinematographer Jeeva's directing debut, tells its love story twice, branching on whether the hero catches a bus. Suniel Shetty's Tamil debut is a supporting turn as the heroine's uncle and rival suitor, a part prominent enough that the film was later dubbed into Hindi with him promoted as its lead. Jeeva, K. Bhagyaraj, Vikram Singh and Film Works have rows of their own.",
 src=["@harris"], conf="High")

H["PERSON-277"] = dict(
 ind="Hindi cinema, commercial and parallel",
 cb="A script and dialogue writer from Sandila, Uttar Pradesh, married to Meetam Asthana. His credits, from 1978 to 2004, cover both halves of Hindi cinema: commercial films from Shalimar (1978) to Agni Sakshi, Yeshwant and Yugpurush, and parallel cinema including Gaman, Mirch Masala and Salaam Bombay! He has taught as visiting faculty at the Institute of Moving Images in Pune.",
 deb="Credits from 1978 (Shalimar and Gaman).",
 mw="With Shetty: Aan: Men at Work (2004). Elsewhere, Gaman (1978), Mirch Masala (1987), Salaam Bombay! (1988), Salim Langde Pe Mat Ro (1989), Agni Sakshi (1996) and Sarfarosh (1999).",
 rt="Urban crime and policing in his later commercial work; social realism in his parallel-cinema scripts.",
 cs="A dialogue specialist who moved between art-house and mainstream projects.",
 aw="Filmfare Award for Best Dialogue for Sarfarosh (1999), shared with Pathik Vats.",
 hi="A long-serving writer whose credits include some of the landmark parallel films of the 1980s.",
 rel="One film: Madhur Bhandarkar's police drama Aan: Men at Work (2004), which he wrote with Sanjeev Puri and Manoj Tyagi for Firoz A. Nadiadwala. Shetty plays Appa Kadam Naik, the Crime Branch's encounter specialist, who dies in a trap set by a mole; Box Office India rates it a Flop.",
 mic="Aan: Men at Work (2004)",
 bio="Hriday Lani's career covers ground few Hindi writers have spanned. He wrote for the parallel cinema of the late 1970s and 1980s, including Gaman, Mirch Masala, Salim Langde Pe Mat Ro and Salaam Bombay!, and for commercial films from Shalimar to Agni Sakshi. His best-known late credit is Sarfarosh (1999), whose dialogue won him and Pathik Vats the Filmfare award. Aan: Men at Work (2004) put that police-procedural experience to work in a multi-star encounter-squad drama for Madhur Bhandarkar. Suniel Shetty plays the trigger-happy inspector who is sidelined by a by-the-book DCP, rejoins the fight and is killed. It is one of his ensemble action roles of the mid-2000s, and it failed commercially. Madhur Bhandarkar, Manoj Tyagi, Sanjeev Puri, Firoz A. Nadiadwala and Base Industries Group have rows of their own.",
 src=["@hriday"], conf="High")

H["PERSON-278"] = dict(
 f="Writer",
 ind="Hindi cinema",
 cb="Credited on Annarth as Imtiaz Hussain; Wikipedia's article spells the name Imtiyaz Husain, and the 'Imtiaz Hussain' disambiguation page points to it as the Indian film writer (the plain title is a Pakistani general). From Azamgarh, Uttar Pradesh, he is mainly a dialogue writer, with credits in the 1990s Bombay crime films Vaastav and Ghulam-E-Mustafa, and he has acted in Parinda (1989) and Ghulam-E-Mustafa.",
 deb="Stunttman (1994), dialogue, the earliest writing credit listed; as an actor, Parinda (1989).",
 mw="With Shetty: Annarth (2002). Elsewhere, Stunttman (1994), Is Raat Ki Subah Nahin (1996), Ghulam-E-Mustafa (1997), Vaastav: The Reality (1999) and Astitva (2000).",
 rt="The Mumbai underworld and its loyalties; marital drama in Astitva.",
 cs="Mainly a dialogue writer; Annarth is his only listed story-and-screenplay credit.",
 aw="None recorded.",
 hi="A working writer of the late-1990s Mumbai crime film.",
 rel="One film: Ravi Dewan's gangster drama Annarth (2002), for which he wrote the story and screenplay. Shetty plays Jimmy, a gangster devoted to his elder brother Raghav, who refuses to believe that Raghav ordered their friend's murder and is betrayed and killed by him.",
 mic="Annarth (2002)",
 bio="Imtiyaz Husain is a dialogue writer whose credits run through the Mumbai crime cinema of the 1990s: Is Raat Ki Subah Nahin, Ghulam-E-Mustafa and Vaastav. He also wrote the Hindi dialogue for Astitva (2000), which he co-wrote with Mahesh Manjrekar. Annarth (2002), produced and directed by Ravi Dewan, is the one film on which he is credited with the story and screenplay. It is a tale of brotherhood and betrayal in which an undercover policeman infiltrates a gang run by a man who hides even his real name from his devoted younger brother. Suniel Shetty plays that younger brother, Jimmy, who dies for his loyalty, one of the doomed gangster roles of his early-2000s turn towards darker parts. Ravi Dewan, Anand Raj Anand and Suryoday Productions have rows of their own.",
 src=["@imtiyaz"], conf="Medium")

H["PERSON-279"] = dict(
 ya="1985–present (producer); 1990–present (director)",
 ind="Hindi cinema",
 cb="Born Indra Irani in Botad, Gujarat, the brother of the actress Aruna Irani. He produced films before directing and made his debut in both roles with Dil (1990). After a run of hits in the early 1990s and a lean period around 2000, he rebuilt his career on ensemble comedy franchises from Masti (2004) onwards. He has also appeared in Gujarati films.",
 deb="Dil (1990), as director and producer.",
 mw="With Shetty: Daddy Cool (2009), as producer. Elsewhere, Dil (1990), Beta (1992), Raja (1995), Ishq (1997), Masti (2004), Dhamaal (2007) and Total Dhamaal (2019).",
 rt="Family melodrama and romance in the 1990s; broad ensemble comedy later.",
 cs="Crowd-pleasing melodrama built on hit soundtracks, later sequel-driven comedy.",
 aw="Five Filmfare nominations, including Best Director for Beta and Raja.",
 hi="Director of several of the biggest Hindi hits of the early 1990s and of the Masti and Dhamaal franchises.",
 rel="One film, as producer with Ashok Thakeria: K. Murali Mohana Rao's Daddy Cool (2009), an adaptation of Death at a Funeral set in Goa. Shetty plays Steven, the son trying to deliver his father's eulogy while a stranger blackmails the family; Box Office India rates it a Flop.",
 mic="Daddy Cool (2009)",
 bio="Indra Kumar directed four of the biggest Hindi hits of the early 1990s, from Dil to Ishq, before a decade of failures broken only by the comedy Masti. His recovery came through comedy: Dhamaal in 2007 and then a string of sequels, ending with Total Dhamaal, his highest-grossing film. Daddy Cool (2009), which he produced with Ashok Thakeria while another director took the chair, belongs to that comic phase: a Hindi version of the 2007 comedy Death at a Funeral, moved to a family funeral in Goa. Suniel Shetty plays Steven, the harassed elder son, in an ensemble with Jaaved Jaaferi and Aashish Chaudhary; it is one of the late-2000s comedies in which he plays a husband rather than a hero. It flopped. Ashok Thakeria, K. Murali Mohana Rao, BIG Pictures and Maruti Pictures have rows of their own.",
 src=["@indra"], conf="High")

H["PERSON-280"] = dict(
 by=1983, ya="2009–present",
 ind="Hindi cinema, television and streaming",
 cb="Born on 8 August 1983 in Bareilly, Uttar Pradesh, she is married to the writer Neeraj Udhwani. Her film credits begin with Kambakkht Ishq (2009), and she wrote for television serials such as Bade Achhe Lagte Hain before moving to streaming. She wrote for the streaming series Four More Shots Please! and Call Me Bae, and in 2026 Forbes India listed her among its W-Power self-made women.",
 deb="Kambakkht Ishq (2009).",
 mw="With Shetty: Nadaaniyan (2025). Elsewhere, Half Girlfriend (2017), Shakuntala Devi (2020), Rocky Aur Rani Kii Prem Kahaani (2023), Bad Newz (2024), Sunny Sanskari Ki Tulsi Kumari (2025), and the series Four More Shots Please! and Call Me Bae.",
 rt="Romantic comedy and family drama for young, affluent urban audiences.",
 cs="Glossy, dialogue-driven screenplays, often co-written, frequently for Dharma Productions.",
 aw="Filmfare nominations in 2024, among them Best Screenplay.",
 hi="One of the busiest Hindi screenwriters of the 2020s.",
 rel="One film: Shauna Gautam's teen romantic comedy Nadaaniyan (2025), a Dharmatic Entertainment streaming release whose screenplay she wrote with Riva Razdan Kapoor and Jehan Handa. Shetty plays Rajat Jaisingh, the heroine's misogynist, unfaithful father, whose marriage to Neelu ends in divorce.",
 mic="Nadaaniyan (2025)",
 bio="Ishita Moitra came up through television and commercial comedy and became, in the 2020s, one of the writers most associated with Karan Johar's companies. She co-wrote Rocky Aur Rani Kii Prem Kahaani, Johar's return to directing, and wrote for the streaming series Four More Shots Please! and Call Me Bae. Nadaaniyan (2025), a Netflix teen romance marking Ibrahim Ali Khan's acting debut, was panned by critics; Rediff found it lacking in 'charm, chemistry and cheek'. Suniel Shetty's part is the heroine's father, a man who wanted a son and is having an affair with a younger woman. It is the last of his romantic pairings in the run: a cheating husband in a marriage under strain, played opposite Mahima Chaudhry. Karan Johar, Shauna Gautam, Riva Razdan Kapoor, Jehan Handa and Dharmatic Entertainment have rows of their own.",
 src=["@ishita"], conf="High")

H["PERSON-281"] = dict(
 by=1964, ya="1999–present",
 ind="Hindi cinema",
 cb="Born on 1 June 1964 in Surat, Gujarat, he worked for years as a session violinist for the leading composers of the 1980s and 1990s, Jatin–Lalit among them, before Sanjay Leela Bhansali gave him his first film. He scored Bhansali's next film, Devdas, then parted from him over personal differences, and had little success afterwards. In 2011 he joined the BJP in Gujarat.",
 deb="Hum Dil De Chuke Sanam (1999).",
 mw="With Shetty: Baaz: A Bird in Danger (2003). Elsewhere, Hum Dil De Chuke Sanam (1999), Devdas (2002) and part of Kisna: The Warrior Poet (2005).",
 rt="Classical and folk-based music on an epic scale.",
 cs="A violinist's melodic, classically grounded scoring.",
 aw="National Film Award for Best Music Direction and the Filmfare R. D. Burman Award for Hum Dil De Chuke Sanam.",
 hi="Composer of Sanjay Leela Bhansali's two landmark musicals of 1999–2002.",
 rel="One film: Tinu Verma's thriller Baaz: A Bird in Danger (2003), one of the films he scored after Devdas. Shetty plays Harshvardhan Bhatti, Nainital's police commissioner, who leads the hunt for a serial killer of women and is the killer himself.",
 mic="Baaz: A Bird in Danger (2003)",
 bio="Ismail Darbar's film career rose and fell with one partnership. A session violinist for most of the major Hindi composers, he was given his chance by Sanjay Leela Bhansali, and Hum Dil De Chuke Sanam won him the National Film Award at his first attempt. Devdas followed in 2002; after it the two fell out, and his later films made little mark. Baaz: A Bird in Danger, released the year after Devdas, is one of those later films. It is a murder mystery set in Nainital, and its twist is Suniel Shetty's role: the commissioner leading the investigation is the killer, steering the heroine to suspect her lover and finally dragging her to the lair where his victims are displayed. The role is the most extreme of his predatory parts of the early 2000s. Tinu Verma and Shyam Goel have rows of their own.",
 src=["@ismail"], conf="High")

H["PERSON-283"] = dict(
 by=1984, ya="2009–present",
 ind="Hindi cinema; music publishing",
 cb="Born on 25 December 1984 in Calcutta to a Sindhi family, the son of the producer Vashu Bhagnani and Pooja Bhagnani. He trained at the Lee Strasberg Theatre and Film Institute and made his acting debut in Kal Kissne Dekha (2009). From 2016 he turned mainly to producing, with his sister Deepshikha Deshmukh, and he founded the music label Jjust Music. He married the actress Rakul Preet Singh in 2024.",
 deb="Kal Kissne Dekha (2009), as an actor.",
 mw="With Shetty: Welcome to New York (2018). Elsewhere, as actor, Kal Kissne Dekha (2009), F.A.L.T.U (2011) and Youngistaan; as producer, Sarbjit (2016), Coolie No. 1 (2020) and Bell Bottom (2021).",
 rt="Youth films as an actor; star vehicles and remakes as a producer.",
 cs="A second-generation producer working within the family company.",
 aw="None recorded.",
 hi="The heir to Vashu Bhagnani's production house.",
 rel="One film, as one of its producers: Chakri Toleti's 3D comedy Welcome to New York (2018), built around an IIFA awards event in New York. Shetty is one of fourteen stars who appear as themselves at the ceremony.",
 mic="Welcome to New York (2018)",
 bio="Jackky Bhagnani began as an actor in his father's productions, starting with Kal Kissne Dekha in 2009 and the college comedy F.A.L.T.U, before moving behind the camera with his sister Deepshikha. Their run as producers began with the biopic Sarbjit and continued with remakes and star vehicles, Welcome to New York among them. That film, credited to six producers, is a comedy staged around the IIFA awards, with Diljit Dosanjh and Sonakshi Sinha as two outsiders who win trips to the ceremony and are drawn into a plot involving Karan Johar's lookalike. Suniel Shetty is one of the stars who appear as themselves, one of several self appearances that make up much of his late-2010s screen time. Vashu Bhagnani, Deepshikha Deshmukh, Chakri Toleti, Dheeraj Rattan and Wiz Films have rows of their own.",
 src=["@jackky"], conf="High")

H["PERSON-285"] = dict(
 ya="2000–present",
 ind="Hindi cinema",
 cb="Born and raised in New Delhi, he worked as a computer engineer for NIIT and became a lyricist after jam sessions with the singer Palash Sen. Ram Gopal Varma's Jungle (2000) was his first film, as both screenwriter and lyricist. His second film with Varma, Company (2002), won him the Filmfare awards for Best Dialogue and Best Story. He later wrote for Dibakar Banerjee and for Yash Raj Films.",
 deb="Jungle (2000), as screenwriter and lyricist.",
 mw="With Shetty: Jungle (2000). Elsewhere, Company (2002), Bunty Aur Babli (2005), Khosla Ka Ghosla (2006), Chak De! India (2007), Rocket Singh: Salesman of the Year (2009) and Shuddh Desi Romance (2013).",
 rt="Ordinary, often lower-middle-class Indians; work, aspiration and institutions; the unheroic protagonist.",
 cs="Close observation and the actual speech of the places his films are set in.",
 aw="Filmfare Awards for Best Dialogue and Best Story (Company) and Best Screenplay (Khosla Ka Ghosla); IIFA Best Story (Chak De! India).",
 hi="Among the writers who turned mainstream Hindi cinema towards ordinary lives in the 2000s.",
 rel="One film: Ram Gopal Varma's Jungle (2000), his debut, for which he wrote the screenplay and lyrics. Shetty plays Shivraj, the commander hunting a forest brigand who has taken tourists hostage; he dies saving the fleeing lovers. Film Information counts it among the character roles that won Shetty praise.",
 mic="Jungle (2000)",
 bio="Jaideep Sahni's first screenplay was an action thriller. Jungle (2000), directed by Ram Gopal Varma, follows a busload of tourists taken hostage by a forest brigand and the task force hunting him through the jungle. Sahni wrote it and its songs; two years later his Company, also for Varma, won seven Filmfare awards. He then moved to the observational comedies and sports dramas that define his reputation: Khosla Ka Ghosla, Bunty Aur Babli and Chak De! India. In Jungle, Suniel Shetty plays the officer Shivraj, a supporting part that dies in the climax, and Film Information's year-end review grouped it with Refugee as the roles that won him praise in 2000, a turn from lead hero to character actor. Ram Gopal Varma and Sandeep Chowta have rows of their own.",
 src=["@jaideep"], conf="High")

H["PERSON-287"] = dict(
 ya="1991–2006 (as a duo)",
 ind="Hindi cinema",
 cb="The brothers Jatin and Lalit Pandit, nephews of the classical vocalist Pandit Jasraj and brothers of the actresses Sulakshana and Vijayta Pandit. They began with Yaara Dildara (1991) and were first noticed for Khiladi and 'Pehla Nasha' from Jo Jeeta Wohi Sikandar. They split in 2006 and have worked separately since.",
 deb="Yaara Dildara (1991).",
 mw="With Shetty: Mr. Black Mr. White (2008). Elsewhere, Jo Jeeta Wohi Sikandar and Khiladi (1992), Dilwale Dulhania Le Jayenge (1995), Khamoshi: The Musical (1996), Yes Boss (1997), Kuch Kuch Hota Hai (1998), Sarfarosh (1999), Mohabbatein (2000) and Kabhi Khushi Kabhie Gham (2001).",
 rt="Melodious romantic songs for the 1990s and early-2000s love story.",
 cs="Melody-first romantic scores.",
 aw="Twelve Filmfare nominations for Best Music Director without a win, the record for most nominations without winning.",
 hi="Composers of several of the most popular Hindi romantic soundtracks of the 1990s.",
 rel="One film, and a late one: Deepak Shivdasani's caper comedy Mr. Black Mr. White (2008), whose songs they share with Shamir Tandon and Tauseef Akhtar; the film's article notes that they were composing together two years after their separation. Shetty plays Gopi, a village simpleton swept into a Goan gang's hunt for stolen diamonds.",
 mic="Mr. Black Mr. White (2008)",
 bio="Jatin–Lalit's soundtracks defined the Hindi romance of the 1990s, from Jo Jeeta Wohi Sikandar through Dilwale Dulhania Le Jayenge to Kuch Kuch Hota Hai, and earned them twelve Filmfare nominations, more than any composer who never won. Suniel Shetty's films of that decade drew instead on Anand–Milind and Nadeem–Shravan, so the duo's only credit with him comes after their 2006 split: Mr. Black Mr. White, a 2008 comedy with Arshad Warsi in which a simpleton from Punjab arrives in Goa to hand over a plot of land to a conman. The duo is one of three composer credits on the film. Bollywood Hungama saw the film as a rerun of Shetty's own Gopi Kishan. Deepak Shivdasani, Shamir Tandon, Tauseef Akhtar, Bipin Shah, White House Productions and T.A. Shah Group of Companies have rows of their own.",
 src=["@jatinlalit"], conf="High")

H["PERSON-292"] = dict(
 by=1970, ya="1989–present",
 ind="Telugu and Hindi cinema; also Tamil and Malayalam",
 cb="Born Nagulapati Srinivasa Chakravarthy in Hyderabad on 16 April 1970, he is principally an actor. He began as a student leader in Ram Gopal Varma's Telugu debut Siva (1989), repeated the role in its Hindi remake, and played the lead in Varma's Satya (1998), in a career of more than seventy films. His occasional directing began with Darwaaza Bandh Rakho, another Varma-stable production.",
 deb="Siva (1989), as an actor.",
 mw="With Shetty: Darna Zaroori Hai (2006), as one of its segment directors. Elsewhere, as actor, Siva (1989), Shiva (1990), Gulabi (1995) and Satya (1998); as director, Darwaaza Bandh Rakho.",
 rt="The Ram Gopal Varma orbit: urban crime, the underworld and horror.",
 cs="Primarily a performer; his directing is confined to Varma productions.",
 aw="Nandi Special Jury Award (Gulabi); Screen Special Jury Award (Satya).",
 hi="A significant actor of the Varma school; slight as a director.",
 rel="One film, and no shared work: in the six-story horror anthology Darna Zaroori Hai (2006) he directed the fifth story, 'A Bride's Revenge'. Shetty's story is the third, 'Accidents are Never Predicted', directed by Vivek Shah, in which he plays Vishwas Talegaonkar, whose family is held at gunpoint by a thief posing as an insurance agent.",
 mic="Darna Zaroori Hai (2006)",
 bio="J. D. Chakravarthy is in this roster because of a directing credit, but he is known as an actor: a student leader in Siva, the film that launched Ram Gopal Varma, and the lead of Satya (1998), which CNN-IBN listed among the 100 greatest Indian films. Varma's Factory gave him his directing work too. Darna Zaroori Hai (2006), a sequel to the anthology Darna Mana Hai, split its stories among seven directors, and Chakravarthy took 'A Bride's Revenge'. Suniel Shetty is in a different story, Vivek Shah's, as a father whose home is invaded; the anthology credit is the only link between them. Ram Gopal Varma, Vivek Shah, Jiji Philip, Prawaal Raman, Sajid Khan, Manish Gupta and RGV Film Company have rows of their own.",
 src=["@jdc"], conf="High")

H["PERSON-293"] = dict(
 f="Director; Writer",
 by=1963, dy=2007, ya="1991–2007",
 ind="Tamil cinema; also Hindi and Malayalam",
 cb="Born on 21 September 1963 at Thiruthuraipoondi, Tamil Nadu, he began as an assistant cinematographer and became an independent cinematographer with Priyadarshan's Malayalam film Abhimanyu (1991). He shot more than twenty films, among them Shankar's early hits Gentleman, Kaadhalan and Indian, and turned to directing in 2001. He died of a cardiac arrest in Russia on 26 June 2007, aged 43, while shooting Dhaam Dhoom; he was married to the costume designer Anees Tanveer.",
 deb="Abhimanyu (1991), as cinematographer; 12B (2001), as director.",
 mw="With Shetty: 12B (2001). Elsewhere, as cinematographer, Gentleman (1993), Kaadhalan (1994) and Indian (1996); as director, Run (2004), Ullam Ketkumae (2005), Unnale Unnale (2007) and Dhaam Dhoom (2008, posthumous).",
 rt="Youthful urban romance.",
 cs="A cinematographer-director who also shot his own films.",
 aw="Tamil Nadu State Film Award for Best Cinematographer (Kaadhalan).",
 hi="A leading Tamil cinematographer of the 1990s whose directing career was cut short.",
 rel="One film: 12B (2001), his directing debut, which he also wrote and shot. Shetty has an extended special appearance as R. Aravind, the heroine's uncle, who arrives in one branch of the story, reveals that he too wants to marry her, and sets off the misunderstanding that separates the lovers.",
 mic="12B (2001)",
 bio="Jeeva was Shankar's cameraman on Gentleman, Kaadhalan and Indian before directing films of his own, and he kept the camera for himself when he did. 12B (2001), his debut, tells a love story along two timelines that split when the hero misses or catches a bus; its screenplay is credited to the writer-director K. Bhagyaraj. Three of the four films he finished, 12B, Ullam Ketkumae and Unnale Unnale, were hits, and he died in Russia in 2007 while shooting a fifth. 12B was Suniel Shetty's first Tamil film. He plays the uncle who wants to marry the heroine, a supporting part prominent enough that the Hindi dub of 2005 was sold as his film. Harris Jayaraj, K. Bhagyaraj, Vikram Singh and Film Works have rows of their own.",
 src=["@jeeva"], conf="High")

H["PERSON-300"] = dict(
 f="Director; Writer",
 ya="1996–present",
 ind="Hindi film and television",
 cb="From an Air Force family (his father was a pilot), he was educated at The Air Force School in Delhi and Hansraj College. He acted in television serials such as Aahat and Shagun and in films including Rehnaa Hai Terre Dil Mein, Chameli and Charas before directing. His article's infobox names the actress Kunickaa as his sister and Deepak Tijori as his brother-in-law.",
 deb="Tum Milo Toh Sahi (2010), as director.",
 mw="With Shetty: Tum Milo Toh Sahi (2010). Elsewhere, as director, Fugly and Gollu Aur Pappu (2014); as actor, Rehnaa Hai Terre Dil Mein (2001), Chameli and Charas (2004).",
 rt="Interlinked Mumbai stories of love and middle-class strain; youth comedy.",
 cs="An actor-turned-director of small ensemble films.",
 aw="None recorded.",
 hi="Minor.",
 rel="One film: Tum Milo Toh Sahi (2010), which he directed and co-wrote with Sameer Siddiqui and Rajen Makhijani. Shetty plays Amit Nagpal, half of a constantly bickering couple strained by his working hours, their EMIs and their neglected son, in one of the film's three love stories; Bollywood Hungama says he plays it 'with amazing maturity'.",
 mic="Tum Milo Toh Sahi (2010)",
 bio="Kabir Sadanand spent his first fifteen years in the business as an actor, mostly in television, with supporting film roles in Rehnaa Hai Terre Dil Mein, Chameli and Charas. Tum Milo Toh Sahi (2010) was his first film as director: three Mumbai love stories, with Nana Patekar and Dimple Kapadia among the leads, that merge around a café's legal fight with a multinational. Suniel Shetty plays the husband in one of them, worn down by money, work and a neglected son. It is one of the few romantic pairings of his late career, a marriage under strain that holds. Sadanand directed Fugly and Gollu Aur Pappu four years later. Fourth Wall Entertainment, Sameer Siddiqui, Rajen Makhijani, Sandesh Shandilya and Nikhil Panchamiya have rows of their own.",
 src=["@kabir"], conf="High")

H["PERSON-301"] = dict(
 by=1937, dy=2018, ya="1971–2018",
 ind="Hindi cinema",
 cb="Born in Kabul on 22 October 1937 and raised in Kamathipura, Mumbai, he studied at Ismail Yusuf College and taught civil engineering at M. H. Saboo Siddik College of Engineering before entering films in 1971. He wrote dialogue for about 200 films and acted in more than 300. His long association with Manmohan Desai and Prakash Mehra produced many of Amitabh Bachchan's hits, and in the 1990s he wrote and acted for David Dhawan and Govinda. He died on 31 December 2018 and is buried in Brampton, Canada.",
 deb="Acting debut in Daag (1973); writing from 1971, with Roti (1974) an early major commission.",
 mw="With Shetty: Bhai (1997). Elsewhere, as writer, Dharam Veer, Amar Akbar Anthony (1977), Muqaddar Ka Sikandar (1978), Lawaaris, Coolie (1983), Sharaabi (1984) and Agneepath (1990).",
 rt="Masala dialogue: lost-and-found families, confrontation scenes, comic exchanges written for stars.",
 cs="A dialogue writer with an ear for rhythmic, quotable Urdu-inflected speech, and a comic actor who performed his own lines.",
 aw="Padma Shri, announced posthumously in January 2019.",
 hi="One of the most prolific dialogue writers of commercial Hindi cinema, and one of its most familiar character actors.",
 rel="One film: Deepak Shivdasani's gangster drama Bhai (1997), which he wrote and in which he also acts, as Inspector Lalit Kapoor. Shetty plays Kundan, an auto-rickshaw driver who becomes 'Bhai' as he kills the gangsters who murdered his younger brother; Box Office India rates it a Semi Hit.",
 mic="Bhai (1997)",
 bio="Kader Khan wrote the speech of 1970s and 1980s Hindi cinema: the dialogue of Amar Akbar Anthony, Muqaddar Ka Sikandar, Coolie and dozens of other Desai and Mehra films, before reinventing himself in the 1990s as a comic actor in the David Dhawan–Govinda comedies he often wrote as well. Bhai (1997) came late in that career. It is a revenge drama in which Suniel Shetty's Kundan, a man from the hills, flees to Mumbai with his brother, drives an auto-rickshaw, and turns killer after gangsters murder the boy, a witness to a crime. Khan wrote it and plays a police inspector in it. The film was a semi-hit and one of the solo-lead action roles that made Shetty's name; Film Information reported that Sooraj Barjatya watched it in a Bombay cinema while considering him for a role. Deepak Shivdasani, Anand–Milind, Sandeep Chowta, A. K. Abdul, Veena Advani and Yashish Enterprises have rows of their own.",
 src=["@kader"], conf="High")

H["PERSON-302"] = dict(
 f="Song composer",
 by=1973, ya="2003–present",
 ind="Hindi film and independent music",
 cb="Born on 7 July 1973 into a Kashmiri family in East Delhi, he spent much of his childhood in Meerut and studied at Delhi University by correspondence. He moved to Mumbai in 2001 and became known through 'Allah Ke Bande' (2003). His Sufi fusion band Kailasa released its first album in 2006. He composes as well as sings, for films, television themes and public campaigns such as the Swachh Bharat Abhiyan.",
 deb="'Allah Ke Bande', from Waisa Bhi Hota Hai Part II (2003), as a singer.",
 mw="With Shetty: Desi Kattey (2014), as composer. Elsewhere, as composer, Chandni Chowk to China and Dasvidaniya; as singer, 'Allah Ke Bande' and the Kailasa albums.",
 rt="Folk and Sufi devotion fused with rock.",
 cs="A singer-composer whose film work is built on his own voice and folk idiom.",
 aw="Padma Shri (2017).",
 hi="One of the most recognisable voices in Hindi film and Sufi-pop music since the 2000s.",
 rel="One film: Anand Kumar's Desi Kattey (2014), whose soundtrack he composed. Shetty plays Lieutenant Major Suryakant Rathore, the army officer who trains two small-town gunmen as competitive shooters; Rediff calls him 'this modern-day Thakur Baldev Singh'.",
 mic="Desi Kattey (2014)",
 bio="Kailash Kher's career rests on his voice: after 'Allah Ke Bande' made him known in 2003, he became a leading playback singer for songs of devotion and longing, and with his band Kailasa a star of Sufi rock. He composes occasionally, and Desi Kattey (2014) is one of the films whose whole soundtrack is his. The film is a small-town drama about two young gunmen, Gyani and Pali, caught up in gang violence until an army officer sets out to make them champion shooters. Suniel Shetty plays that officer, a mentor rather than a hero, in one of the supporting roles that mark his 2010s work. Anand Kumar, Anand Kumar Productions, Aaryaan Saxena and Rahul Ramchandani have rows of their own.",
 src=["@kailash"], conf="High")

H["PERSON-305"] = dict(
 by=1972, ya="1989–present",
 ind="Hindi cinema and television",
 cb="Born Rahul Kumar Johar in Mumbai on 25 May 1972, the son of the producer Yash Johar, he worked as an assistant director on Dilwale Dulhania Le Jayenge, also playing a minor role as a friend of Shah Rukh Khan's character, before directing Kuch Kuch Hota Hai (1998). He took over his father's Dharma Productions and made it a leading studio and launchpad for new actors and directors, with its digital subsidiary Dharmatic Entertainment from 2018. He has hosted the talk show Koffee with Karan since 2004.",
 deb="Kuch Kuch Hota Hai (1998), as director.",
 mw="With Shetty: Nadaaniyan (2025), as producer. Elsewhere, Kuch Kuch Hota Hai (1998), Kabhi Khushi Kabhie Gham (2001), My Name Is Khan (2010), Ae Dil Hai Mushkil (2016), Rocky Aur Rani Kii Prem Kahaani (2023), and as producer Raazi (2018) and Shershaah (2021).",
 rt="Family, love triangles and emotional melodrama in affluent settings.",
 cs="Glossy, emotionally heightened ensemble drama.",
 aw="Four National Film Awards; eight Filmfare Awards, including Best Director for Kuch Kuch Hota Hai and My Name Is Khan; Padma Shri (2020).",
 hi="Turned Dharma Productions into one of the leading Hindi studios and launched the careers of many actors and directors.",
 rel="One film credit: Shauna Gautam's Nadaaniyan (2025), produced with Apoorva Mehta and Somen Mishra under Dharmatic Entertainment for Netflix. Shetty plays Rajat Jaisingh, the heroine's unfaithful father. Johar also appears in Welcome to New York (2018), in which Shetty is one of the guest stars, but holds no credit on it.",
 mic="Nadaaniyan (2025)",
 bio="Karan Johar has shaped mainstream Hindi cinema for more than a quarter of a century, first as the director of Kuch Kuch Hota Hai and Kabhi Khushi Kabhie Gham, then as the head of Dharma Productions, the company that launched a generation of stars. Suniel Shetty's career ran alongside his for decades without meeting it; Johar's films of the 1990s and 2000s drew on other leading men. Their only credit together is Nadaaniyan, a 2025 Netflix teen romance from Dharmatic Entertainment, Dharma's digital subsidiary, directed by Johar's former assistant Shauna Gautam and launching Ibrahim Ali Khan. Shetty, as the heroine's philandering father, plays opposite Mahima Chaudhry in the older supporting cast. Shauna Gautam, Apoorva Mehta, Somen Mishra, Adar Poonawalla, Ishita Moitra and Dharmatic Entertainment have rows of their own.",
 src=["@karan", "SOURCE-553"], conf="High")

H["PERSON-307"] = dict(
 by=1961, ya="1985–present",
 ind="Hindi film and television",
 cb="Born on 25 April 1961, a Kashmiri Pandit, he began in television, writing and acting in the 1985 series Rajani and then writing, producing and directing the detective series Tehkikaat. In films he became known as the writer of the 1990s hits Dilwale, Diljale and Deewane before directing films of his own from 2004. He was married to the actress Priya Tendulkar from 1988; they separated in 1995, and he married Arti Razdan in 2002.",
 deb="Television with Rajani (1985); his best-known film writing credit is Dilwale (1994).",
 mw="With Shetty: Dilwale (1994). Elsewhere, as writer, Diljale and Deewane; as director, Girlfriend and Hawas (2004), Souten: The Other Woman and Umar (2006), Mr. Bhatti on Chutti (2012) and Hindutva Chapter One (2022).",
 rt="Romantic melodrama in the 1990s; provocative sexual and social themes as a director.",
 cs="A television-trained writer of commercial romance; as director, controversial subjects on small budgets.",
 aw="None recorded.",
 hi="Writer of several commercial hits of the 1990s.",
 rel="One film: Harry Baweja's Dilwale (1994), which he wrote. Shetty plays Inspector Vikram Singh, who proves that an asylum inmate is sane, reunites him with the woman Vikram secretly loves himself, and ends driving the couple away. The role earned Shetty a Filmfare nomination for Best Supporting Actor, and Box Office India rates the film a Hit.",
 mic="Dilwale (1994)",
 bio="Karan Razdan made his name in television with Rajani and Tehkikaat, and in the 1990s wrote some of Hindi cinema's most popular romantic melodramas. Dilwale (1994), directed by Harry Baweja, is the best known: a love story in which Ajay Devgn's hero is framed and committed to an asylum, and a policeman who loves the same woman sets out to free him. Suniel Shetty's Vikram is the sacrificial friend, the role that brought him a Filmfare nomination for Best Supporting Actor in one of his biggest early hits. It is also the clearest early example of a figure that recurs in his work, the man who loves the heroine and gives her up. Razdan later directed films of his own on deliberately controversial subjects, from Girlfriend to Hindutva. Harry Baweja, Paramjeet Baweja, Nadeem–Shravan, Sameer Anjaan and S. P. Creations have rows of their own.",
 src=["@razdan"], conf="High")

H["PERSON-309"] = dict(
 by=1917, dy=2012,
 ind="Punjabi, Urdu, Hindi and English literature; broadcasting",
 cb="Born on 1 March 1917 at Dhamyal in Rawalpindi District, now in Pakistan, he studied at Forman Christian College, Lahore, and began his career with All India Radio, which he later served as director. He was Secretary and Director of the National Book Trust from 1966 to 1973 and was nominated to the Rajya Sabha in August 1997. He wrote short stories, novels, dramas and plays in four languages. He died on 26 January 2012.",
 deb="His professional career began at All India Radio.",
 mw="With Shetty: Dus Kahaniyaan (2007), as one of its writers. Elsewhere, short-story collections including Dangar, Ikk Chhit Chananh Di and Nawan Ghar.",
 rt="Punjabi life and Partition-era experience, in short fiction above all.",
 cs="A short-story writer working across Punjabi, Urdu, Hindi and English.",
 aw="Padma Bhushan (1988); Sahitya Akademi Fellowship (2007).",
 hi="One of the most honoured Punjabi writers of the twentieth century.",
 rel="One film, at a distance: he is listed among the thirteen writers of Sanjay Gupta's anthology Dus Kahaniyaan (2007), but the article does not say which of the ten stories is his. Shetty plays Nawab, one of two gangsters, in 'Rise & Fall', the last story; nothing links Duggal to that segment.",
 mic="Dus Kahaniyaan (2007)",
 bio="Kartar Singh Duggal was a literary figure, not a film writer: a short-story writer in Punjabi and three other languages, a broadcaster with All India Radio, head of the National Book Trust and a nominated member of the Rajya Sabha. He received the Padma Bhushan in 1988 and the Sahitya Akademi's highest honour, its Fellowship, in 2007, the year Dus Kahaniyaan was released, when he was ninety. His credit on Sanjay Gupta's ten-story anthology is presumably for the source of one segment, but the film's article lists the writers without assigning them, and which story is his is not documented. Suniel Shetty's segment is the gangster tale that closes the film. Sanjay Gupta, Meghna Gulzar, Gulzar, Hansal Mehta, Javed Siddiqui and White Feather Films have rows of their own.",
 src=["@duggal"], conf="Medium")

H["PERSON-310"] = dict(
 f="Song composer",
 by=1973, ya="1992–present",
 ind="Tamil cinema; a few Hindi films",
 cb="Born on 29 June 1973, the eldest son of the composer Ilaiyaraaja; his brother Yuvan Shankar Raja and sister Bhavatharini are also composers and singers. He played keyboard on one of his father's songs at 13, arranged recordings for him, and composed his first song for Pandiyan (1992). His full debut as a composer was the Tamil film Alexander (1996), and his Hindi debut, Grahan, won him the Filmfare R. D. Burman Award.",
 deb="A song in Pandiyan (1992); first full score, Alexander (1996).",
 mw="With Shetty: Mukhbiir (2008). Elsewhere, Alexander (1996), Ullaasam (1997), Naam Iruvar Nammaku Iruvar and Dumm Dumm Dumm, and in Hindi Grahan (2001).",
 rt="Melodic Tamil film songs of the late 1990s and early 2000s.",
 cs="Trained in his father's studio as keyboard player and arranger.",
 aw="Filmfare R. D. Burman Award for New Music Talent (Grahan).",
 hi="A composer of the Ilaiyaraaja family, best known for his work around 2000.",
 rel="One film: Mani Shankar's informer thriller Mukhbiir (2008), whose songs were split among four composers, Pritam, Sandeep Chowta, Shashi Preetam and Karthik Raja. Shetty plays Rehman, a supporting figure whose exit Bollywood Hungama calls 'sudden'.",
 mic="Mukhbiir (2008)",
 bio="Karthik Raja grew up in Ilaiyaraaja's studio, playing keyboards and arranging for his father before composing on his own. His best-known work belongs to the Tamil cinema of the late 1990s, with Ullaasam and Dumm Dumm Dumm among his hits, and his Hindi debut, Grahan, won the Filmfare award for new music talent. His few later Hindi credits include a share of the songs of Mukhbiir (2008), a thriller about a police informer who infiltrates gangs under a series of false identities while corrupt policemen threaten to expose him. Suniel Shetty's role is a supporting one; the sources describe little more than its abrupt end. Mani Shankar, Pritam, Sandeep Chowta and Shashi Preetam have rows of their own.",
 src=["@karthik"], conf="High")

H["PERSON-312"] = dict(
 f="Writer",
 ya="2008–present (as an actor)",
 ind="Hindi film and television",
 cb="Ruslaan's infobox lists Kavin Dave, unlinked, among its three screenwriters. Wikipedia's only Kavin Dave is an actor born on 12 November 1984, known for Mumbai Meri Jaan (2008), My Name Is Khan, the sitcom Rishta.com and the role of Rakesh Jhunjhunwala in Scam 1992; his article lists only acting roles and does not mention Ruslaan. Whether the screenwriter and the actor are the same man is not established.",
 deb="Ruslaan (2024) is the only writing credit located.",
 mw="With Shetty: Ruslaan (2024). If the same person, as an actor, Mumbai Meri Jaan (2008), My Name Is Khan (2010), Kick (2014) and Scam 1992 (2020).",
 rt="Not documented for the writer.",
 cs="Not documented.", aw="None recorded.", hi="Not independently documented as a writer.",
 rel="One film: Karan Lalit Butani's espionage thriller Ruslaan (2024), whose screenplay is credited to Yunus Sajawal, Mohit Srivastava and Kavin Dave. Shetty has a cameo as Shinoy, which Film Information calls 'a tiny role'.",
 mic="Ruslaan (2024)",
 bio="Kavin Dave is credited with Yunus Sajawal and Mohit Srivastava on the screenplay of Ruslaan (2024), an action thriller about a terrorist's son, raised by an anti-terrorism officer, who joins the intelligence service to clear his name. The credit is unlinked, and the only Kavin Dave with a Wikipedia article is an actor whose filmography runs from Mumbai Meri Jaan to Scam 1992 and records no writing at all, so the identification is unconfirmed. Suniel Shetty's part is a cameo, one of the brief appearances that make up much of his 2020s filmography. Karan Lalit Butani, Yunus Sajawal, Mohit Srivastava, Shiva, Ramana Rao Rudrapati and K. K. Radhamohan have rows of their own.",
 src=["@kavin"], conf="Low")

H["PERSON-314"] = dict(
 f="Writer",
 by=1953, dy=2026, ya="1977–2026",
 ind="Tamil cinema",
 cb="Born Krishnaswamy Bhagyaraj at Vellankoil near Gobichettipalayam on 7 January 1953, he began in the mid-1970s as an assistant director to G. Ramakrishnan and Bharathiraja, writing scripts and dialogue while taking small acting roles. From the early 1980s he directed films in which he usually played the lead, wrote and directed more than 25 in all, and acted in over 75. He also edited the Tamil weekly Bhagya, wrote novels, entered politics, and directed a few Hindi remakes of his own films. He died on 27 June 2026.",
 deb="Assistant director from the mid-1970s; director from the early 1980s.",
 mw="With Shetty: 12B (2001), as screenwriter. Elsewhere, Mouna Geethangal, Mundhanai Mudichu (1983), Chinna Veedu and the Hindi remake Aakhree Raasta (1986).",
 rt="Small-town Tamil life, marriage and its embarrassments, comedy grounded in social awkwardness.",
 cs="A writer-director-star who controlled script, direction and lead performance.",
 aw="Tamil Nadu State Film Award for Best Dialogue Writer (Puthiya Vaarpugal); Filmfare Award for Best Actor – Tamil (Mundhanai Mudichu); SIIMA Lifetime Achievement Award (2014).",
 hi="One of the most influential Tamil writer-directors of the 1980s.",
 rel="One film: Jeeva's 12B (2001), on which he has the screenplay credit and Jeeva the writing credit. Shetty has an extended special appearance as R. Aravind, the heroine's uncle, whose proposal sets off the misunderstanding that separates the lovers.",
 mic="12B (2001)",
 bio="K. Bhagyaraj was one of the dominant figures of 1980s Tamil cinema, a writer-director who starred in his own domestic comedies and whose films were remade in other languages; his filmography includes the Hindi Aakhree Raasta (1986), a remake of his Oru Kaidhiyin Diary. By 2001 he was a senior figure, and 12B, the directing debut of the cinematographer Jeeva, a romance told along two timelines that split on a missed bus, carries his screenplay credit. Suniel Shetty's role, the heroine's older relative who wants to marry her, was his first Tamil part. Bhagyaraj died in June 2026. Jeeva, Harris Jayaraj, Vikram Singh and Film Works have rows of their own.",
 src=["@bhagyaraj"], conf="High")
