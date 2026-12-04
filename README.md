# Sum up 4 December's world news in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/a1120277518-wzq/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/a1120277518-wzq/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun bounty
https://make.fun/bounty/news-image-20261204
($100, 50 places, opened 2026-12-04 08:00 CST, deadline 2026-12-06 08:00 CST).

## Image

`entry.png` — 1024×1024 PNG, self-drawn dark cinematic world-map
dashboard ("EARTH PULSE") with Python Pillow: dotted globe nodes, three
lead-story cards, six colour-coded region panels and a ticker. No
copyrighted photos or artwork were used. 41 stories across
6 regions (Europe, Asia-Pacific, Middle East, Africa, Americas,
Climate/Tech/Sport), plus a ticker.

## News selected (headlines published 4 December 2026)

Some events took place on 3 December and were reported in 4 December
headlines. Lead stories: Russian strike kills four at a Kyiv shopping
centre; Israel's Eisenkot seals coalition deals to oust Netanyahu; Bitcoin
sinks as an AI encryption warning rattles markets.

Section headlines cover: UK/France/Germany Ukraine peace talks with the US,
EU vs Meta scam ads, EU27 visa tightening toward Russia, Norway Nobel panel
row, Vatican abuse report, Ukrainian drones in Estonia; Kim Jong Un leaves
China, Hasina postpones return, Nepal flood toll 5,366, Ladakh Hill Council
elections, yen past 161, Monash IVF breach, South Korea ex-first lady ruling;
Houthi claim on Saudi camp and four Syrian officers dead, Gaza force 500
troops, Sanaa airstrikes, Hormuz tanker hit, US cuts Pakistan bank's UAE
branches from dollars, EU Syria aid; UN Sudan hunger warning, Nigeria
election funds, Ghana inflation, South Sudan raid, KNUST hostel fire;
González return to Venezuela, Mexico arrests 13 officials, Trump/Hegseth,
Bolton sentencing, Canada climate targets, North America tariff deals,
billionaires top 3,000; strongest El Niño on record, Anthropic India lab,
Nvidia chips diverted to China, Oxford word of the year, Cognition valuation,
Gukesh chess draw, Haaland milestone. Ticker: Turkey earthquake, Scotland
private-jet tax, Flipkart CEO.

Sources (4 December 2026 reports and listings):
- Reuters, 4 December 2026: https://www.reuters.com/world/china/global-markets-global-markets-2026-12-04/
- Reuters, 4 December 2026: https://www.reuters.com/legal/litigation/australian-cyber-breaches-mount-2026-2026-12-04/
- Reuters, 3–4 December 2026: https://www.reuters.com/markets/econ-world/ais-reality-check-2026-12-03/
- South China Morning Post world listing, 4 December 2026: https://www.scmp.com/news/world?module=breadcrumb&pgtype=article
- Qatar Tribune world listing, 4 December 2026: https://www.qatar-tribune.com/world
- Gulf News Middle East live, updated 4 December 2026: https://gulfnews.com/world/mena/middle-east-conflict-houthis-claim-strike-on-saudi-camp-housing-syrian-troops-1.500769566
- Moneycontrol, 4 December 2026: https://www.moneycontrol.com/world/uk-france-germany-hold-productive-constructive-talks-with-us-on-ukraine-peace-efforts-article-14095526.html
- Agence Europe daily bulletin, 4 December 2026: https://agenceurope.eu/en/home.html
- Anadolu Asia-Pacific listing, 4 December 2026: https://aa.com.tr/en/asia-pacific
- Africa Front Page, 4 December 2026: https://www.africafrontpage.com/today
- Times Now headlines, updated 4 December 2026: https://www.timesnownews.com/education/school-assembly-news-headlines-today-dec-4-world-national-sports-news-with-thought-of-the-day-article-156606323

## How it works

`main.py` (Python 3.13, standard library only) checks the bundled PNG
signature and size, then writes `entry.png` unchanged to
`/output/entry.png`, creating the output directory if needed. No network
access, so two runs produce identical bytes. For local testing, set
`MAKEFUN_OUTPUT_PATH`.
