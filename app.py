from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """The Hindu Logo

Search

Home
News
World
Indian-origin man shoots dead wife, three relatives in U.S. over family dispute
Police officials said that three children were present when the shooting began. To protect themselves, the children hid in a closet
Updated - January 24, 2026 02:54 pm IST - New York

PTI
Google Preferred Source
File image for representation. 
File image for representation. | Photo Credit: AP

A 51-year-old Indian-origin man has been arrested for allegedly shooting dead his wife and three relatives purportedly due to a family dispute in the U.S. State of Georgia.


The shooting left four people dead early Friday (January 23, 2026) morning while three children were inside the home during the incident in Lawrenceville city, local media reported.

The Consulate General of India in Atlanta, expressing grief over the shooting, said the alleged shooter has been arrested and all possible assistance was being extended to the bereaved family.

Advertisement
“We are deeply grieved by a tragic shooting incident linked to an alleged family dispute, in which an Indian national was among the victims. The alleged shooter has been arrested, and all possible assistance is being extended to the bereaved family,” it said on X.

The victims have been identified as Kumar’s wife Meemu Dogra (43), Gourav Kumar (33), Nidhi Chander (37), and Harish Chander (38), according to Gwinnett County police.

The suspect was charged with four counts of aggravated assault, four counts of felony murder, four counts of malice murder, one count of cruelty to children in the 1st degree, and two counts of cruelty to children in the 3rd degree, the report said.


The police responded to a call at about 2.30 a.m. (local time) on Friday (January 23, 2026) in the 1000 block of Brook Ivy Court. Upon arrival, officers discovered the bodies of four adults inside the residence, all of whom had sustained fatal gunshot wounds, the report said.

Police said an argument began between Kumar and Dogra at their home in Atlanta and they travelled to their relatives’ home on Brook Ivy Court with their 12-year-old child.

Gourav Cumar, Nidhi Chander, and Harish Chander, resided at the Brook Ivy Court home, along with two juveniles who are seven and 10 years old, police said


Police officials said that three children were present when the shooting began. To protect themselves, the children hid in a closet. One of the children managed to call 911, providing critical information that allowed officers to reach the scene within minutes, investigators said. The children were unharmed and have since been picked up by a family member.

Police said the motive remains under investigation but appears to be domestic related.

Published - January 24, 2026 10:40 am IST

Related Topics
USA


Most Popular
Two Himanshu Bhau gang members held after encounter in Delhi
Two Himanshu Bhau gang members held after encounter in Delhi
China will eat them up: Donald Trump slams Canada for opposing Greenland ‘Golden Dome’
China will eat them up: Donald Trump slams Canada for opposing Greenland ‘Golden Dome’
Fire breaks out in furniture store near Nampally Railway Station, no casualties
Fire breaks out in furniture store near Nampally Railway Station, no casualties
Kerala man’s death: Trial by social media
Kerala man’s death: Trial by social media
NDA double-engine government will be formed in Tamil Nadu, says PM Modi
NDA double-engine government will be formed in Tamil Nadu, says PM Modi


In Case You Missed It
Stalin takes a dig at Modi, says his ‘dabba engine’ government won’t succeed in T.N.
Stalin takes a dig at Modi, says his ‘dabba engine’ government won’t succeed in T.N.
Not being able to meet Bal Thackeray was more painful than quitting Shiv Sena: MNS chief Raj
Not being able to meet Bal Thackeray was more painful than quitting Shiv Sena: MNS chief Raj
Rupee closes at a fresh low of ₹91.64 a dollar
Rupee closes at a fresh low of ₹91.64 a dollar
Three arrested in Devanahalli street fight linked to ragging incident
Three arrested in Devanahalli street fight linked to ragging incident
At no stage I violated my party’s position in Parliament, says Shashi Tharoor
At no stage I violated my party’s position in Parliament, says Shashi Tharoor
Working with Board of Peace is going to be ‘good thing’ for U.N.: Trump
Working with Board of Peace is going to be ‘good thing’ for U.N.: Trump
Bangladesh appeal can't be heard by ICC's DRC; Scotland to be named as replacement by January 24
Bangladesh appeal can't be heard by ICC's DRC; Scotland to be named as replacement by January 24
Have faced more challenges than Anna, Kalaignar and Jayalalithaa from Governor: CM Stalin in Tamil Nadu Assembly
Have faced more challenges than Anna, Kalaignar and Jayalalithaa from Governor: CM Stalin in Tamil Nadu Assembly
Return to frontpage
Google PlayApple Store
The Hindu
About Us
Code of Editorial Values
News Archive
Sitemap
Print Subscription
Digital Subscription
Subscribe to Newsletters
Rss Feeds
Readers Editor-Terms of Reference
Authors & Contributors
Gift Front page
Contact us
Contact Us
Social Media
Advertise With Us
Group News Sites
Business Line
BL on Campus
Sportstar
Frontline
இந்து தமிழ் திசை
The Hindu Centre
Young World Club
The Hindu ePaper
Business Line ePaper
Crossword + Free Games
Other Products
STEP
Images
Classifieds - Print
Bookstore & Special Publications
Popular Sections
Elections
Latest News
National News
International News
Videos
Life & Style
Food
Podcast
Showcase
Opinion
Editorial
Columns
Comment
Cartoon
Letters
Interview
Lead
Business
Agri-Business
Industry
Economy
Markets
Budget
Sport
Cricket
Football
Hockey
Tennis
Athletics
Motorsport
Races
Other Sports
Sci-Tech
Science
Technology
Health
Agriculture
Environment
Gadgets
Internet
States
Andhra Pradesh
Karnataka
Kerala
Tamil Nadu
Telangana
Cities
Bengaluru
Chennai
Coimbatore
Delhi
Hyderabad
Kochi
Kolkata
Kozhikode
Madurai
Mangaluru
Mumbai
Puducherry
Thiruvananthapuram
Tiruchirapalli
Vijayawada
Visakhapatnam
Trending on The Hindu
News 
Davos 2026 World Economic Forum LIVE Updates 
Trump revokes Canada’s invitation to join Board of Peace 
Vijay’s TVK gets ‘whistle’ symbol for 2026 Assembly elections in TN 
Sports, IPL 2025 News 
Delhi news 
Live news 
Entertainment news 
Sitemap 
Trending on Group sites
Stock Market Live Updates 
IPL 2026 Auction Live Updates 
IND vs ENG Test Series Full Results 
The Hindu Crossword 
Gold Rate Today 
Silver Rate Today 
Arvind Kejriwal Exclusive Interview 
Editor’s Note: Putting Muslims in their place? 
Frontline Current Issue 
Latest News
Watch: India on ‘Reform Express’, says PM Modi, highlights GST and labour reforms
DMK, the ‘preferred destination’ for many former AIADMK functionaries, compared to TVK
Watch: Snowfall ends dry spell across North India as western disturbance arrives
Watch: UK PM Starmer slams Trump’s remarks on NATO role in Afghanistan
Minor blast damages railway track in Punjab; loco pilot injured
SIR in West Bengal done in hurry, may jeopardise democratic participation: Amartya Sen
Concern over recurring water stagnation at Edamalaipattipudur subway
Ballari model house fire: Eight detained, police say blaze triggered during eel shoot
How dual degrees help students develop multi-disciplinary skills
Consultations within party favoured joining NDA, claims Sabu Jacob
Terms of Use
Privacy Policy
Copyright© 2026, THG PUBLISHING PVT LTD. or its affiliated companies. All rights reserved.

BACK TO TOPBack to Top 🚀"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
