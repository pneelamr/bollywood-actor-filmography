# Phase 3 batch 7, part B: search-backed and credit-only rows (PERSON-271..315).
WP = "https://en.wikipedia.org/wiki/"
def SRCH(q):
    import urllib.parse
    return "https://en.wikipedia.org/w/index.php?search=" + urllib.parse.quote_plus(q) + "&ns0=1&fulltext=1"

def S(name, q, claims):
    return ('Wikipedia search: "%s"' % name, SRCH(q), claims, "s")

SRC_B = {
 "ws276": S("Himanshu Brahmbhatt", 'insource:"Himanshu Brahmbhatt"', "Himanshu Brahmbhatt is credited as director of Vishwasghaat (1996), 'a 1996 Bollywood action film directed by Himanshu Brahmbhatt', and of Rog (2005), a romantic thriller written by Mahesh Bhatt and produced by Pooja Bhatt, based on the Hollywood film Laura (1944), with Irrfan Khan, Himanshu Malik and Ilene Hamann."),
 "ws289": S("Jay Dev Banerjee", 'insource:"Jay Dev Banerjee"', "Jay Dev Banerjee is listed after Madhur Bhandarkar in the director field of Page 3 (2005), whose lead credits Bhandarkar alone; with Sudhir Mishra as director of Inkaar (2013, Viacom18 Motion Pictures); with V. K. Prakash as writer-director, and among the producers, of Kaagaz 2 (2024); in the director fields of the series Siyaasat (2014, The EPIC Channel; also producer) and Bard of Blood (2019, with Ribhu Dasgupta); and as a producer of the Bengali films Abohomaan (2010, Rituparno Ghosh) and Autograph (2010, Srijit Mukherji) and the MX Player series Hello Mini."),
 "ws290": S("Jay Master", 'insource:"Jay Master"', "Jay Master is credited as a writer of De Dana Dan (2009, with Suresh Krishnan and Priyadarshan), Khatta Meetha (2010, written and directed by Priyadarshan, produced by Dhilin Mehta and Twinkle Khanna under Shree Ashtavinayak Cine Vision and Hari Om Entertainment) and Will You Marry Me? (2012, Aditya Datt), and on the screenplay of Ek Chatur Naar (2025, Umesh Shukla)."),
 "ws291": S("Jayraj Productions", 'insource:"Jayraj Productions"', "Jayraj Productions is the studio on Balwaan (1992) and on Ab...Bas! (2004), a romantic thriller directed by Rajesh Singh and produced by Raju Mavani, with Diana Hayden and Shawar Ali, inspired by the Hollywood film Enough (2002)."),
 "ws295": S("Jeffrey Gee Chin", 'insource:"Jeffrey Gee Chin"', "Jeffrey Gee Chin directed Mosagallu (2021); Vishnu Manchu's article calls it 'a crossover film directed by American filmmaker Jeffrey Gee Chin based on the world's biggest IT Scam, filmed in India and USA'. Sei Fujii's article says a film about the Japanese-American activist, shown at the Los Angeles Asian Pacific Film Festival and winner of more than 18 awards in the US, 'was directed by Jeffrey Gee Chin, a Chinese-American', with Chris Tashima as Fujii; Richard Chew's credits list Lil Tokyo Reporter (2012), directed by Jeffrey Gee Chin."),
 "ws296": S("Jehan Handa", 'insource:"Jehan Handa"', "Jehan Handa is credited on the screenplay of Nadaaniyan (2025, with Ishita Moitra and Riva Razdan Kapoor) and as a writer of Sarzameen (2025, Kayoze Irani; Dharma Productions) and Aap Jaisa Koi (2025, Vivek Soni; Dharmatic Entertainment for Netflix), whose story 'was conceived by Radhika Anand who also wrote the screenplay, with Jehan Handa coming on board later'; a review quoted in the article on the series Showtime (2024) names him as a dialogue writer with Karan Sharma; Vipin Handa's article lists him as Vipin Handa's son."),
 "ws297": S("Jiji Philip", 'insource:"Jiji Philip"', "Jiji Philip is credited as director of Story 4, 'Ghostly Audition', of Darna Zaroori Hai (2006) and of My Wife's Murder (2005), a thriller produced by Ram Gopal Varma with the Anil Kapoor Film Company under RGV Film Company, with Anil Kapoor, Suchitra Krishnamurti, Boman Irani and Nandana Sen, a remake of Varma's Telugu film Madhyanam Hathya (2004); that article's lead spells him Jijy Philip. K Sera Sera Limited's filmography table lists My Wife's Murder with director Jiji Philip and writer Atul Sabharwal."),
 "ws298": S("John Stewart Eduri", 'insource:"John Stewart Eduri"', "John Stewart Eduri is credited with the background score of Border 2 (2026) and, among others, Happy New Year and Humpty Sharma Ki Dulhania (2014), Badrinath Ki Dulhania (2017), Dhadak and Thugs of Hindostan (2018), Good Newwz and Batla House (2019), Gunjan Saxena: The Kargil Girl (2020), Shershaah (2021), Jugjugg Jeeyo and Govinda Naam Mera (2022), the Telugu Naa Peru Surya (2018, with Vishal–Shekhar) and the series Mirzapur; the 67th Filmfare Awards list him among the nominees for Shershaah; Dhadak's article calls him Shashank Khaitan's regular collaborator."),
 "ws299": S("Jyoti Pictures", 'insource:"Jyoti Pictures"', "A studio named Jyoti Pictures is credited, with Aashna Arts, on Karz: The Burden of Truth (2002, produced by Kaushal Godha), and on the Marathi film Maherchi Sadi (1991), produced and directed by Vijay Kondke; Susarla Dakshinamurthi's filmography lists a Telugu film, Setu Bandhanam (1947), under a Jyoti Pictures. No source links the three."),
 "ws306": S("Karan Lalit Butani", 'insource:"Karan Lalit Butani"', "Karan Lalit Butani directed Phamous (2018), a romantic crime film with Jimmy Sheirgill, Shriya Saran, Kay Kay Menon, Pankaj Tripathi and Jackie Shroff, produced by Raj Khatri and Amitabh Chandra, for which he also has the story credit and shares the screenplay with Puneet Sharma; and Ruslaan (2024), produced by Ramana Rao Rudrapati and K. K. Radhamohan."),
 "ws315": S("Kiran Korrapati", 'insource:"Kiran Korrapati"', "Kiran Korrapati wrote and directed Ghani (2022), produced by Renaissance Pictures and Allu Bobby Company, with Varun Tej as a boxer; he produced Vimanam (2023), a Telugu drama written and directed by Siva Prasad Yanala with Samuthirakani, under Kiran Korrapati Creative Works with Zee Studios."),
}

H = {}
H["PERSON-273"] = dict(
 ind="Hindi cinema",
 cb="One of the four Chauhan family co-producers of Kesari Veer (2025), with Rajen, Suhraj and Ohm Chauhan, on a film written, co-directed and produced by Kanubhai Chauhan of Chauhan Studios. She has no Wikipedia article, and a search finds no other credit.",
 deb="Kesari Veer (2025), the only credit located.",
 mw="With Shetty: Kesari Veer (2025).",
 rt="Historical action drama.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Kesari Veer (2025), directed by Prince Dhiman and Kanubhai Chauhan, about the defence of the Somnath temple against Zafar Khan's army. Shetty is top-billed as Vegdaji, a Bhil chieftain who drives away his adoptive daughter's Rajput suitor and then fights to the death beside him.",
 mic="Kesari Veer (2025)",
 bio="Heena Chauhan is credited as a co-producer of Kesari Veer (2025), one of five members of the Chauhan family on the film's producer list. Chauhan Studios made the film as a family enterprise, with Kanubhai Chauhan writing, producing and co-directing it. Nothing else about her is documented. The film is a historical action drama about the fourteenth-century defence of the Somnath temple. It gave Suniel Shetty, by then mostly a supporting actor, top billing as a Shiva-devoted chieftain who renounced violence and takes up arms again, with Vivek Oberoi and Sooraj Pancholi; the role also continues his late-career figure of the father who stands in the way of a daughter's suitor. Kanubhai Chauhan, Rajen Chauhan, Suhraj Chauhan, Ohm Chauhan, Prince Dhiman and Chauhan Studios have rows of their own.",
 src=["SOURCE-588"], conf="Medium")

H["PERSON-274"] = dict(
 ind="Hindi cinema",
 cb="One of three producers credited, with Rajesh Bhatia and Sudesh Iyer, on Yeh Teraa Ghar Yeh Meraa Ghar (2001). He has no Wikipedia article, and a search finds only namesakes (an accounting academic and a translator of Gujarati fiction).",
 deb="Yeh Teraa Ghar Yeh Meraa Ghar (2001), the only film credit located.",
 mw="With Shetty: Yeh Teraa Ghar Yeh Meraa Ghar (2001).",
 rt="Comedy.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Priyadarshan's comedy Yeh Teraa Ghar Yeh Meraa Ghar (2001). Shetty has the comic lead as Dayashankar Pandey, a debt-ridden villager who tries every means to evict the widow and children living in his late father's house in the city, spars with the elder daughter Saraswati and ends by marrying her.",
 mic="Yeh Teraa Ghar Yeh Meraa Ghar (2001)",
 bio="Hemang Desai is one of three producers credited on Yeh Teraa Ghar Yeh Meraa Ghar (2001), and nothing else about him is documented. The film, Priyadarshan's Hindi version of a Malayalam comedy by Sathyan Anthikkad, put Suniel Shetty in an unaccustomed role: a comic lead, a villager in debt who comes to the city to evict a family of tenants and is worn down by them. His sparring with Mahima Chaudhry's Saraswati turns into marriage, the one rivals-to-lovers romance in his films of the early 2000s, at a time when his other roles were turning possessive or villainous. Priyadarshan, Rajesh Bhatia, Sudesh Iyer, Neeraj Vora and Sathyan Anthikkad have rows of their own.",
 src=[], conf="Low")

H["PERSON-275"] = dict(
 ind="Marathi cinema",
 cb="Co-director, with Rahul Thackeray, of the Marathi film Raada Rox (2011), according to an Apple TV listing; the film has no Wikipedia article. He has no article himself, and a search finds no other credit.",
 deb="Raada Rox (2011), the only credit located.",
 mw="With Shetty: Raada Rox (2011).",
 rt="Not documented.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Raada Rox (2011), in which Shetty makes a guest appearance as himself, alongside Juhi Chawla and Sukhwinder Singh; no synopsis or review describing his scene was located.",
 mic="Raada Rox (2011)",
 bio="Heramb S. Khot is known only as the co-director, with Rahul Thackeray, of Raada Rox (2011), a Marathi film whose producer, Smita Thackeray, told a blog before its release that Suniel Shetty supported the project. The film has no Wikipedia article and little coverage, and Shetty's part in it is a guest appearance as himself whose content is undocumented. It is his earliest Marathi film, although Aa Bb Kk's article calls that later film his Marathi debut. Rahul Thackeray has a row of his own.",
 src=["SOURCE-125", "SOURCE-126"], conf="Low")

H["PERSON-276"] = dict(
 ind="Hindi cinema",
 cb="A director credited on two Hindi films nine years apart: Vishwasghaat (1996) and Rog (2005), a romantic thriller written by Mahesh Bhatt and produced by Pooja Bhatt. He has no Wikipedia article.",
 deb="Vishwasghaat (1996), the earliest credit located.",
 mw="With Shetty: Vishwasghaat (1996). Elsewhere, Rog (2005).",
 rt="Action in 1996; noir romance in Rog, a version of Laura (1944).",
 cs="Not documented.", aw="None recorded.", hi="Minor; Rog is his better-known film.",
 rel="One film: Vishwasghaat (1996), a solo lead for Shetty as Avinash Saxena, a poor young wrestler who is wanted for a gangster's murder and turns up posing as a doctor, romancing that doctor's mentally unstable girlfriend.",
 mic="Vishwasghaat (1996)",
 bio="Himanshu Brahmbhatt directed Vishwasghaat in 1996, one of the run of solo action leads that followed Suniel Shetty's early success, and returned nine years later with Rog, a thriller written by Mahesh Bhatt and produced by Pooja Bhatt, with Irrfan Khan, based on the Hollywood film Laura (1944). Vishwasghaat itself is thinly documented: Shetty's Avinash, raised in poverty by his grandfather, fights his way into trouble with a gangster and the police and disappears, to be found living under a doctor's identity with the doctor's girlfriend. What the plot's revelations lead to is not recorded. Pradeep Shirodkar, Revati Films, Dilip Shukla and Shyam Surender have rows of their own.",
 src=["@ws276"], conf="Medium")

H["PERSON-282"] = dict(
 f="Background-score composer",
 ind="Hindi cinema",
 cb="Credited as 'Jackie', with Sandeep, for the background score of Khel – No Ordinary Game (2003); the film's article says 'the background score of the movie was done by Sandeep and Jackie'. No surname is given, he has no Wikipedia article, and a search finds no other credit. Whether Sandeep and Jackie worked as a duo is not stated.",
 deb="Khel – No Ordinary Game (2003), the only credit located.",
 mw="With Shetty: Khel – No Ordinary Game (2003).",
 rt="Not documented.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Yusuf Khan's thriller Khel – No Ordinary Game (2003), produced by Shetty himself under Popcorn Motion Pictures. Shetty plays the villain, Dev Mallya, a corrupt tycoon who frames the heroine's lover and buys the police and both lawyers so that he can marry her; Box Office India rates it a Flop.",
 mic="Khel – No Ordinary Game (2003)",
 bio="Jackie is the second of two first names, with Sandeep, credited for the background score of Khel – No Ordinary Game (2003), and nothing more about him can be established. Khel was Suniel Shetty's own production, and he cast himself against type as its antagonist, a tycoon who courts an interior designer and her mother, has her lover jailed for life through bribed officials and is finally exposed by a police officer. The film is one of the possessive, predatory roles that define his work between 2000 and 2004. It flopped. Sandeep, Yusuf Khan, Popcorn Motion Pictures, Babbu Mann, Daboo Malik and Galaxy Entertainment Corp. Ltd. have rows of their own.",
 src=[], conf="Low")

H["PERSON-284"] = dict(
 ind="Hindi cinema",
 cb="Credited as director of Barood (The Fire) A Love Story (2010) on Box Office India's cast-and-crew page; the film has no Wikipedia article. He has no article himself, and a search finds no other credit.",
 deb="Barood (The Fire) A Love Story (2010), the only credit located.",
 mw="With Shetty: Barood (The Fire) A Love Story (2010).",
 rt="Not documented.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Barood (The Fire) A Love Story, released in 2010 in 25 screens after years on the shelf; search summaries trace it to a mid-1990s production called Dwand Yudh, which Shetty left after shooting his scenes. He is billed first, as Shakti; Box Office India records a total nett of ₹28 lakh and a verdict of Disaster.",
 mic="Barood (The Fire) A Love Story (2010)",
 bio="Jagdish C. Pandey is the director credited by Box Office India on Barood (The Fire) A Love Story, a film released in November 2010 with Suniel Shetty billed as its lead. Search summaries suggest it began in the mid-1990s as Dwand Yudh, shot with Shetty and Shilpa Shirodkar, and was re-titled and re-cut by its producer after he left, so the credit may cover a film assembled long after it was shot; whether Pandey directed the original shoot is not documented. No synopsis or review was found, and its release on 25 screens took ₹28 lakh. Chintoo Bihani, Sadhan Kumar Das, Ullhas Mhatre, Snehajog Films and Bhoopi–Kanakraj have rows of their own.",
 src=["SOURCE-098", "SOURCE-097"], conf="Low")

H["PERSON-286"] = dict(
 ind="Hindi cinema",
 cb="One of the six directors of Sanjay Gupta's anthology Dus Kahaniyaan (2007), the only one without a Wikipedia article; the film's article does not say which of the ten stories he directed. A search finds no other credit.",
 deb="Dus Kahaniyaan (2007), the only credit located.",
 mw="With Shetty: Dus Kahaniyaan (2007).",
 rt="Not documented.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film, and probably no shared work: Dus Kahaniyaan (2007), in which Shetty plays Nawab, one of two gangsters, in 'Rise & Fall', the last story. The article does not assign the ten stories to directors, so whether Dhodhi directed Shetty's segment is unknown.",
 mic="Dus Kahaniyaan (2007)",
 bio="Jasmeet Dhodhi is named in Dus Kahaniyaan's opening sentence as the sixth of its directors, after Sanjay Gupta, Apoorva Lakhia, Meghna Gulzar, Rohit Roy and Hansal Mehta, and is the only one of them without an article or any other recorded film. The anthology, produced by Gupta's White Feather Films, packs ten short stories into one feature, from a marital fable to Suniel Shetty's gangster tale 'Rise & Fall', which Rediff likened to City of God. Which story Dhodhi directed is not stated in any source used here. Sanjay Gupta, Apoorva Lakhia, Meghna Gulzar, Rohit Roy, Hansal Mehta and White Feather Films have rows of their own.",
 src=[], conf="Low")

H["PERSON-288"] = dict(
 ind="Hindi cinema",
 cb="The credited producer of Judge Mujrim (1997), made under the Shiv Shakti Productions banner. He has no Wikipedia article, and a search finds no other credit.",
 deb="Judge Mujrim (1997), the only credit located.",
 mw="With Shetty: Judge Mujrim (1997).",
 rt="Action drama.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Jagdish A. Sharma's Judge Mujrim (1997). Shetty plays Sunil, the lover of a police inspector, sentenced to hang for a murder committed by a look-alike planted by a don; the judge who condemned him, the inspector's brother, breaks him out, and the two flee police and gangsters together.",
 mic="Judge Mujrim (1997)",
 bio="Jayant B. Shah is credited as producer of Judge Mujrim (1997), and nothing else about him is documented. The film, directed by Jagdish A. Sharma, is a two-hero action drama built on a judicial twist: Jeetendra's judge sees Suniel Shetty's Sunil apparently commit a murder, sends him to the gallows, and then, learning that the killer was a planted double, breaks him out of prison. Shetty's romance with the judge's sister, a police inspector, is one of the sourced pairings of his 1990s work, and the trade press dated the film's release to 12 September 1997. Jagdish A. Sharma, Shiv Shakti Productions, Bappi Lahiri and Naeem–Ejaz have rows of their own.",
 src=[], conf="Low")

H["PERSON-289"] = dict(
 ind="Hindi and Bengali film; streaming television",
 cb="Listed second, after Madhur Bhandarkar, in Page 3's director field, though the article's lead credits Bhandarkar alone. He has no Wikipedia article, but a search finds a consistent pattern of second-listed director and producer credits: Inkaar (2013) with Sudhir Mishra, Kaagaz 2 (2024) with V. K. Prakash, and the series Siyaasat (2014) and Bard of Blood (2019), plus producer credits on the Bengali films Abohomaan and Autograph (2010) and the series Hello Mini. What his role on Page 3 was is not documented.",
 deb="Page 3 (2005), the earliest credit located.",
 mw="With Shetty: Page 3 (2005). Elsewhere, Abohomaan and Autograph (2010, producer), Inkaar (2013), Siyaasat (2014), Bard of Blood (2019) and Kaagaz 2 (2024).",
 rt="Prestige drama and thrillers, often for studios and streaming services.",
 cs="Not documented; his credits are usually shared with a better-known director.",
 aw="None recorded.",
 hi="Not independently documented.",
 rel="One film: Madhur Bhandarkar's Page 3 (2005), in which Shetty appears as himself; the article's cast list now names 'Sunil Shetty as himself (cameo appearance)'.",
 mic="Page 3 (2005)",
 bio="Jay Dev Banerjee's name appears beside better-known directors on a string of productions: Madhur Bhandarkar on Page 3, Sudhir Mishra on Inkaar, V. K. Prakash on Kaagaz 2 and Ribhu Dasgupta on the Netflix series Bard of Blood. He is also credited as producer on two 2010 Bengali films, Rituparno Ghosh's Abohomaan and Srijit Mukherji's debut Autograph. The pattern suggests a producer or associate-director role rather than authorship, but no source describes his work, and Page 3's own article credits its direction to Bhandarkar. Page 3, a drama about Mumbai's celebrity press that won the National Film Award for Best Feature Film, includes a cameo by Suniel Shetty as himself, one of his several self appearances. Madhur Bhandarkar, Bobby Pushkarna, Kavita Pushkarna, Manoj Tyagi and Nina Arora have rows of their own.",
 src=["@ws289"], conf="Low")

H["PERSON-290"] = dict(
 ind="Hindi cinema",
 cb="A writer with no Wikipedia article. A search finds four writing credits from 2009 to 2025, two of them on Priyadarshan comedies: De Dana Dan (2009) and Khatta Meetha (2010), then Will You Marry Me? (2012) and the screenplay of Ek Chatur Naar (2025).",
 deb="De Dana Dan (2009), the earliest credit located.",
 mw="With Shetty: De Dana Dan (2009). Elsewhere, Khatta Meetha (2010), Will You Marry Me? (2012) and Ek Chatur Naar (2025).",
 rt="Ensemble farce and romantic comedy; a black-comedy thriller in 2025.",
 cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Priyadarshan's farce De Dana Dan (2009), which he co-wrote with Suresh Krishnan and Priyadarshan. Shetty plays Ram Mishra, a broke courier in Singapore whose plot to kidnap his employer's dog for ransom, so that his girlfriend's parents will accept him, collapses into a hotel farce; Box Office India rates it Average.",
 mic="De Dana Dan (2009)",
 bio="Jay Master is a writer of comedies with no article of his own, credited on two Priyadarshan films, De Dana Dan and Khatta Meetha, and later on Aditya Datt's Will You Marry Me? and Umesh Shukla's Ek Chatur Naar. De Dana Dan reunited Suniel Shetty with Akshay Kumar and Paresh Rawal in a Priyadarshan farce, with two indebted friends in Singapore scheming to kidnap a dog for ransom and every thread converging on one hotel. Shetty's Ram is a hapless lover whose girlfriend's rich parents will not accept him, a rare romantic lead in his late-2000s work and one of the five pairings he has after 2007. Priyadarshan, Suresh Krishnan, Ratan Jain, Ganesh Jain and Venus Records & Tapes have rows of their own.",
 src=["@ws290"], conf="Medium")

H["PERSON-291"] = dict(
 f="Production banner; Writer",
 ind="Hindi cinema",
 cb="The banner of the producer Raju Mavani, credited as studio on Balwaan (1992), which Mavani produced, and on Ab...Bas! (2004), also produced by him. It has no Wikipedia article. Balwaan's writing credit, 'Jay Raj Productions Story Department', is folded into this row.",
 deb="Balwaan (1992), the earliest credit located.",
 mw="With Shetty: Balwaan (1992). Elsewhere, Ab...Bas! (2004).",
 rt="Action in 1992; a romantic thriller in 2004.",
 cs="A producer's in-house banner, credited with the story of its first film.",
 aw="None recorded.",
 hi="The company that launched Suniel Shetty as a leading man.",
 rel="One film: Deepak Anand's Balwaan (1992), Shetty's debut as a leading man, credited to the banner's own story department. He plays Arjun Singh, a poor student turned policeman who takes on the gangster Bhaiji after his family is destroyed; a Filmfare retrospective calls it a Hit.",
 mic="Balwaan (1992)",
 bio="Jayraj Productions is the banner under which Raju Mavani produced Balwaan (1992), the film that introduced Suniel Shetty as a hero, and twelve years later the thriller Ab...Bas!, inspired by the 2002 Hollywood film Enough. Balwaan's story is credited not to a writer but to the banner's story department. In it Shetty plays a student who loves the police commissioner's daughter, joins the force, and is framed by a gangster who has already driven his mother and sister to their deaths, the template of the action-hero romance of his 1990s films, in which the heroine is someone to be rescued or avenged. Raju Mavani, Deepak Anand, Mahesh–Kishore, Dev Kohli and Anwar Sagar have rows of their own.",
 src=["@ws291"], conf="Medium")

H["PERSON-294"] = dict(
 ind="Hindi cinema",
 cb="Co-producer, with A. K. Abdul, of Pehchaan (1993); the film's article names the producers as 'Abdul and Jeevat A.T.' He has no Wikipedia article, and a search finds no other credit; the initials are not expanded anywhere.",
 deb="Pehchaan (1993), the only credit located.",
 mw="With Shetty: Pehchaan (1993).",
 rt="Family melodrama.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Deepak Shivdasani's Pehchaan (1993), an early Shetty co-lead. He plays Kunal, the elder son of a judge whose wife is abducted by a vengeful former client; the Wikipedia summary does not describe what Kunal himself does.",
 mic="Pehchaan (1993)",
 bio="Jeevat A.T is credited, with A. K. Abdul, as a producer of Pehchaan (1993), and nothing else about him is documented. Pehchaan was Suniel Shetty's third film and the first of four he made with the director Deepak Shivdasani. It is a melodrama of a judge's family held hostage by a criminal's revenge: the judge rejects his daughter as the kidnapper's child, and the man raises her as a weapon against the family. Shetty's role is the judge's elder son, but the available summary leaves him in the background. A. K. Abdul, Deepak Shivdasani, Robin Bhatt, Javed Siddiqui and Anand–Milind have rows of their own.",
 src=[], conf="Low")

H["PERSON-295"] = dict(
 ind="Telugu cinema; US independent film",
 cb="An American director, described in Vishnu Manchu's article as 'American filmmaker Jeffrey Gee Chin'. He has no Wikipedia article. Before Mosagallu, he directed a film about the Japanese-American civil-rights figure Sei Fujii, with Chris Tashima as Fujii, which the Fujii article says won more than 18 awards in the US; Richard Chew's credits list Chin's Lil Tokyo Reporter (2012).",
 deb="Lil Tokyo Reporter (2012), the earliest credit located.",
 mw="With Shetty: Mosagallu (2021). Elsewhere, Lil Tokyo Reporter (2012).",
 rt="Asian-American history; a cross-border crime drama.",
 cs="Not documented.", aw="None recorded for him personally.", hi="Not independently documented.",
 rel="One film: Mosagallu (2021), a Telugu crime drama, filmed in India and the US, about a call-centre scam that cons American taxpayers, written and produced by Vishnu Manchu. Shetty plays ACP Aajit Kumar Singh, the officer who hunts down and breaks the gang; The New Indian Express calls him 'the perfect fit for the role of this top cop'.",
 mic="Mosagallu (2021)",
 bio="Jeffrey Gee Chin is a Chinese-American director whose earlier work, as far as Wikipedia records it, was in Asian-American history: a film about Sei Fujii, the Los Angeles publisher and activist, which toured festivals and won awards in the US. Mosagallu (2021) was his Indian film, a crossover production for Vishnu Manchu about the Indian call-centre fraud that targeted American taxpayers, with Manchu and Kajal Aggarwal in the leads. Suniel Shetty plays the police officer who brings them down, one of the upright authority figures of his supporting work in the 2020s. Vishnu Manchu, 24 Frames Factory, AVA Entertainment and Sam C. S. have rows of their own.",
 src=["@ws295"], conf="Medium")

H["PERSON-296"] = dict(
 ind="Hindi film and streaming",
 cb="A writer with no Wikipedia article. A search finds three 2025 film credits, all for Karan Johar's companies (Nadaaniyan, Sarzameen and Aap Jaisa Koi), and dialogue for the series Showtime (2024). Vipin Handa's article lists him as Vipin Handa's son.",
 deb="Showtime (2024), the earliest credit located.",
 mw="With Shetty: Nadaaniyan (2025). Elsewhere, Showtime (2024), Sarzameen and Aap Jaisa Koi (2025).",
 rt="Romantic comedy and family drama; an action thriller in Sarzameen.",
 cs="A co-writer brought in on Dharma projects.",
 aw="None recorded.", hi="Not independently documented.",
 rel="One film: Shauna Gautam's Nadaaniyan (2025), whose screenplay he shares with Ishita Moitra and Riva Razdan Kapoor. Shetty plays Rajat Jaisingh, the heroine's misogynist, unfaithful father, whose marriage ends in divorce.",
 mic="Nadaaniyan (2025)",
 bio="Jehan Handa emerged in 2024–25 as a writer for Karan Johar's companies: dialogue for the series Showtime, a co-writing credit on Kayoze Irani's Sarzameen, and late work on Aap Jaisa Koi, whose story was Radhika Anand's. Nadaaniyan, a Netflix teen romance released in March 2025, has his name third on its screenplay. Critics panned the film. Suniel Shetty plays the heroine's father, whose affair with a younger woman breaks up his marriage, the last romantic pairing in his filmography and one of its few unsympathetic husbands. Ishita Moitra, Riva Razdan Kapoor, Shauna Gautam, Karan Johar and Dharmatic Entertainment have rows of their own.",
 src=["@ws296"], conf="Medium")

H["PERSON-297"] = dict(
 ind="Hindi cinema",
 cb="A director in Ram Gopal Varma's production company with no Wikipedia article, also spelled Jijy Philip. A search finds two credits, both Varma productions: My Wife's Murder (2005), a thriller with Anil Kapoor remade from Varma's Telugu Madhyanam Hathya, and the fourth story of Darna Zaroori Hai (2006).",
 deb="My Wife's Murder (2005).",
 mw="With Shetty: Darna Zaroori Hai (2006). Elsewhere, My Wife's Murder (2005).",
 rt="Thriller and horror in the Varma stable.",
 cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film, and no shared work: in the horror anthology Darna Zaroori Hai (2006) he directed the fourth story, 'Ghostly Audition'. Shetty's story is the third, 'Accidents are Never Predicted', directed by Vivek Shah, in which he plays Vishwas Talegaonkar, whose family is held at gunpoint by a thief posing as an insurance agent.",
 mic="Darna Zaroori Hai (2006)",
 bio="Jiji Philip directed two films for Ram Gopal Varma's company in consecutive years. My Wife's Murder (2005), produced by Varma with Anil Kapoor's company, is a Hindi remake of Varma's Telugu thriller Madhyanam Hathya, with Kapoor, Suchitra Krishnamurti and Boman Irani. A year later he took the fourth story of Darna Zaroori Hai, 'Ghostly Audition', in which a director planning a horror film gives a lift to a young woman who pretends to be a ghost. Suniel Shetty is in a different segment, so the anthology credit is the only connection between them. Ram Gopal Varma, Vivek Shah, J. D. Chakravarthy, Prawaal Raman, Sajid Khan, Manish Gupta and RGV Film Company have rows of their own.",
 src=["@ws297"], conf="Medium")

H["PERSON-298"] = dict(
 f="Background-score composer",
 ind="Hindi cinema and streaming; some Telugu",
 cb="A background-score composer with no Wikipedia article. A search finds more than twenty film and series scores from 2014 onwards, among them Happy New Year, Thugs of Hindostan, Shershaah and the series Mirzapur, and a regular partnership with the director Shashank Khaitan (Humpty Sharma Ki Dulhania, Badrinath Ki Dulhania, Dhadak and Govinda Naam Mera). The 67th Filmfare Awards list him among the nominees for Shershaah.",
 deb="Happy New Year and Humpty Sharma Ki Dulhania (2014), the earliest credits located.",
 mw="With Shetty: Border 2 (2026). Elsewhere, Happy New Year (2014), Dhadak and Thugs of Hindostan (2018), Good Newwz and Batla House (2019), Shershaah (2021), Jugjugg Jeeyo (2022) and the series Mirzapur.",
 rt="Scores for big-studio romance, comedy and war films.",
 cs="A studio-era background scorer, usually separate from the songwriters.",
 aw="Filmfare nomination for Shershaah (67th Filmfare Awards).",
 hi="One of the most-used background-score composers of mainstream Hindi cinema since the mid-2010s.",
 rel="One film: Anurag Singh's war film Border 2 (2026), which he scored. Shetty's only presence is in the closing tribute, in which the end credits bring back the fallen soldiers of Border (1997), his Bhairav Singh Rathod among them; his son Ahan Shetty plays one of the sequel's leads.",
 mic="Border 2 (2026)",
 bio="John Stewart Eduri has scored a large share of big-studio Hindi films of the past decade, from Shah Rukh Khan's Happy New Year to the war biopic Shershaah, which brought him a Filmfare nomination, and Dharma's Shashank Khaitan romances. He has no article of his own. Border 2 (2026), the sequel to J. P. Dutta's 1997 war film, produced by Dutta and directed by Anurag Singh, is a blockbuster on Wikipedia's figures. Suniel Shetty's appearance in it is a tribute: the end credits bring back the soldiers who died at Longewala in Border, his BSF officer among them, while his son Ahan plays a naval officer in the new story. Whether that footage was newly shot is not known. Anurag Singh, J. P. Dutta, Nidhi Dutta, Bhushan Kumar, T-Series and J. P. Films have rows of their own.",
 src=["@ws298"], conf="Medium")

H["PERSON-299"] = dict(
 ind="Hindi cinema",
 cb="A studio credited, with Aashna Arts, on Karz: The Burden of Truth (2002). It has no Wikipedia article. A search finds the same name on the Marathi film Maherchi Sadi (1991) and on a Telugu film of 1947, but nothing connects those credits to this one.",
 deb="Karz: The Burden of Truth (2002), the only credit that is clearly this company's.",
 mw="With Shetty: Karz: The Burden of Truth (2002). Possibly, if the same company, Maherchi Sadi (1991).",
 rt="Family action drama.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Harry Baweja's Karz: The Burden of Truth (2002), produced by Kaushal Godha. Shetty plays Raja, a flirt in search of his dream woman, who befriends the orphan Suraj and wins Sapna, the girl Suraj silently loves; Box Office India rates it a Flop.",
 mic="Karz: The Burden of Truth (2002)",
 bio="Jyoti Pictures shares the studio credit on Karz: The Burden of Truth (2002) with Aashna Arts, and neither banner is otherwise documented in connection with the film's producer, Kaushal Godha. Studios of the same name appear on a 1991 Marathi hit and a 1947 Telugu film, which is too thin to establish a history. Karz, directed by Harry Baweja and written by Atul Sharma and Anees Bazmee, pairs Suniel Shetty with Sunny Deol: Shetty's cheerful Raja falls for the woman his new friend loves in silence, and the friend steps aside. It is one of the sourced romances of his early-2000s films and it flopped. Kaushal Godha, Aashna Arts, Harry Baweja, Anees Bazmee and Atul Sharma have rows of their own.",
 src=["@ws299"], conf="Low")

H["PERSON-303"] = dict(
 ind="Malayalam cinema",
 cb="The production banner of Priyadarshan's Malayalam comedy Kakkakuyil (2001), produced by Lissy. It has no Wikipedia article, and a search finds no other credit.",
 deb="Kakkakuyil (2001), the only credit located.",
 mw="With Shetty: Kakkakuyil (2001).",
 rt="Comedy.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Priyadarshan's Malayalam comedy Kakkakuyil (2001), in which Shetty appears only in the song 'Aararum Kandillenno' as Kunjunni, the dead grandson whom two Malayali drifters impersonate to win shelter in his blind grandparents' house.",
 mic="Kakkakuyil (2001)",
 bio="Kalyani Film Society is the banner of Kakkakuyil (2001), a Priyadarshan comedy produced by Lissy, with Mohanlal and Mukesh as two drifters who pass themselves off as a blind couple's grandson. Nothing else about the banner is documented. Suniel Shetty's part is the grandson himself, seen only in a song: Kunjunni, who is revealed to have died in a construction accident in America. Priyadarshan is the director Shetty worked with most often, on eight films. Priyadarshan, Lissy, Gireesh Puthenchery, M. G. Sreekumar and Murali Nagavally have rows of their own.",
 src=[], conf="Low")

H["PERSON-304"] = dict(
 f="Director; Producer; Writer",
 ind="Hindi cinema",
 cb="The head of Chauhan Studios, which made Kesari Veer (2025) with four other members of the Chauhan family as co-producers. He wrote, co-directed (with Prince Dhiman) and produced the film. He has no Wikipedia article, and a search finds no other credit.",
 deb="Kesari Veer (2025), the only credit located.",
 mw="With Shetty: Kesari Veer (2025).",
 rt="Historical action and religious devotion.",
 cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Kesari Veer (2025), about the defence of the Somnath temple against Zafar Khan's army, which he wrote, co-directed and produced. Shetty is top-billed as Vegdaji, a Bhil chieftain and Shiva devotee who long ago renounced violence, drives away his adoptive daughter's Rajput suitor, then takes up arms beside him and dies defending the temple.",
 mic="Kesari Veer (2025)",
 bio="Kanubhai Chauhan is the force behind Kesari Veer (2025): its writer, co-director with Prince Dhiman, and producer through his family company, Chauhan Studios. The film dramatises the fourteenth-century defence of Somnath against the army of Zafar Khan, with Sooraj Pancholi and Vivek Oberoi in the cast. For Suniel Shetty it was a rare top billing in his late career, as a warrior-chieftain who carries a giant Shiva linga on his shoulders, and it extends his 2020s pattern of fathers who obstruct a daughter's suitor. Heena Chauhan, Rajen Chauhan, Suhraj Chauhan, Ohm Chauhan, Prince Dhiman, Shitiz Srivastava, Monty Sharma and Chauhan Studios have rows of their own.",
 src=["SOURCE-588"], conf="Medium")

H["PERSON-306"] = dict(
 ind="Hindi cinema",
 cb="A director with no Wikipedia article. A search finds two features: Phamous (2018), a romantic crime film with Jimmy Sheirgill, Kay Kay Menon, Pankaj Tripathi and Jackie Shroff, for which he also has the story credit and shares the screenplay with Puneet Sharma, and Ruslaan (2024).",
 deb="Phamous (2018).",
 mw="With Shetty: Ruslaan (2024). Elsewhere, Phamous (2018).",
 rt="Crime and action.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Ruslaan (2024), an espionage thriller about a terrorist's son raised by an ATS officer who joins RAW to clear his name. Shetty has a cameo as Shinoy, which Film Information calls 'a tiny role' lending 'some star value'.",
 mic="Ruslaan (2024)",
 bio="Karan Lalit Butani directed two features six years apart. Phamous (2018), which he also wrote, is a romantic crime film with a cast of character actors led by Jimmy Sheirgill and Kay Kay Menon. Ruslaan (2024) is an action vehicle for Aayush Sharma, as an intelligence recruit haunted by his father's terrorism. Suniel Shetty's part in it is a cameo, one of the brief star appearances that Pinkvilla's review said did not add much. Yunus Sajawal, Mohit Srivastava, Kavin Dave, Shiva, Ramana Rao Rudrapati and K. K. Radhamohan have rows of their own.",
 src=["@ws306"], conf="Medium")

H["PERSON-308"] = dict(
 ind="Hindi cinema",
 cb="The production banner of Kaala Samrajya (1999), produced by Bubby Kent and directed by Deepak Bahry. It has no Wikipedia article, and a search finds no other credit.",
 deb="Kaala Samrajya (1999), the only credit located.",
 mw="With Shetty: Kaala Samrajya (1999).",
 rt="Crime drama.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Deepak Bahry's Kaala Samrajya (1999), a solo lead for Shetty as Arjun, who saves a jealous mob boss and is invited to his estate, where he begins an affair with the man's subdued wife; Film Information classed it unsuccessful.",
 mic="Kaala Samrajya (1999)",
 bio="Karishma Internationals is the banner of Kaala Samrajya (1999), produced by Bubby Kent, and nothing else about it is documented. The film is a crime melodrama of adultery under threat: Suniel Shetty's Arjun, who has already lost his girlfriend to a gangster's cruelty, enters the household of a don so jealous he once killed a man for shaking his wife's hand, and falls for the wife. It was one of the late-1990s solo leads that did not succeed, and its affair with a married woman anticipates the darker romantic roles he played after 2000. Bubby Kent, Deepak Bahry, Anand–Milind, Meeraq Mirza and Sisir Misraa have rows of their own.",
 src=[], conf="Low")

H["PERSON-311"] = dict(
 ind="Hindi cinema",
 cb="The credited producer of Karz: The Burden of Truth (2002), whose lead says it was 'produced by Kaushal Godha'. The studio credits go to Aashna Arts and Jyoti Pictures, but no source ties him to either by name. He has no Wikipedia article, and a search finds no other credit.",
 deb="Karz: The Burden of Truth (2002), the only credit located.",
 mw="With Shetty: Karz: The Burden of Truth (2002).",
 rt="Family action drama.", cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Harry Baweja's Karz: The Burden of Truth (2002). Shetty plays Raja, a flirt in search of his dream woman, who befriends the orphan Suraj, brings him home and falls for Sapna, the girl Suraj loves in silence; Suraj steps aside. Box Office India rates it a Flop.",
 mic="Karz: The Burden of Truth (2002)",
 bio="Kaushal Godha is the producer named in Karz: The Burden of Truth's opening sentence, and nothing more about him is recorded. The film, Harry Baweja's second with Suniel Shetty after Dilwale, is a friendship drama with Sunny Deol as an orphan searching for his parents. Shetty plays the friend whose easy charm wins the woman Deol's character loves, reversing the self-sacrificing role he took in Dilwale. It is one of the sourced pairings of his early-2000s work, and it flopped. Harry Baweja, Aashna Arts, Jyoti Pictures, Anees Bazmee, Atul Sharma and Sanjeev–Darshan have rows of their own.",
 src=[], conf="Low")

H["PERSON-313"] = dict(
 ind="Hindi cinema",
 cb="Co-producer, with Bobby Pushkarna, of Madhur Bhandarkar's Page 3 (2005); the two received the film's National Film Award for Best Feature Film (Golden Lotus). She has no Wikipedia article, and a search finds no other credit.",
 deb="Page 3 (2005), the only credit located.",
 mw="With Shetty: Page 3 (2005).",
 rt="Social drama.", cs="Not documented.",
 aw="National Film Award for Best Feature Film (Golden Lotus), with Bobby Pushkarna, for Page 3.",
 hi="Producer of a National Award-winning film.",
 rel="One film: Page 3 (2005), in which Shetty appears as himself; the article's cast list now names 'Sunil Shetty as himself (cameo appearance)', although no fetched review mentions him.",
 mic="Page 3 (2005)",
 bio="Kavita Pushkarna is known for one credit: with Bobby Pushkarna she produced Page 3 (2005), Madhur Bhandarkar's drama about Mumbai's celebrity journalism, which follows a reporter, played by Konkona Sen Sharma, from the party circuit to the crime beat. The film won the National Film Award for Best Feature Film, presented to its two producers, and Silver Lotuses for its screenplay and editing. Suniel Shetty's part is a cameo as himself among the celebrities of the party circuit, one of his several self appearances; when the phase-2 research was done, the article's cast list did not name him, and it now does. Bobby Pushkarna, Madhur Bhandarkar, Manoj Tyagi, Nina Arora and Jay Dev Banerjee have rows of their own.",
 src=[], conf="Medium")

H["PERSON-315"] = dict(
 f="Director; Writer",
 ind="Telugu cinema",
 cb="A Telugu writer-director and producer with no Wikipedia article. Ghani (2022), with Varun Tej as a boxer, is his directing credit; he also produced Vimanam (2023), a drama with Samuthirakani, under his company Kiran Korrapati Creative Works with Zee Studios.",
 deb="Ghani (2022), as writer and director.",
 mw="With Shetty: Ghani (2022). Elsewhere, as producer, Vimanam (2023).",
 rt="Sports drama; family drama as a producer.",
 cs="Not documented.", aw="None recorded.", hi="Not independently documented.",
 rel="One film: Ghani (2022), a Telugu boxing drama that he wrote and directed. Shetty plays Vijender Sinha, the old opponent of the hero's father, who reveals the truth behind the father's doping disgrace, trains the hero and joins his revenge on a betting syndicate.",
 mic="Ghani (2022)",
 bio="Kiran Korrapati wrote and directed Ghani (2022), a boxing drama for Varun Tej produced by Renaissance Pictures and Allu Bobby Company, and the next year produced Vimanam, a Telugu drama with Samuthirakani, through his own company. Ghani follows a young boxer suspended over steroid allegations who learns, through the man his father once fought, how the father was framed. Suniel Shetty plays that rival-turned-coach, a mentor figure of the kind that dominates his supporting work after 2010, in one of his Telugu roles of the early 2020s. Renaissance Pictures, Allu Bobby Company, Allu Bobby, Sidhu Mudda and S. Thaman have rows of their own.",
 src=["@ws315"], conf="Medium")
