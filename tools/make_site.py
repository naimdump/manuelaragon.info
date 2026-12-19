import json
import os, html
import os
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','_build')
B='/manuel-aragon'
AWARDS=[("Top Tax Specialist of the Year","IAOTP","2026"),("#1 Global Tax Specialist","Global Tax Leaders","2026"),("Emerging Leader","Marquis Who's Who","2025"),
 ("Honorary Doctorate in Finance","Azteca University",""),("Upcoming Entrepreneur of the Year","Dubai","2025"),("Global Power Leader","London",""),
 ("CREA Global Awards","Honoree",""),("Brainz 500 Global Awards","Honoree",""),
 ("Gold Winner","Best of Mile High","2026"),("Most Acclaimed Finance & Tax Expert of the Year","","2025"),("Leading Companies of the Year","","2026"),("Senior Contributor","Brainz Magazine",""),("Most Admired Companies of the Year","Business Fortune","2026"),("London Executive Top 50","Official List","")]
AWARD_URL={"Most Admired Companies of the Year":"https://bizfortune.com/magazine/profile/aragon-tax-return-services-tax-financial-guidance"}
LOGO_ALT={"Global Power Leader":"White Page International","Honorary Doctorate in Finance":"Universidad Azteca"}
LOGO_PRE={"Global Power Leader"}
LOGO_SUB={"#1 Global Tax Specialist":"2026","Global Power Leader":"London"}
LOGO_CAP={"#1 Global Tax Specialist","Global Power Leader","Top Tax Specialist of the Year","Honorary Doctorate in Finance"}
BADGE_IMG={"London Executive Top 50":"le50","Most Admired Companies of the Year":"bizfortune","#1 Global Tax Specialist":"gtl","Global Power Leader":"wpi","Top Tax Specialist of the Year":"iaotp","Honorary Doctorate in Finance":"azteca","CREA Global Awards":"crea","Brainz 500 Global Awards":"brainz500","Emerging Leader":"marquis","Gold Winner":"milehigh","Senior Contributor":"brainz-senior","Most Acclaimed Finance & Tax Expert of the Year":"acclaimed","Leading Companies of the Year":"leading"}
MAGS=[dict(t="Finance Republic",s="December 2026 · Cover story",img="mag-finance-republic.webp",u="",bg="#111",ac="#E9B93A",ft="December 2026",yr="",mh=["Finance"],hl=[]),
 dict(t='Titan Mag',s='December 2026 · Special issue',img='mag-titan-mag.webp',u='https://titanmag.org/manuel-r-aragon',bg="#222",ac="#F2C230",ft='December 2026 · Special issue',yr="",mh=[],hl=[]),
 dict(t='The Statesmen',s='December 2026 · Cover story',img='mag-the-statesmen.webp',u='https://statesmanmag.org/manuel-r-aragon',bg="#222",ac="#F2C230",ft='December 2026 · Cover story',yr="",mh=[],hl=[]),
 dict(t='The Global Business Times',s='Cover story',img='mag-global-business-times.webp',u='https://theglobalbusinesstimes.com/manuel-aragon-explores-how-adversity-',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='The Vanguard',s='December 2026',img='mag-the-vanguard.webp',u='https://vanguardmag.org/manuel-aragon',bg="#222",ac="#F2C230",ft='December 2026',yr="",mh=[],hl=[]),
 dict(t='The Meridian',s='November 2026',img='mag-the-meridian.webp',u='https://themeridianmag.org/manuel-r-aragon',bg="#222",ac="#F2C230",ft='November 2026',yr="",mh=[],hl=[]),
 dict(t='Socialite',s='Cover story',img='mag-socialite.webp',u='https://socialitemag.org/manuel-r-aragon-is-becoming-the-exception-to-every-expectation',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Magnate Mag',s='Cover story',img='mag-magnate-mag.webp',u='https://magnatemag.org/manuel-r-aragon-is-proving-that-authenticity-is-the-new-',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Capital Insight',s='Cover story',img='mag-capital-insight.webp',u='https://thecapitalinsight.org/manuel-aragon-is-turning-the-human',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Legacy Mag',s='Cover story',img='mag-legacy-mag.webp',u='https://thelegacymag.org/manuel-r-aragon-is-building-a-legacy-beyond',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Achiever Mag',s='Cover story',img='mag-achiever-mag.webp',u='https://achievermag.org/manuel-r-aragon-from-a-cage-to-a-world-stage-defying-every-limit',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Authority Mag',s='Special issue',img='mag-authority-mag.webp',u='https://authoritymag.org/manuel-aragon',bg="#222",ac="#F2C230",ft='Special issue',yr="",mh=[],hl=[]),
 dict(t='World Reporter',s='Cover story',img='mag-world-reporter.webp',u='https://world-reporter.org/manuel-aragon-is-taking-entrepreneurial-',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Spotlight Magazine',s='Cover story',img='mag-spotlight-magazine.webp',u='https://spotlightmag.org/manuel-r-aragon-when-purpose-takes-the-stage-recognition-finds-meaning',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='InBusiness',s='Cover story',img='mag-inbusiness.webp',u='https://inbusinessmag.org/manuel-aragon',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Mogul Times',s='Cover story',img='mag-mogul-times.webp',u='https://mogultimes.org/manuel-r-aragon-redefining-the-mogul-',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='The Industry Mag',s='Cover story',img='mag-the-industry-mag.webp',u='https://theindustrymag.org/manuel',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='US Reporter',s='Cover story',img='mag-us-reporter.webp',u='https://usreporter.com/choosing-purpose-over-profit-how-manuel-aragon-helps-entrepreneurs-rethink-their-approach-to-money',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Business Insider',s='Business Elite 40 Under 40',img='mag-business-insider.webp',u='https://markets.businessinsider.com/news/stocks/business-elite-40-under-40-honoree-manuel-aragon-expands-tax-and-accounting-s',bg="#222",ac="#F2C230",ft='Business Elite 40 Under 40',yr="",mh=[],hl=[]),
 dict(t='Chicago Weekly',s='Cover story',img='mag-chicago-weekly.webp',u='https://chicagoweekly.org/manuel-r-aragon-is-building-a-legacy-beyond',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Star',s='40 Under 40 Honoree',img='mag-star.webp',u='https://legacyhype.com/manuel-r-aragon-transforming-tax-',bg="#222",ac="#F2C230",ft='40 Under 40 Honoree',yr="",mh=[],hl=[]),
 dict(t='Prestige',s='Special report',img='mag-prestige.webp',u='https://prestigemag.org/manuel-r-aragon-is-challenging-',bg="#222",ac="#F2C230",ft='Special report',yr="",mh=[],hl=[]),
 dict(t='CIO Mogul',s='Aragon Tax Return Services',img='mag-cio-mogul.webp',u='https://www.theciomogul.com/magazine/aragon-tax-return-services-2026',bg="#222",ac="#F2C230",ft='Aragon Tax Return Services',yr="",mh=[],hl=[]),
 dict(t='Market Daily',s='November 2026',img='mag-market-daily.webp',u='https://themarketdaily.org/manuel-r-aragon',bg="#222",ac="#F2C230",ft='November 2026',yr="",mh=[],hl=[]),
 dict(t='Gulf Prime Magazine',s='Cover story',img='mag-gulf-prime-magazine.webp',u='https://www.instagram.com/p/DfKG2eJn1qo/?img_index=3',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Success Stories',s='October 2026',img='mag-success-stories.webp',u='https://successstoriesmag.org/manuel-r-aragon-is-building-a-new-blueprint-for-entrepreneurial-power',bg="#222",ac="#F2C230",ft='October 2026',yr="",mh=[],hl=[]),
 dict(t='Wealth Insider',s='Wealth Global 500 · October 2026',img='mag-wealth-insider.webp',u='https://wealthinsider.org/manuel-r-aragon-is-betting-on-himself-and-the-future-he-envisions',bg="#222",ac="#F2C230",ft='Wealth Global 500 · October 2026',yr="",mh=[],hl=[]),
 dict(t='Visionary Today',s='October 2026',img='mag-visionary-today.webp',u='https://visionarytoday.org/manuel-r-aragon-is-building-a-better-way-to-do-business-through-trust',bg="#222",ac="#F2C230",ft='October 2026',yr="",mh=[],hl=[]),
 dict(t='Economy Magazine',s='October 2026',img='mag-economy-magazine.webp',u='https://economymagz.com/manuel-r-aragon-is-redefining-success-through-faith-family-and-ambition',bg="#222",ac="#F2C230",ft='October 2026',yr="",mh=[],hl=[]),
 dict(t='America Times',s='October 2026',img='mag-america-times.webp',u='https://americatimesmag.com/manuel-r-aragon',bg="#222",ac="#F2C230",ft='October 2026',yr="",mh=[],hl=[]),
 dict(t='The Enterprise Nexus',s='Most Iconic Entrepreneur to Watch in 2026',img='mag-the-enterprise-nexus.webp',u='https://theenterprisenexus.com/manuel-aragon-rewriting-the-rules-of-financial-guidance/',bg="#222",ac="#F2C230",ft='Most Iconic Entrepreneur to Watch in 2026',yr="",mh=[],hl=[]),
 dict(t='Disrupt',s='October 2026',img='mag-disrupt.webp',u='https://disruptmagz.com/manuel-aragon',bg="#222",ac="#F2C230",ft='October 2026',yr="",mh=[],hl=[]),
 dict(t='Tycoon',s='October 2026',img='mag-tycoon.webp',u='https://thetycoon.org/manuel-r-aragon-is-turning-personal-conviction-into-lasting-influence',bg="#222",ac="#F2C230",ft='October 2026',yr="",mh=[],hl=[]),
 dict(t='Fortune America',s='October 2026',img='mag-fortune-america.webp',u='https://fortuneamerica.co/manuel-aragon-the-man-turning-',bg="#222",ac="#F2C230",ft='October 2026',yr="",mh=[],hl=[]),
 dict(t='The Face',s='Exclusive feature',img='mag-the-face.webp',u='https://theface.us/the-face-of-the-future-taxes-leadership-and',bg="#222",ac="#F2C230",ft='Exclusive feature',yr="",mh=[],hl=[]),
 dict(t='Iconic Mag',s='October 2026',img='mag-iconic-mag.webp',u='https://theiconicmag.co/manuel-aragon',bg="#222",ac="#F2C230",ft='October 2026',yr="",mh=[],hl=[]),
 dict(t='Finance World',s='October 2026',img='mag-finance-world.webp',u='https://thefinanceworld.org/manuel-aragon',bg="#222",ac="#F2C230",ft='October 2026',yr="",mh=[],hl=[]),
 dict(t="Men's Journal",s='Cover story',img='mag-men-s-journal.webp',u='https://themenjournal.com/manuel-aragon',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='The US Times',s='Top 15 Most Influential Entrepreneurs',img='mag-the-us-times.webp',u='https://theustimes.com/meet-the-top-15-most-influential-entrepreneurs',bg="#222",ac="#F2C230",ft='Top 15 Most Influential Entrepreneurs',yr="",mh=[],hl=[]),
 dict(t='Money Insider',s='September 2026',img='mag-money-insider.webp',u='https://moneyinsider.org/manuel-r-aragon-is-building-a-broader-vision-of-business-leadership',bg="#222",ac="#F2C230",ft='September 2026',yr="",mh=[],hl=[]),
 dict(t='CEO Weekly',s='Cover story',img='mag-ceo-weekly.webp',u='https://ceoweekly.com/manuel-aragon-and-the-21-spices',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Entrepreneur Daily Mag',s='Special issue',img='mag-entrepreneur-daily-mag.webp',u='https://entrepreneurdailymag.com/',bg="#222",ac="#F2C230",ft='Special issue',yr="",mh=[],hl=[]),
 dict(t='Glamoura',s='Cover story',img='mag-glamoura.webp',u='https://glamouramagazine.com/from-thorns-to-triumph-manuel-aragons-rise-through-resilience-and-purpose/',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='The Executive Lens',s='Top 5 Dynamic Leaders 2025',img='mag-the-executive-lens.webp',u='https://theexecutivelens.com/magazine/6154/pioneers-of-progress-top-5-dynamic-leaders-leading-change-in-2025',bg="#222",ac="#F2C230",ft='Top 5 Dynamic Leaders 2025',yr="",mh=[],hl=[]),
 dict(t='The Hollywood Journal',s='December 2026',img='mag-the-hollywood-journal.webp',u='https://thehollywoodjournal.com/featured/from-thorns-to-triumph-the-remarkable-rise-of-manuel-aragon/',bg="#222",ac="#F2C230",ft='December 2026',yr="",mh=[],hl=[]),
 dict(t='The Author Mag',s='Cover story',img='mag-the-author-mag.webp',u='https://theauthormag.com/manuel-r-aragon',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='MSN',s='Leadership Excellence Spotlight',img='mag-msn.webp',u='https://www.msn.com/en-us/news/other/beyond-tax-season-manuel-aragon%E2%80%99s-blueprint-to-business--legacy/ar-AA294NZH?ocid=socialshare',bg="#222",ac="#F2C230",ft='Leadership Excellence Spotlight',yr="",mh=[],hl=[]),
 dict(t='Star HipHop',s='July 2026',img='mag-star-hiphop.webp',u='https://starhiphop.com/news/manuel-aragon',bg="#222",ac="#F2C230",ft='July 2026',yr="",mh=[],hl=[]),
 dict(t='Think 7 Figures',s='Cover story',img='mag-think-7-figures.webp',u='https://think7figures.com/from-marquis-whos-who-recognition-to-nationwide-expansion-manuel-aragon-is-entering-a-new-phase-of-leadership-growth/#ManuelAragon',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='New York Journals',s='July 2026',img='mag-new-york-journals.webp',u='https://thenyjournals.com/how-manuel-aragon-is-modernizing-financial-services-through-',bg="#222",ac="#F2C230",ft='July 2026',yr="",mh=[],hl=[]),
 dict(t='Runway Times',s='July 2026',img='mag-runway-times.webp',u='https://runwaytimes.com/2026/07/11/manuel-aragon-delivering-modern-financial-leadership-through-tax-expertise-strategic-planning-and-business-innovation/#ManuelArago',bg="#222",ac="#F2C230",ft='July 2026',yr="",mh=[],hl=[]),
 dict(t='Ukraine Magazine',s='July 2026',img='mag-ukraine-magazine.webp',u='https://ukrainemag.com/business/manuel-aragon-redefines-modern-financial-leadership-through-innovation',bg="#222",ac="#F2C230",ft='July 2026',yr="",mh=[],hl=[]),
 dict(t='Vanity Fair Fashion',s='Cover story',img='mag-vanity-fair-fashion.webp',u='https://vanityfairfashion.com/manuel-aragon-is-building-more-than-a',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='LA Weekly Magazine',s='Cover story',img='mag-la-weekly-magazine.webp',u='https://laweeklymagazine.com/aragon-tax-return-services-is-making-tax-support-more-personal-through-year-round-guidance-and-d',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='The Los Angeles Tribune',s='The Boy on the Front Page',img='mag-the-los-angeles-tribune.webp',u='https://thelosangelestribune.com/2026/06/23/the-boy-on-the-front-page/',bg="#222",ac="#F2C230",ft='The Boy on the Front Page',yr="",mh=[],hl=[]),
 dict(t='Houston Times',s='The Boy on the Front Page',img='mag-houston-times.webp',u='https://houstontimes.com/the-boy-on-the-front-page/',bg="#222",ac="#F2C230",ft='The Boy on the Front Page',yr="",mh=[],hl=[]),
 dict(t='Humans of Globe',s='May 2026',img='mag-humans-of-globe.webp',u='https://humansofglobe.com/manuel-aragon-rebuilding-lives-through-compassionate-financial-guidance/',bg="#222",ac="#F2C230",ft='May 2026',yr="",mh=[],hl=[]),
 dict(t='USA Wire',s='May 2026',img='mag-usa-wire.webp',u='https://usawire.com/from-local-sourcing-to-seamless',bg="#222",ac="#F2C230",ft='May 2026',yr="",mh=[],hl=[]),
 dict(t='Insights Success',s='Most Admired Personality to Look For in 2026',img='mag-insights-success.webp',u='https://tinyurl.com/4rfht7r5',bg="#222",ac="#F2C230",ft='Most Admired Personality to Look For in 2026',yr="",mh=[],hl=[]),
 dict(t='LA Lifestyle Magazine',s='Cover story',img='mag-la-lifestyle-magazine.webp',u='https://lalifestylemag.com/how-manuel-aragon-built-a-purpose-driven-tax-firm-by-putting-people-first/',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Cover Hollywood',s='January 2026',img='mag-cover-hollywood.webp',u='https://coverhollywood.com/business/the-purpose-driven-powerhouse/',bg="#222",ac="#F2C230",ft='January 2026',yr="",mh=[],hl=[]),
 dict(t='All Around Worlds',s='October 2025',img='mag-all-around-worlds.webp',u='https://www.allaroundworlds.com/journey-of-manuel-aragon/',bg="#222",ac="#F2C230",ft='October 2025',yr="",mh=[],hl=[]),
 dict(t='Trusted Advisors for Tax Season',s='2025',img='mag-trusted-advisors-for-tax-season.webp',u='https://tinyurl.com/mpb5hhrm',bg="#222",ac="#F2C230",ft='2025',yr="",mh=[],hl=[]),
 dict(t='The CIO World',s='Trusted Advisors for Tax Season 2025',img='mag-the-cio-world.webp',u='https://thecioworldmedia.com/manuel-aragon-the-clarity-catalyst-in-a-world-of-',bg="#222",ac="#F2C230",ft='Trusted Advisors for Tax Season 2025',yr="",mh=[],hl=[]),
 dict(t='FHM',s='Cover story',img='mag-fhm.webp',u='https://fhmuk.com/financial-freedom-how-manuel-aragon-turned-adversity-into-a-mission-of-empowerment/',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Business',s='August 2026',img='mag-business.webp',u='',bg="#222",ac="#F2C230",ft='August 2026',yr="",mh=[],hl=[]),
 dict(t='Hollywood',s='July 2026',img='mag-hollywood.webp',u='',bg="#222",ac="#F2C230",ft='July 2026',yr="",mh=[],hl=[]),
 dict(t='America Journals',s='July 2026',img='mag-america-journals.webp',u='',bg="#222",ac="#F2C230",ft='July 2026',yr="",mh=[],hl=[]),
 dict(t='Executive',s='July 2026',img='mag-executive.webp',u='',bg="#222",ac="#F2C230",ft='July 2026',yr="",mh=[],hl=[]),
 dict(t='GQ British Lifestyle',s='Cover story',img='mag-gq-british-lifestyle.webp',u='https://gqbritishlifestyle.com/manuel-aragon',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Elite Weekly',s='Cover story',img='mag-elite-weekly.webp',u='',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Qatar Arabia',s='Cover story',img='mag-qatar-arabia.webp',u='',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Meet Manuel',s='Honorary feature',img='mag-meet-manuel.webp',u='',bg="#222",ac="#F2C230",ft='Honorary feature',yr="",mh=[],hl=[]),
 dict(t='CEO Times',s='December 2025',img='mag-ceo-times.webp',u='',bg="#222",ac="#F2C230",ft='December 2025',yr="",mh=[],hl=[]),
 dict(t='Entrepreneur Mirror',s='December 2025',img='mag-entrepreneur-mirror.webp',u='',bg="#222",ac="#F2C230",ft='December 2025',yr="",mh=[],hl=[]),
 dict(t='Legacy Makers',s='Cover story',img='mag-legacy-makers.webp',u='',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='MSN',s="2025's Most Credible Brands",img='mag-msn-2.webp',u='',bg="#222",ac="#F2C230",ft="2025's Most Credible Brands",yr="",mh=[],hl=[]),
 dict(t='New York',s='Cover story',img='mag-new-york.webp',u='',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='Times',s='Cover story',img='mag-times.webp',u='',bg="#222",ac="#F2C230",ft='Cover story',yr="",mh=[],hl=[]),
 dict(t='CEO Verve',s='Cover edition',img='mag-ceo-verve.webp',u='',bg="#222",ac="#F2C230",ft='Cover edition',yr="",mh=[],hl=[]),
 dict(t='Dubai',s='July 2025',img='mag-dubai.webp',u='',bg="#222",ac="#F2C230",ft='July 2025',yr="",mh=[],hl=[])]
NOLINK=[m for m in MAGS if not m['u']]
MAGCAT={'Titan Mag': 'Business & Leadership', 'The Statesmen': 'Business & Leadership', 'The Global Business Times': 'Business & Leadership', 'The Vanguard': 'Business & Leadership', 'Magnate Mag': 'Business & Leadership', 'Capital Insight': 'Business & Leadership', 'Legacy Mag': 'Business & Leadership', 'Achiever Mag': 'Business & Leadership', 'Authority Mag': 'Business & Leadership', 'Spotlight Magazine': 'Business & Leadership', 'InBusiness': 'Business & Leadership', 'Mogul Times': 'Business & Leadership', 'The Industry Mag': 'Business & Leadership', 'Business Insider': 'Business & Leadership', 'Star': 'Business & Leadership', 'Prestige': 'Business & Leadership', 'CIO Mogul': 'Business & Leadership', 'Success Stories': 'Business & Leadership', 'Visionary Today': 'Business & Leadership', 'The Enterprise Nexus': 'Business & Leadership', 'Disrupt': 'Business & Leadership', 'Tycoon': 'Business & Leadership', 'Fortune America': 'Business & Leadership', 'The US Times': 'Business & Leadership', 'CEO Weekly': 'Business & Leadership', 'Entrepreneur Daily Mag': 'Business & Leadership', 'The Executive Lens': 'Business & Leadership', 'Think 7 Figures': 'Business & Leadership', 'Insights Success': 'Business & Leadership', 'The CIO World': 'Business & Leadership', 'Business': 'Business & Leadership', 'Executive': 'Business & Leadership', 'Elite Weekly': 'Business & Leadership', 'CEO Times': 'Business & Leadership', 'Entrepreneur Mirror': 'Business & Leadership', 'Legacy Makers': 'Business & Leadership', 'CEO Verve': 'Business & Leadership', 'Meet Manuel': 'Business & Leadership', 'Trusted Advisors for Tax Season': 'Business & Leadership', 'Finance Republic': 'Finance & Wealth', 'Market Daily': 'Finance & Wealth', 'Wealth Insider': 'Finance & Wealth', 'Economy Magazine': 'Finance & Wealth', 'Finance World': 'Finance & Wealth', 'Money Insider': 'Finance & Wealth', 'MSN': 'News & World', 'US Reporter': 'News & World', 'World Reporter': 'News & World', 'New York Journals': 'News & World', 'LA Weekly Magazine': 'News & World', 'The Los Angeles Tribune': 'News & World', 'Houston Times': 'News & World', 'USA Wire': 'News & World', 'Chicago Weekly': 'News & World', 'America Times': 'News & World', 'America Journals': 'News & World', 'New York': 'News & World', 'Times': 'News & World', 'Ukraine Magazine': 'News & World', 'Qatar Arabia': 'News & World', 'Dubai': 'News & World', 'Gulf Prime Magazine': 'News & World', 'The Meridian': 'Lifestyle & Culture', 'Socialite': 'Lifestyle & Culture', 'Glamoura': 'Lifestyle & Culture', 'Vanity Fair Fashion': 'Lifestyle & Culture', 'Runway Times': 'Lifestyle & Culture', 'GQ British Lifestyle': 'Lifestyle & Culture', "Men's Journal": 'Lifestyle & Culture', 'FHM': 'Lifestyle & Culture', 'LA Lifestyle Magazine': 'Lifestyle & Culture', 'The Face': 'Lifestyle & Culture', 'Iconic Mag': 'Lifestyle & Culture', 'Humans of Globe': 'Lifestyle & Culture', 'The Author Mag': 'Lifestyle & Culture', 'The Hollywood Journal': 'Hollywood & Entertainment', 'Cover Hollywood': 'Hollywood & Entertainment', 'Hollywood': 'Hollywood & Entertainment', 'Star HipHop': 'Hollywood & Entertainment', 'All Around Worlds': 'Hollywood & Entertainment'}
PRESS=[("Under30CEO","January 2025","What taxpayers should know about the evolving landscape of compliance","https://www.under30ceo.com/what-taxpayers-should-know-about-the-evolving-landscape-of-compliance-manuel-aragon-highlights-key-takeaways/"),
 ("Benzinga","November 2024","Aragon Tax Return Services redefines the industry with transparent, personalized support","https://benzinga.com/partner/general/24/11/42194232/aragon-tax-return-services-redefines-the-industry-with-transparent-personalized-support"),
 ("Also featured in","Syndicated coverage","USA Today · MSN · Investing.com","")]
BOOKS=[("Your Past Is a Lesson, Not a Life Sentence","The new book","/manuel-aragon/img/ypl.webp","/your-past-is-a-lesson/","Get the book","live","#0B2350"),
 ("The Tax Perspective","Now on Kindle","/manuel-aragon/img/ttp.webp","https://www.amazon.com/dp/B0HVKPRMJW","Buy on Amazon","live","#0C3323"),
 ("Success DNA","International bestseller · Co-author","/manuel-aragon/img/sdna.webp","https://www.amazon.com/dp/163735388X","Buy on Amazon","live","#0D0C0A",1.59),
 ("Top 50 Fearless Leaders, Vol. 5","Stories of Resilience, Strength, Perseverance & Passion","/manuel-aragon/img/t50.webp","https://a.co/d/03hqtISx","Buy on Amazon","live","#0A0A0A",0.978)]
SHELF=[2,0,1,3]
CMSLUG={'Your Past Is a Lesson, Not a Life Sentence':'your-past-is-a-lesson','The Tax Perspective':'the-tax-perspective'}
e=html.escape
ARR='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'
EXT='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg>'
BACK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m11 18-6-6 6-6"/></svg>'
CSS=r'''
:root{color-scheme:only light;--navy:#0B2350;--ink:#14213D;--mut:#6B7A93;--line:rgba(11,35,80,.1);--amber:#F2B33D;--gold:#B8892E;--bg:#F2F5FA;--serif:"Playfair Display",Georgia,serif;--sans:Inter,system-ui,-apple-system,"Segoe UI",sans-serif;--w:1120px;--rad:10px;--rad2:14px}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.65 var(--sans);-webkit-font-smoothing:antialiased;
 background:#F4F6FA radial-gradient(1100px 700px at 75% 40%,#fff,rgba(255,255,255,0)) fixed}
a{color:inherit;text-decoration:none}
img{max-width:100%}
.wrap{max-width:var(--w);margin:0 auto;padding:0 28px}
header{position:sticky;top:0;z-index:10;padding:12px 0}
header .wrap{display:block}
.hp{position:relative;display:flex;align-items:center;justify-content:space-between;height:58px;padding:0 7px;border-radius:16px;background:rgba(255,255,255,.84);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);box-shadow:inset 0 0 0 1px var(--line),0 8px 24px rgba(11,35,80,.07)}
.hp nav{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)}
.ct{flex:none;width:44px;height:44px;border-radius:9px;display:grid;place-items:center;color:#fff;background:var(--navy);transition:background .2s}.ct:hover{background:#163A78}.ct svg{width:20px;height:20px}
.nb,.mb{display:none}
.mb{flex:none;width:40px;height:40px;border:0;border-radius:9px;cursor:pointer;place-items:center;align-content:center;gap:4px;background:var(--navy);padding:0}
.mb i{display:block;width:18px;height:2px;border-radius:2px;background:#fff;transition:transform .3s,opacity .2s}
.hp.open .mb i:nth-child(1){transform:translateY(6px) rotate(45deg)}.hp.open .mb i:nth-child(2){opacity:0}.hp.open .mb i:nth-child(3){transform:translateY(-6px) rotate(-45deg)}
.hp .logo{padding-right:14px}
.logo{display:flex;align-items:center;gap:11px;font:700 13px var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--navy)}
.logo i{width:44px;height:44px;flex:none;border-radius:9px;display:grid;place-items:center;font:700 12px var(--serif);font-style:normal;letter-spacing:0;color:#fff;background:var(--navy)}
nav{display:flex;gap:4px;font:600 13.5px var(--sans);color:var(--mut)}
nav a{position:relative;padding:9px 14px;transition:color .2s}
nav a:hover,nav a.on{color:var(--navy)}nav:not(.secs) a.on::after{content:"";position:absolute;left:14px;right:14px;bottom:3px;height:2px;border-radius:2px;background:var(--navy)}
.btn{white-space:nowrap;display:inline-flex;align-items:center;gap:9px;padding:12px 20px;border-radius:var(--rad);font:600 14.5px var(--sans);color:#fff;background:var(--navy);transition:background .2s}
.btn:hover{background:#173E86}
@keyframes shine{0%{background-position:130% 0}45%,100%{background-position:-30% 0}}
.btn svg,.ghost svg{width:17px;height:17px;position:relative;z-index:1}
.btn span{position:relative;z-index:1}
.ghost{display:inline-flex;align-items:center;gap:8px;padding:12px 20px;border-radius:var(--rad);font:600 14.5px var(--sans);color:var(--navy);background:#fff;box-shadow:inset 0 0 0 1px var(--line)}
.ghost:hover{box-shadow:inset 0 0 0 1px rgba(11,35,80,.3)}
.k{display:inline-flex;align-items:center;gap:10px;font:600 13px var(--sans);letter-spacing:.02em;color:var(--mut)}
h1,h2,h3{font-family:var(--sans);font-weight:800;color:var(--navy);letter-spacing:-.03em}
footer{border-top:1px solid var(--line);margin-top:40px}
footer .wrap{display:flex;justify-content:space-between;gap:16px;padding-top:26px;padding-bottom:30px;font-size:13px;color:var(--mut)}
/* objects */
.medal{display:block;height:100%;width:auto;transform-origin:50% 0;animation:swing 5s ease-in-out infinite;filter:drop-shadow(0 18px 18px rgba(11,35,80,.2))}
@keyframes swing{0%,100%{transform:rotate(-1.5deg)}50%{transform:rotate(1.5deg)}}
.mag{width:var(--mw,240px);font-size:calc(var(--mw,240px)/100);background:#fff;border-radius:var(--rad2);overflow:hidden;box-shadow:0 1px 2px rgba(11,35,80,.06),0 18px 40px rgba(11,35,80,.1)}
.mag img{display:block;width:100%;aspect-ratio:4/4.4;object-fit:cover;object-position:50% 22%}
.mag{text-align:left}
.mag .f{padding:7% 8% 8%}
.mag .mh{font:700 8.4em/1.05 var(--serif);color:var(--navy);letter-spacing:-.01em}
.mag .ft{margin-top:.9em;font:600 4.4em/1.3 var(--sans);color:var(--mut)}
.clip{width:var(--cw,240px);font-size:calc(var(--cw,240px)/100);background:#fff;border-radius:var(--rad2);padding:9% 9% 10%;box-shadow:0 1px 2px rgba(11,35,80,.06),0 18px 40px rgba(11,35,80,.1)}
.clip{text-align:left}
.clip .o{font:800 8.6em/1 var(--sans);letter-spacing:-.02em;color:var(--navy)}
.clip .d{margin-top:.9em;font:600 4.4em var(--sans);color:var(--mut)}
.clip hr{border:0;height:1px;background:var(--line);margin:9% 0}
.clip .h{font:600 6.6em/1.35 var(--sans);color:var(--ink)}
.book{position:relative;width:var(--bw,220px);border-radius:2px 5px 5px 2px;box-shadow:-5px 0 0 -1px #1d2c4d,-7px 2px 0 -1px #e8e3d6,0 28px 44px rgba(11,35,80,.28);overflow:hidden}
.book img{display:block;width:100%}
.book::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6%;background:linear-gradient(90deg,rgba(0,0,0,.35),rgba(255,255,255,.2) 50%,transparent)}
/* page head (rooms) */
.phead{padding:56px 0 30px;display:flex;align-items:flex-end;justify-content:space-between;gap:24px}
.phead h1{margin:10px 0 0;font-size:clamp(32px,4.2vw,48px);line-height:1.08}
.phead p{margin:0;color:var(--mut);max-width:360px;text-align:right}
.backl{display:inline-flex;align-items:center;gap:8px;font:600 14px var(--sans);color:var(--mut)}
.backl svg{width:17px;height:17px}.backl:hover{color:var(--navy)}
.medal{width:auto;max-width:none}
.book img{height:auto}
@media(max-width:820px){.wrap{padding:0 18px}header{padding:18px 0 8px}.hp{height:52px;padding:0 6px;border-radius:15px}.logo i{width:40px;height:40px}.hp .logo{padding:0}.ct{display:none}.mb{display:grid}.hp nav{display:none}.hp.open nav{display:flex;flex-direction:column;position:absolute;left:0;right:0;top:calc(100% + 8px);transform:none;margin:0;padding:6px;gap:2px;border-radius:16px;background:#fff;box-shadow:inset 0 0 0 1px var(--line),0 18px 40px rgba(11,35,80,.16)}.hp nav a{padding:13px 14px;border-radius:var(--rad);font-size:15px}.hp nav a.on{background:var(--bg)}nav:not(.secs) a.on::after{display:none}.hp nav .nb{display:flex;justify-content:center;margin-top:6px;padding:14px;color:#fff;background:var(--navy)!important;font-weight:700}.hp nav .nb:hover{color:#fff}.logo{gap:10px;font-size:12px;letter-spacing:.14em}.phead{flex-direction:column;align-items:flex-start;padding:36px 0 22px}.phead p{text-align:left}footer .wrap{flex-direction:column}}
@media(min-width:821px) and (max-width:1100px){.wrap{padding:0 36px}}
@media(max-width:350px){.wrap{padding:0 12px}header{padding-top:12px}.logo{font-size:11px;letter-spacing:.1em}}
.hp{justify-content:space-between;padding:0 7px}
.hp nav{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);display:flex;gap:4px}
.hp .ni{display:none}.hp .logo{display:flex}.hp .ct{display:grid}.ct.on{background:#163A78}
nav a{padding:12px 18px;border-radius:7px;color:var(--mut);transition:color .3s,background .3s}
nav a:hover{color:var(--navy)}.hp nav a.on{color:#fff;background:var(--navy)}
nav:not(.secs) a.on::after{display:none}
@media(max-width:820px){.hp{padding:0 8px;justify-content:center}.hp .logo,.hp .ct{display:none}.hp .ni{display:block}.hp nav{display:flex!important;position:static!important;left:auto;top:auto;transform:none!important;flex-direction:row!important;margin:0!important;background:none!important;box-shadow:none!important;padding:0!important;gap:2px}.hp nav a{padding:9px 13px;font-size:13px;border-radius:6px}}
@media(max-width:400px){.hp nav a{padding:9px 9px;font-size:12.5px}}@media(max-width:360px){.hp nav a{padding:9px 7px;font-size:12px}}@media(max-width:330px){.hp nav a{padding:9px 5px;font-size:11.5px}}
@media(max-width:820px){header{padding-top:0!important}.hp{border-radius:0 0 16px 16px;height:calc(54px + env(safe-area-inset-top));padding-top:env(safe-area-inset-top);box-shadow:inset 0 -1px 0 var(--line),0 10px 24px -12px rgba(11,35,80,.25)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
'''
def mag_html(m,mw=None):
    st=f' style="--mw:{mw}"' if mw else ''
    return f'<div class="mag"{st}><img src="{B}/img/portrait-sm.webp" alt="" decoding="async"><div class="f"><div class="mh">{e(m["t"])}</div><div class="ft">{e(m["ft"])}{" · "+m["yr"] if m["yr"] else ""}</div></div></div>'
def clip_html(p,cw=None):
    st=f' style="--cw:{cw}"' if cw else ''
    return f'<div class="clip"{st}><div class="o">{e(p[0])}</div><div class="d">{e(p[1])}</div><hr><div class="h">{e(p[2])}</div></div>'
NAVHTML=f'<nav><a href="{B}/">About</a><a href="{B}/books">Books</a><a href="{B}/awards">Awards</a><a href="{B}/magazines">Magazines</a><a class="ni" href="{B}/info/">Info</a></nav>'
SECNAV='<nav class="secs" id="secnav"><a href="/manuel-aragon/" class="on">About</a><a href="/manuel-aragon/books">Books</a><a href="/manuel-aragon/awards">Awards</a><a href="/manuel-aragon/magazines">Magazines</a><a href="/manuel-aragon/community">Community</a><a class="ni" href="/manuel-aragon/info/">Info</a><span class="ind" id="ind"></span></nav>'
SFX_JS=r"""<script>window.SFX=(()=>{let a=null,nb=null;const C=window.AudioContext||window.webkitAudioContext;
const get=()=>{if(!C)return null;if(!a){a=new C();const n=a.sampleRate*1.2;nb=a.createBuffer(1,n,a.sampleRate);const d=nb.getChannelData(0);for(let i=0;i<n;i++)d[i]=Math.random()*2-1}if(a.state!=='running')a.resume();return a};
['pointerdown','pointerup','touchstart','touchend','click','keydown','wheel'].forEach(ev=>addEventListener(ev,get,{passive:true,capture:true}));
const noise=(t,dur,f0,f1,q,vol,type='bandpass')=>{const s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain();s.buffer=nb;f.type=type;f.Q.value=q;f.frequency.setValueAtTime(f0,t);f.frequency.exponentialRampToValueAtTime(f1,t+dur*.8);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+dur*.18);g.gain.exponentialRampToValueAtTime(.0008,t+dur);s.connect(f).connect(g).connect(a.destination);s.start(t);s.stop(t+dur+.02)};
const tone=(t,f,dur,vol,type='sine')=>{const o=a.createOscillator(),g=a.createGain();o.type=type;o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vol,t+.008);g.gain.exponentialRampToValueAtTime(.0005,t+dur);o.connect(g).connect(a.destination);o.start(t);o.stop(t+dur+.02)};
const run=fn=>(...x)=>{const c=get();if(!c)return;try{fn(c.currentTime+.005,...x)}catch(e){}};
return{whoosh:run(t=>noise(t,.6,350,2600,1.2,.2)),back:run(t=>noise(t,.5,2200,400,1.2,.14)),
 chime:run(t=>[[1568,0],[2093,.07],[2637,.14]].forEach(([f,o])=>tone(t+o,f,.9,.06))),
 slide:run(t=>{noise(t,.75,260,700,.8,.16);noise(t+.05,.6,1400,900,2,.04)}),
 thud:run(t=>{const o=a.createOscillator(),g=a.createGain();o.frequency.setValueAtTime(130,t);o.frequency.exponentialRampToValueAtTime(36,t+.4);g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(.6,t+.008);g.gain.exponentialRampToValueAtTime(.0005,t+.6);o.connect(g).connect(a.destination);o.start(t);o.stop(t+.65);noise(t,.45,700,110,.7,.4,'lowpass')}),
 poof:run(t=>{noise(t,.9,1400,260,.6,.24,'lowpass');noise(t,.5,3000,900,1,.05)}),
 crown:run(t=>{noise(t,.08,4200,3000,3,.12,'highpass');[[1319,0],[1760,.06],[2349,.12],[3136,.2]].forEach(([f,o])=>tone(t+.02+o,f,1.1,.05))}),
 click:run(t=>{noise(t,.05,3200,2400,3,.25,'highpass');tone(t,1900,.06,.05,'triangle');tone(t+.01,140,.08,.08)})}})();</script>"""
def page(title,desc,body,extra_css='',active=''):
    def na(slug,label):
        sec={'library':'books','award-room':'awards','cover-room':'magazines'}[slug]
        return f'<a href="{B}/{sec}">{label}</a>'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="color-scheme" content="only light"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Manuel R. Aragon"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="https://manuelraragon.com/"><meta property="og:image" content="https://manuelraragon.com/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Manuel R. Aragon, tax specialist and author">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Manuel R. Aragon"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="https://manuelraragon.com/og.jpg">
<meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="https://manuelraragon.com/">
<meta name="theme-color" content="#F2F5FA">
{SFX_JS}
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><script type="application/ld+json">{{"@context":"https://schema.org","@graph":[{{"@type":"Person","@id":"https://manuelraragon.com/#person","name":"Manuel R. Aragon","alternateName":["Manuel Aragon","Manuel Robert Aragon","Manuel R Aragon","Manuel Aragón"],"givenName":"Manuel","additionalName":"Robert","familyName":"Aragon","url":"https://manuelraragon.com/","image":"https://manuelraragon.com/og.jpg","description":"Manuel Robert Aragon (Manuel R. Aragon) is a tax specialist, author and founder of Aragon Tax Return Services.","jobTitle":"Tax Specialist, Author and Founder","worksFor":{{"@type":"Organization","name":"Aragon Tax Return Services","url":"https://aragontaxreturnservices.com/"}},"award":["#1 Global Tax Specialist 2026","Honorary Doctorate in Finance","Marquis Who\u2019s Who Inductee","IAOTP Top Tax Specialist"],"sameAs":["https://aragontaxreturnservices.com/"]}},{{"@type":"WebSite","@id":"https://manuelraragon.com/#website","url":"https://manuelraragon.com/","name":"Manuel R. Aragon","alternateName":["Manuel Aragon","Manuel Robert Aragon"],"about":{{"@id":"https://manuelraragon.com/#person"}}}}]}}</script>
<link rel="preload" href="{B}/fonts/playfair-display-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{B}/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{B}/fonts/fonts.css">
<link rel="stylesheet" href="{B}/site.css">
<style>{extra_css}</style>
</head>
<body>
<header><div class="wrap"><div class="hp"><a class="logo" href="{B}/"><i>MA</i><span>Manuel R. Aragon</span></a><nav><a href="{B}/">About</a>{na("library","Books")}{na("award-room","Awards")}{na("cover-room","Magazines")}<a class="ni{" on" if active=="info" else ""}" href="{B}/info/">Info</a></nav><a class="ct{" on" if active=="info" else ""}" href="{B}/info/" aria-label="Info and contact" title="Info and contact"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/></svg></a></div></div></header>
{body}
<footer><div class="wrap"><span>© 2026 Manuel R. Aragon</span><span>Tax specialist · Author · Entrepreneur</span></div></footer>
</body>
</html>
'''
def write(path,s):
    import re as _r
    s=_r.sub(r'<div class="lhead rv">.*?</h2></div>','',s,flags=_r.S)
    s=_r.sub(r'<div class="k" style="display:flex;margin-top:16px">[^<]*</div><h1>[^<]*</h1>','',s)
    os.makedirs(os.path.dirname(path),exist_ok=True);open(path,'w').write(s)

# ---------------- home: one screen per page ----------------
# ---------------- library: 3D shelf ----------------
LIB_CSS=r"""
html,body{height:100%;overflow:hidden}body{display:flex;flex-direction:column}footer{display:none}
.room{flex:1;display:flex;flex-direction:column;min-height:0}.room>.wrap{width:100%}
.phead{padding:26px 0 0}.phead h1{font-size:clamp(30px,4vw,52px);letter-spacing:-.03em}
.lib{flex:1;min-height:0;display:flex;flex-direction:column;align-items:center;justify-content:center;perspective:1600px;padding-bottom:3vh}
.row{display:flex;align-items:flex-end;justify-content:center;gap:var(--gap);--bw:clamp(92px,min(15vw,26svh),200px);--gap:clamp(18px,5vw,72px);position:relative;z-index:2}
.cell{display:flex;flex-direction:column;align-items:center;width:var(--bw);perspective:900px;perspective-origin:50% 30%}
.b3{--w:var(--bw);--h:calc(var(--bw)*var(--r,1.5));--d:calc(var(--bw)*.17);width:var(--w);height:var(--h);position:relative;transform-style:preserve-3d;transform:rotateY(28deg);transition:transform .7s cubic-bezier(.2,.8,.2,1);cursor:pointer}
.cell:hover .b3,.cell.on .b3{transform:rotateY(8deg) translateY(-10px)}
.b3>*{position:absolute;left:50%;top:50%;backface-visibility:hidden}
.b3 .f{width:var(--w);height:var(--h);margin:calc(var(--h)/-2) 0 0 calc(var(--w)/-2);transform:translateZ(calc(var(--d)/2));border-radius:2px 5px 5px 2px;overflow:hidden}
.b3 .f img{width:100%;height:100%;object-fit:cover;display:block}
.b3 .f::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.28),rgba(255,255,255,.18) 4%,transparent 9%),linear-gradient(115deg,rgba(255,255,255,.18),transparent 40%)}
.b3 .s{width:var(--d);height:var(--h);margin:calc(var(--h)/-2) 0 0 calc(var(--d)/-2);transform:rotateY(-90deg) translateZ(calc(var(--w)/2));background:var(--sp);display:flex;align-items:center;justify-content:center}
.b3 .s span{writing-mode:vertical-rl;transform:rotate(180deg);font:700 calc(var(--d)*.32) var(--sans);letter-spacing:.06em;color:rgba(255,255,255,.85);white-space:nowrap;overflow:hidden;max-height:86%}
.b3 .p{width:var(--d);height:calc(var(--h) - 6px);margin:calc((var(--h) - 6px)/-2) 0 0 calc(var(--d)/-2);transform:rotateY(90deg) translateZ(calc(var(--w)/2 - 2px));background:repeating-linear-gradient(90deg,#FBF8F0 0 2px,#E4DCCB 2px 3px)}
.b3 .t{width:calc(var(--w) - 3px);height:var(--d);margin:calc(var(--d)/-2) 0 0 calc((var(--w) - 3px)/-2);transform:rotateX(90deg) translateZ(calc(var(--h)/2 - 1px));background:repeating-linear-gradient(0deg,#FBF8F0 0 2px,#E4DCCB 2px 3px)}
.b3 .bk{width:var(--w);height:var(--h);margin:calc(var(--h)/-2) 0 0 calc(var(--w)/-2);transform:rotateY(180deg) translateZ(calc(var(--d)/2));background:var(--sp)}
.sh{position:absolute;left:50%;bottom:calc(var(--bw)*-.08);width:120%;height:calc(var(--bw)*.16);margin-left:-60%;background:radial-gradient(50% 50% at 50% 50%,rgba(11,35,80,.28),transparent 70%);transform:translateZ(-20px);filter:blur(4px);pointer-events:none}
.lib{--cw:min(920px,94vw,calc((100svh - 300px)*1.5))}
.lib .cabw{position:relative;width:var(--cw);aspect-ratio:1286/844;flex:none}
.lib .cabi{position:absolute;inset:0;width:100%;height:100%;display:block;filter:drop-shadow(0 2px 2px rgba(40,22,8,.25)) drop-shadow(0 22px 26px rgba(40,22,8,.22))}
.lib .cabw{isolation:isolate}.lib .cabw::after{content:"";position:absolute;left:4%;right:4%;bottom:-4.5%;height:9%;z-index:-1;background:radial-gradient(closest-side,rgba(40,22,8,.42),rgba(40,22,8,.18) 55%,transparent);filter:blur(6px);pointer-events:none}
.lib .row{position:absolute;left:0;right:0;bottom:56.4%;--bw:calc(var(--cw)*.133);--gap:calc(var(--cw)*.187)}
.lib .labels{--bw:calc(var(--cw)*.3);grid-template-columns:repeat(3,calc(var(--cw)*.3))!important;column-gap:calc(var(--cw)*.02)!important;margin-top:0}
.lib .lb{width:auto;margin:0}
.lib .sh{display:none}
.lib .labels{display:none!important}
.lib{--cw:min(980px,94vw,calc((100svh - 190px)*1.5))}
.lhint{position:absolute;left:50%;top:auto;bottom:7%;transform:translate(-50%,0);z-index:5;display:inline-flex;align-items:center;gap:8px;padding:8px 14px 8px 10px;border-radius:var(--rad);background:#fff;box-shadow:0 8px 24px rgba(11,35,80,.14),inset 0 0 0 1px var(--line);font:600 13px var(--sans);color:var(--navy);white-space:nowrap;transition:opacity .4s,transform .4s;animation:hb 2.2s ease-in-out infinite}
.lhint svg{width:18px;height:18px;color:var(--gold)}
@keyframes hb{0%,100%{transform:translate(-50%,0)}50%{transform:translate(-50%,-5px)}}
.lhint .ht{display:none}@media(hover:none){.lhint .ht{display:inline}.lhint .hc{display:none}}
.lib.used .lhint{opacity:0;pointer-events:none}
.lib .cell{position:relative}
.lib .cell{perspective:1100px;perspective-origin:50% 100%}
.lib .row{--bw:calc(var(--cw)*.118);--gap:calc(var(--cw)*.045)}
.lib .cell:nth-child(1) .b3{transform:rotateY(30deg)}
.lib .cell:nth-child(2) .b3{transform:rotateY(0deg)}
.lib .cell:nth-child(3) .b3{transform:rotateY(-30deg)}
.lib .cell:hover .b3,.lib .cell.on .b3{translate:none}
.lib .cell:nth-child(1):hover .b3{transform:rotateY(22deg)}.lib .cell:nth-child(3):hover .b3{transform:rotateY(-22deg)}.lib .cell:nth-child(2):hover .b3{transform:rotateY(0deg)}
.lib .cell::after{content:"";position:absolute;z-index:-1;left:-18%;right:-18%;bottom:-11px;height:24px;border-radius:50%;background:radial-gradient(closest-side,rgba(12,4,0,.8),rgba(12,4,0,.45) 50%,transparent);filter:blur(2px);pointer-events:none}
.lib .cell::before{content:"";position:absolute;z-index:-1;left:4%;right:4%;left:0;right:0;bottom:-2px;height:5px;background:rgba(8,2,0,.85);filter:blur(2px);pointer-events:none}
@media(max-height:500px){.lhint{display:none}}
.lib .cell:hover .b3{filter:brightness(1.06)}
.lib .b3 .bk{box-shadow:0 0 calc(var(--bw)*.25) rgba(0,0,0,.45)}
.lib .cabm{display:none}
@media(max-width:380px){.lib .lb .bo{display:none}}
@media(max-width:400px){.lib .lb h3{font-size:12px!important}.lib .lb .st{font-size:9.5px!important;padding:3px 7px!important;gap:4px!important;white-space:nowrap}.lib .lb .st i{width:5px;height:5px}.lib .lb a,.lib .lb .dis{font-size:10px!important;padding:6px 8px!important;white-space:nowrap}.lib .lb .st{font-size:9px!important;padding:3px 6px!important}}
@media(max-width:820px) and (orientation:portrait){
 .lib{--cw:min(92vw,calc((100svh - 170px)*.72),80vw)!important}
 .lib .cabw{aspect-ratio:834/1158}
 .lib .cabi:not(.cabm){display:none}.lib .cabm{display:block}
 .lib .row{bottom:67.1%;--bw:calc(var(--cw)*.205)!important;--gap:calc(var(--cw)*.035)!important}
 .lib .row.row2{bottom:43.4%!important}
 .lib .cell{perspective:1100px;perspective-origin:50% 100%}
.lib .row{--bw:calc(var(--cw)*.118)}
 .lib .labels{grid-template-columns:repeat(3,calc(var(--cw)*.245))!important;column-gap:0!important}
 .lib .lb{overflow:visible}
 .lib .cell:nth-child(1) .b3{transform:rotateY(32deg)}
 .lib .cell:nth-child(2) .b3{transform:rotateY(0deg)}
 .lib .cell:nth-child(3) .b3{transform:rotateY(-32deg)}
}
@media(max-height:500px){.lib{--cw:min(94vw,calc((100svh - 130px)*1.5))}.lib .labels{grid-template-columns:repeat(3,160px)!important;column-gap:8px!important}.lib .lb h3{font-size:12px}.lib .lb .st{font-size:10px;padding:3px 8px;margin-top:4px}.lib .lb a,.lib .lb .dis{font-size:11px;padding:6px 10px;margin-top:6px;white-space:nowrap}.lib .lb a svg{display:none}}
@media(max-width:820px){.lib{--cw:min(96vw,calc((100svh - 150px)*1.5))}}
.cab{width:min(940px,90vw);height:clamp(46px,9svh,96px);margin-top:-2px;position:relative;display:grid;place-items:center;border-radius:0 0 10px 10px;
 background:repeating-linear-gradient(90deg,rgba(80,45,15,.06) 0 3px,transparent 3px 17px),linear-gradient(180deg,#8A5A33,#6E4527 55%,#5A3820);box-shadow:inset 0 6px 10px rgba(0,0,0,.28),0 26px 40px -10px rgba(11,35,80,.28)}
.cab span{padding:clamp(5px,.9svh,9px) clamp(14px,2.4vw,26px);border-radius:4px;font:700 clamp(11px,1.5vw,16px)/1 'Playfair Display',Georgia,serif;letter-spacing:.14em;text-transform:uppercase;color:#3B2608;
 background:linear-gradient(135deg,#F6E3A8,#C99A45 45%,#E9C979 60%,#9C7430);box-shadow:inset 0 1px 0 rgba(255,255,255,.6),0 2px 4px rgba(0,0,0,.35)}
.plank{width:min(1000px,94vw);height:20px;margin-top:-1px;position:relative;z-index:1;background:linear-gradient(180deg,#E7B983,#C9925A 30%,#9A6535 75%,#7A4E2D);border-radius:4px;box-shadow:0 22px 34px rgba(11,35,80,.18)}
.plank::before{content:"";position:absolute;left:1.5%;right:1.5%;bottom:100%;height:26px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(122,78,45,.10));clip-path:polygon(3% 0,97% 0,100% 100%,0 100%);background-color:#D9A56E;opacity:.55}
.labels{order:-1;margin-bottom:clamp(14px,2.6svh,26px)!important;display:grid;grid-template-columns:repeat(3,max(var(--bw),150px));grid-template-rows:auto auto auto;column-gap:max(0px,calc(var(--bw) + var(--gap) - max(var(--bw),150px)));justify-content:center;margin-top:26px;--bw:clamp(92px,min(15vw,26svh),200px);--gap:clamp(18px,5vw,72px)}
.lb{display:grid;grid-row:span 3;grid-template-rows:subgrid;justify-items:center;align-items:start;text-align:center}
.lb h3{margin:0;align-self:end;text-wrap:balance;font:800 16px/1.25 var(--sans);letter-spacing:-.01em;color:var(--navy)}
.lb .dis{display:inline-flex;align-items:center;margin-top:10px;padding:9px 15px;border-radius:var(--rad);font:600 13.5px var(--sans);color:#9AA4B6;background:#E6EAF1;cursor:not-allowed;user-select:none}
.lb .st{display:inline-flex;align-items:center;gap:7px;margin-top:9px;padding:5px 11px;border-radius:var(--rad);font:600 12px var(--sans)}
.lb .st i{width:7px;height:7px;border-radius:50%}
.lb .live{background:#E6F6EC;color:#13693A}.lb .live i{background:#1FA45B;box-shadow:0 0 0 3px rgba(31,164,91,.18);animation:pulse 1.8s ease-in-out infinite}
.lb .soon{background:#EEF1F6;color:var(--mut)}.lb .soon i{background:#A3AEC2}
@keyframes pulse{50%{box-shadow:0 0 0 6px rgba(31,164,91,0)}}
.lb a{display:inline-flex;align-items:center;gap:7px;margin-top:10px;font:600 13.5px var(--sans);color:var(--navy)}
.lb a svg{width:15px;height:15px}
.lb a.buy{padding:9px 15px;border-radius:var(--rad);color:#fff;background:var(--navy)}
@media(max-width:820px){.phead{padding:16px 0 0}.lib{padding-bottom:2vh}.row,.labels{--bw:min(26vw,24svh);--gap:5vw}.labels{grid-template-columns:repeat(3,30vw);column-gap:max(0px,calc(var(--bw) + var(--gap) - 30vw))}.lb h3{font-size:12.5px}.lb .st{font-size:10.5px;padding:4px 8px;gap:5px;margin-top:6px}.lb a{font-size:11.5px}.lb a.buy{padding:7px 11px;white-space:nowrap}.lb .dis{font-size:11.5px;padding:7px 11px;white-space:nowrap}.lb a svg{display:none}.plank{height:14px}}
"""
def b3(b):
    return f'<div class="b3" style="--sp:{b[6]};--r:{b[7] if len(b)>7 else 1.5}"><div class="bk"></div><div class="p"></div><div class="t"></div><div class="s"><span>{e(b[0])}</span></div><div class="f"><img src="{b[2]}" alt="{e(b[0])}" width="560" height="840"></div><div class="sh"></div></div>'
def lab(b):
    st='<span class="st live"><i></i>Available now</span>' if b[5]=='live' else '<span class="st soon"><i></i>Coming soon</span>'
    lk=''
    if b[3]:
        ext=b[3].startswith('http')
        lk=f'<a class="{"buy" if b[5]=="live" else ""}" href="{b[3]}"{" target=_blank rel=noopener" if ext else ""}>{b[4].replace('Buy on ','<span class=bo>Buy on </span>')}{EXT if ext else ARR}</a>'
    if not lk: lk='<span class="dis" aria-disabled="true">Get the book</span>'
    two={'Top 50 Fearless Leaders, Vol. 5':'Top 50<br>Fearless Leaders','Success DNA':'Success<br>DNA','Your Past Is a Lesson, Not a Life Sentence':'Your Past<br>Is a Lesson','The Tax Perspective':'The Tax<br>Perspective'}
    return f'<div class="lb"><h3>{two.get(b[0],e(b[0]))}</h3><div>{st}</div><div>{lk}</div></div>'
BOV_CSS=r"""
.cell{cursor:pointer}
.lib .cell::after{left:-7%!important;right:-7%!important;bottom:-3px!important;height:12px!important;background:radial-gradient(closest-side,rgba(20,7,0,.62),rgba(20,7,0,.28) 55%,transparent)!important;filter:blur(2.5px)!important}
.lib .cell::before{left:6%!important;right:6%!important;bottom:-1px!important;height:3px!important;background:rgba(10,3,0,.55)!important;filter:blur(1.5px)!important}
.lib .cell .b3 .bk{box-shadow:none!important}
.lib .cell{filter:drop-shadow(0 -2px 10px rgba(255,170,90,.0))}
.lib .row .cell:nth-child(1) .b3{transform:rotateY(12deg)!important}
.lib .row .cell:nth-child(2) .b3{transform:rotateY(0deg)!important}
.lib .row .cell:nth-child(3) .b3{transform:rotateY(-12deg)!important}
.lib .row.row2 .cell:nth-child(1) .b3{transform:rotateY(0deg)!important}
.lib .row .cell:hover .b3{transform:rotateY(0deg) translateY(-6px)!important}
.lib .row .cell.on .b3{transform:none!important}
.lib .row.row2{bottom:33%;--bw:calc(var(--cw)*.105)}
.bov{position:fixed;inset:0;z-index:200;display:flex;align-items:center;justify-content:center;gap:clamp(24px,5vw,72px);padding:24px;pointer-events:none}
.bov::before{content:"";position:absolute;inset:0;background:rgba(242,245,250,.6);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);opacity:0;transition:opacity .4s ease;will-change:opacity}
.bov>*:not(.x){position:relative;z-index:1}.bov .x{z-index:2}
.bov.on{pointer-events:auto}.bov.on::before{opacity:1}
.bov .ph{height:min(64svh,560px);aspect-ratio:1/var(--r,1.5);flex:none}
.bov .inf{max-width:340px;opacity:0;transform:translateY(10px);transition:opacity .35s ease,transform .45s cubic-bezier(.2,.8,.2,1)}
.bov.ready .inf{opacity:1;transform:none}
.bov h3{margin:0;font:800 clamp(26px,3vw,40px)/1.1 var(--sans);letter-spacing:-.03em;color:var(--navy)}
.bov .lb{display:block;text-align:left}.bov .lb .st{margin-top:14px;font-size:13px;padding:6px 12px}
.bov .go{display:inline-flex;align-items:center;gap:9px;margin-top:22px;padding:13px 22px;border-radius:var(--rad);font:600 15px var(--sans);color:#fff;background:var(--navy)}
.bov .go svg{width:16px;height:16px}.bov .acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}.bov .acts{flex-direction:column;align-items:flex-start}.bov .acts .go{margin-top:0;min-width:252px;justify-content:center}.bov .go.cmb{background:#fff;color:var(--navy);box-shadow:inset 0 0 0 1.5px rgba(11,35,80,.18)}.bov .go.cmb:hover{box-shadow:inset 0 0 0 1.5px var(--navy)}@media(max-width:820px){.bov .acts{align-items:center}}
.bov .x{position:absolute;top:20px;right:20px;transition:opacity .25s!important;width:44px;height:44px;border-radius:var(--rad);border:0;cursor:pointer;background:#fff;box-shadow:inset 0 0 0 1px var(--line),0 8px 20px rgba(11,35,80,.1);color:var(--navy);display:grid;place-items:center;opacity:0;transition:opacity .4s}
.bov.ready .x{opacity:1}.bov .x svg{width:18px;height:18px}
@property --bw{syntax:'<length>';inherits:true;initial-value:100px}
.fly3{position:fixed;z-index:210;width:var(--bw);height:calc(var(--bw)*var(--r,1.5));perspective:1400px;perspective-origin:50% 30%;transform-origin:0 0;will-change:transform;pointer-events:none}
.fly3 .b3{transition:transform .9s cubic-bezier(.2,.85,.2,1)}
.fly3.up .b3{transform:var(--mid,rotateY(14deg))!important}
.fly3.front .b3{transform:rotateY(0deg)!important;transition:transform .7s cubic-bezier(.3,.7,.2,1)}
.fly3 .f .gl{position:absolute;inset:0;z-index:3;background:linear-gradient(105deg,transparent 35%,rgba(255,255,255,.75) 50%,transparent 65%);background-size:260% 100%;background-position:130% 0}
.fly3.glint .f .gl{animation:glint 1.1s ease-out forwards}
.fly{position:fixed;left:0;top:0;z-index:210;transform-origin:0 0;border-radius:2px 6px 6px 2px;overflow:hidden;box-shadow:-6px 0 0 -2px var(--sp,#0B2350),0 30px 60px rgba(11,35,80,.35);will-change:transform;pointer-events:none}
.fly img{display:block;width:100%;height:100%;object-fit:cover}
.fly::before{content:"";position:absolute;left:0;top:0;bottom:0;width:5%;background:linear-gradient(90deg,rgba(0,0,0,.3),rgba(255,255,255,.2) 50%,transparent)}
.fly::after{content:"";position:absolute;inset:0;background:linear-gradient(105deg,transparent 35%,rgba(255,255,255,.75) 50%,transparent 65%);background-size:260% 100%;background-position:130% 0}
.fly.glint::after{animation:glint 1.1s ease-out forwards}
@keyframes glint{to{background-position:-30% 0}}
@media(max-width:820px){.bov{flex-direction:column;gap:20px;text-align:center}.bov .ph{height:min(48svh,110vw)}.bov .lb{text-align:center}.bov .inf{max-width:88vw}.bov h3{font-size:24px}.bov .x{top:12px;right:12px}}
"""
def bov_js():
    data=[dict(t=b[0],img=b[2],u=b[3],cta=b[4],live=b[5]=='live',sp=b[6],r=(b[7] if len(b)>7 else 1.5),cm=CMSLUG.get(b[0],'')) for b in [BOOKS[j] for j in SHELF]]
    X=EXT.replace("'","\\'");A=ARR.replace("'","\\'")
    return "<script>(()=>{const D="+json.dumps(data)+",EX='"+X+"',AR='"+A+"';"+r"""
const {whoosh,chime,back}=SFX;
const ov=document.createElement('div');ov.className='bov';ov.innerHTML='<button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg></button><div class="ph"></div><div class="inf"></div>';document.body.appendChild(ov);
let fly=null,src=null,cellEl=null,pend=null,tmr=[];
const cells=()=>[...document.querySelectorAll('.cell')];
const clr=()=>{tmr.forEach(clearTimeout);tmr=[]},later=(f,ms)=>tmr.push(setTimeout(f,ms));
function finish(){if(!pend)return;const p=pend;pend=null;p.f.remove();p.s.style.visibility='';if(!fly)document.body.classList.remove('ov')}
function geo(r0,b,w1){return {s:r0.width/w1,x:r0.left,y:r0.bottom-r0.width*b.r}}
function open(i,thenGo){if(fly)return;clr();finish();const b=D[i];cellEl=cells()[i];src=cellEl.querySelector('.b3');
 ov.style.setProperty('--r',b.r);ov.querySelector('.inf').innerHTML=`<div class="lb"><h3>${b.t}</h3><span class="st ${b.live?'live':'soon'}"><i></i>${b.live?'Available now':'Coming soon'}</span></div>`+(b.u||b.cm?`<div class="acts">${b.u?`<a class="go" href="${b.u}">${b.cta}${b.u.startsWith('http')?EX:AR}</a>`:''}${b.cm?`<a class="go cmb" href="/community/${b.cm}/">Community for this book${AR}</a>`:''}</div>`:'');
 document.body.classList.add('ov');ov.classList.add('on');
 const r0=cellEl.getBoundingClientRect(),r1=ov.querySelector('.ph').getBoundingClientRect(),w1=r1.height/b.r,x1=r1.left+(r1.width-w1)/2,y1=r1.top,g=geo(r0,b,w1);
 const f=document.createElement('div');f.className='fly3';const cl=src.cloneNode(true);const t0=getComputedStyle(src).transform;cl.style.transform=t0;cl.style.transition='none';
 cl.querySelector('.f').insertAdjacentHTML('beforeend','<i class="gl"></i>');f.appendChild(cl);f.dataset.t0=t0;
 f.style.setProperty('--r',b.r);f.style.setProperty('--bw',w1+'px');Object.assign(f.style,{left:x1+'px',top:y1+'px',transition:'none',transform:`translate(${g.x-x1}px,${g.y-y1}px) scale(${g.s})`});
 document.body.appendChild(f);src.style.visibility='hidden';fly=f;whoosh();f.offsetWidth;
 f.style.transition='transform .8s cubic-bezier(.2,.85,.25,1)';f.style.transform='none';cl.style.transition='transform .8s cubic-bezier(.25,.8,.25,1)';cl.style.transform='rotateY(0deg)';
 later(()=>ov.classList.add('ready'),380);
 later(()=>{if(fly!==f)return;f.classList.add('glint');chime();if(thenGo)later(()=>location.href=thenGo,600)},780)}
function close(){if(!fly)return;clr();const f=fly,s0=src,c0=cellEl;fly=null;const b=D[cells().indexOf(c0)],w1=parseFloat(f.style.getPropertyValue('--bw')),r0=c0.getBoundingClientRect(),g=geo(r0,b,w1);
 ov.classList.remove('ready','on');f.classList.remove('glint');back();
 f.style.transition='transform .6s cubic-bezier(.4,0,.2,1)';f.style.transform=`translate(${g.x-parseFloat(f.style.left)}px,${g.y-parseFloat(f.style.top)}px) scale(${g.s})`;
 const cl=f.firstElementChild;cl.style.transition='transform .6s cubic-bezier(.4,0,.2,1)';cl.style.transform=f.dataset.t0;
 pend={f,s:s0};later(finish,620)}
function reset(){clr();pend=null;document.querySelectorAll('.fly3').forEach(x=>x.remove());fly=null;document.querySelectorAll('.cell .b3').forEach(x=>x.style.visibility='');ov.classList.remove('on','ready');document.body.classList.remove('ov')}
addEventListener('pageshow',e=>{if(e.persisted)reset()});addEventListener('pagehide',()=>setTimeout(reset,0));
ov.addEventListener('click',e=>{if(e.target===ov||e.target.closest('.x'))close()});addEventListener('keydown',e=>{if(e.key==='Escape')close()},true);
document.querySelectorAll('.cell').forEach((c,i)=>c.onclick=()=>{c.closest('.lib').classList.add('used');open(i)});
document.querySelectorAll('.labels .lb').forEach((l,i)=>{const a=l.querySelector('a.buy,a:not(.dis)');if(a)a.addEventListener('click',e=>{e.preventDefault();open(i,a.href)})});
})()</script>"""
RACK_CSS=r"""
.mov{position:fixed;inset:0;z-index:200;display:none;flex-direction:column;align-items:center;justify-content:center;gap:22px;padding:24px;background:rgba(9,18,38,0);-webkit-backdrop-filter:blur(0);backdrop-filter:blur(0);transition:background .45s ease,backdrop-filter .45s ease}
.mov.on{display:flex}.mov.ready{background:rgba(9,18,38,.72);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}.mov.out{background:rgba(9,18,38,0)}
.mov .mrow{display:flex;align-items:center;gap:clamp(14px,4vw,48px)}
.mov .mst{perspective:1600px;--rx:0deg;--ry:0deg}
.mov .mbk{position:relative;height:min(70svh,640px);aspect-ratio:3/4;transform-style:preserve-3d;transform-origin:50% 50%;transition:transform .65s cubic-bezier(.2,.8,.2,1),opacity .3s;border-radius:2px 5px 5px 2px;box-shadow:0 40px 70px -20px rgba(0,0,0,.6),0 0 0 1px rgba(0,0,0,.25)}
.mov.ready .mbk{transform:rotateX(var(--rx)) rotateY(var(--ry))}
.mov .mbk img{display:block;width:100%;height:100%;object-fit:cover;border-radius:inherit}
.mov .mbk .sp{position:absolute;left:0;top:0;bottom:0;width:3.5%;background:linear-gradient(90deg,rgba(0,0,0,.35),rgba(255,255,255,.18) 45%,rgba(0,0,0,.12));pointer-events:none}
.mov .mbk .gl{position:absolute;inset:0;border-radius:inherit;background:linear-gradient(115deg,rgba(255,255,255,.22),rgba(255,255,255,0) 38%);pointer-events:none}
.mov .mbk::after{content:"";position:absolute;top:1%;bottom:1%;right:-6px;width:6px;background:repeating-linear-gradient(90deg,#f4f1ea 0 1px,#d8d3c8 1px 2px);transform:rotateY(90deg);transform-origin:left;border-radius:0 2px 2px 0}
.mov .mbk.fl{transform:rotateY(-70deg) translateX(-30%)!important;opacity:0}.mov .mbk.fr{transform:rotateY(70deg) translateX(30%)!important;opacity:0}
.mov .mbk.il{transition:none!important;transform:rotateY(70deg) translateX(30%)!important;opacity:0}.mov .mbk.ir{transition:none!important;transform:rotateY(-70deg) translateX(-30%)!important;opacity:0}
.mov .minf{text-align:center;color:#fff;opacity:0;transform:translateY(8px);transition:opacity .35s .2s,transform .45s .2s}.mov.ready .minf{opacity:1;transform:none}
.mov .minf h3{margin:0;font:800 clamp(22px,2.6vw,32px)/1.15 var(--sans);letter-spacing:-.02em;color:#fff}
.mov .minf .s{margin-top:6px;font:500 14px var(--sans);color:rgba(255,255,255,.72)}.mov .minf .l a{display:inline-flex;align-items:center;gap:6px;margin-top:10px;font:600 14px var(--sans);color:#fff}
.mov .minf .l a{white-space:nowrap}.mov .minf .l a svg{width:14px;height:14px;flex:none}
.mov .ma,.mov .x{width:46px;height:46px;flex:none;border-radius:var(--rad);border:1px solid rgba(255,255,255,.25);cursor:pointer;display:grid;place-items:center;color:#fff;background:rgba(255,255,255,.12);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
.mov .ma svg,.mov .x svg{width:19px;height:19px}.mov .x{position:absolute;top:20px;right:20px;opacity:0;transition:opacity .3s}.mov.ready .x{opacity:1}
@media(max-width:820px){.mov .mbk{height:min(60svh,calc(78vw*4/3))}.mov .mrow{gap:0;position:relative}.mov .ma{position:absolute;bottom:-62px;z-index:2}.mov .ma.l{left:calc(50% - 52px)}.mov .ma.r{left:calc(50% + 6px)}.mov .minf{margin-top:60px}.mov .x{top:14px;right:14px}}


.rackw{--mw:clamp(96px,min(17vw,24svh),215px);position:relative;display:inline-block;padding:calc(var(--mw)*.34) calc(var(--mw)*.2) 0}
.rack-back{position:absolute;left:0;right:0;top:calc(var(--mw)*.62);bottom:calc(var(--mw)*.1);border-radius:var(--rad2);background:linear-gradient(180deg,#E9EDF4,#DAE0EA);box-shadow:inset 0 0 0 1px rgba(11,35,80,.06)}
.slots{position:relative;display:flex;gap:calc(var(--mw)*.12);align-items:flex-end}
.slot{position:relative;z-index:1;cursor:pointer;transition:transform .55s cubic-bezier(.2,.8,.2,1),filter .4s}
.slot .mag{box-shadow:0 1px 2px rgba(11,35,80,.08),0 10px 22px rgba(11,35,80,.12)}
.slot:hover{transform:translateY(-5%)}
.slot.on{transform:translateY(-22%)}
.rackw.has .slot:not(.on){filter:brightness(.97) saturate(.88)}
.lip{position:absolute;left:0;right:0;bottom:0;height:calc(var(--mw)*.44);z-index:2;border-radius:14px;background:linear-gradient(180deg,#DDAE7C,#BE8A57 45%,#93623A);box-shadow:0 20px 32px rgba(11,35,80,.18),inset 0 2px 0 rgba(255,255,255,.35)}
.lip::before{content:"";position:absolute;left:4%;right:4%;top:22%;height:1px;background:rgba(255,255,255,.25)}
.rcap{margin-top:30px;text-align:center}.mlib .rcap{margin:0 0 clamp(14px,3svh,30px)}
.rcap .in{transition:opacity .3s,transform .3s}.rcap .in.sw{opacity:0;transform:translateY(6px)}
.rcap h3{margin:0;font:800 clamp(20px,2.2vw,26px)/1.2 var(--sans);letter-spacing:-.02em;color:var(--navy)}
.rcap .s{margin-top:5px;font:500 14px var(--sans);color:var(--mut)}
.rcap a{display:inline-flex;align-items:center;gap:8px;margin-top:14px;padding:11px 20px;border-radius:var(--rad);font:600 14px var(--sans);color:#fff;background:var(--navy)}
.rcap a svg{width:15px;height:15px}
@media(max-width:820px){.rackw{--mw:min(25vw,22svh);padding:calc(var(--mw)*.34) calc(var(--mw)*.14) 0}.lip{border-radius:10px}.rcap{margin-top:18px}.rcap .s{font-size:13px}}
"""
CRATE_CSS=r"""
.crw{--mw:clamp(112px,min(19vw,25svh),245px);position:relative;display:flex;flex-direction:column;align-items:center;gap:clamp(14px,2.4svh,24px)}.cnav{display:flex;gap:10px}.crw .mz{cursor:zoom-in}
.crw .arr{position:relative;flex:none;width:46px;height:46px;border-radius:var(--rad);border:0;cursor:pointer;display:grid;place-items:center;color:var(--navy);background:#fff;box-shadow:inset 0 0 0 1px var(--line),0 8px 20px rgba(11,35,80,.1)}
.crw .arr svg{width:19px;height:19px}
.crate{position:relative;width:calc(var(--mw)*1.72);aspect-ratio:1000/692;margin-top:calc(var(--mw)*.62)}
.crate .cb,.crate .cfr{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none}
.crate .cb{z-index:0;filter:drop-shadow(0 18px 22px rgba(11,35,80,.18))}.crate .cfr{z-index:50}
.crate .in{position:absolute;left:5%;right:5%;bottom:6%;height:56%;border-radius:4px;background:linear-gradient(180deg,#5A3A20,#7A5131 40%,#8E6038);box-shadow:inset 0 10px 18px rgba(0,0,0,.35)}
.crate .mz{position:absolute;left:50%;bottom:18%;width:var(--mw);margin-left:calc(var(--mw)/-2);transform-origin:50% 100%;transition:transform .65s cubic-bezier(.2,.8,.2,1),filter .5s;cursor:pointer}
.crate .cf{position:absolute;left:0;right:0;bottom:0;height:44%;z-index:50;pointer-events:none}
.crate .pl{position:absolute;left:0;right:0;height:31%;border-radius:3px;background:
 repeating-linear-gradient(90deg,rgba(255,255,255,0) 0 37px,rgba(90,55,25,.08) 37px 39px,rgba(255,255,255,0) 39px 71px),
 linear-gradient(180deg,rgba(255,255,255,.22),rgba(255,255,255,0) 30%,rgba(0,0,0,.12)),
 linear-gradient(90deg,#C99A66,#D9AE7C 30%,#C4935E 60%,#D3A573);box-shadow:0 2px 0 rgba(0,0,0,.18),inset 0 1px 0 rgba(255,255,255,.35)}
.crate .pl:nth-child(1){top:0}.crate .pl:nth-child(2){top:34.5%}.crate .pl:nth-child(3){top:69%}
.crate .post{position:absolute;top:-4%;bottom:0;width:8%;border-radius:3px;background:linear-gradient(90deg,#B27E4B,#C9965F 50%,#A8743F);box-shadow:inset 0 1px 0 rgba(255,255,255,.3),2px 0 3px rgba(0,0,0,.15)}
.crate .post.l{left:-2%}.crate .post.r{right:-2%}
.crate .post::before,.crate .post::after{content:"";position:absolute;left:50%;width:5px;height:5px;margin-left:-2.5px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#d9dde4,#6b7280)}
.crate .post::before{top:18%}.crate .post::after{bottom:18%}
.crate .floor{position:absolute;left:-6%;right:-6%;bottom:-5%;height:12%;background:radial-gradient(50% 50% at 50% 50%,rgba(11,35,80,.25),transparent 70%);filter:blur(3px)}
.mcov{position:relative;width:100%;aspect-ratio:3/4;border-radius:2px 4px 4px 2px;overflow:hidden;background:var(--c);box-shadow:0 1px 1px rgba(0,0,0,.2),0 8px 16px rgba(0,0,0,.22)}
.mcov img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 24%}
.mcov.im::before{display:none}.mcov.im img{object-position:50% 0}
.mcov::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,var(--c) 0,rgba(0,0,0,0) 32%,rgba(0,0,0,0) 62%,rgba(0,0,0,.65));z-index:1}
.mcov::after{content:"";position:absolute;inset:0;z-index:3;background:linear-gradient(90deg,rgba(0,0,0,.3),rgba(255,255,255,.15) 3%,transparent 7%),linear-gradient(120deg,rgba(255,255,255,.22),transparent 35%)}
.mcov .mh{position:absolute;left:7%;right:7%;top:5%;z-index:2;font:700 calc(var(--mw)*.16)/.92 var(--mf);letter-spacing:-.02em;color:#fff;text-transform:var(--tt)}
.mcov .cl{position:absolute;left:7%;right:7%;bottom:6%;z-index:2;color:#fff}
.mcov .cl b{display:block;font:800 calc(var(--mw)*.072)/1.05 var(--sans);letter-spacing:-.01em}
.mcov .cl span{display:block;margin-top:4%;font:600 calc(var(--mw)*.038) var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--a)}
@media(max-height:500px){.crw{--mw:min(20vw,17svh)!important}}
@media(max-width:820px){.crw{--mw:min(36vw,24svh)}.crw .arr{width:38px;height:38px}}
"""
MCF={'The Silicon Review':("'Playfair Display',serif",'none'),'Passion Vista':("'Playfair Display',serif",'none'),'Brainz Magazine':('Inter,sans-serif','uppercase')}
def mcov(m):
    f,tt=MCF.get(m['t'],('Inter,sans-serif','none'))
    name=m['t'].replace(' Magazine','')
    if m.get('img'): return f'<div class="mcov im"><img src="{B}/img/{m["img"]}" alt="{e(m["t"])} cover" decoding="async"></div>'
    return f'<div class="mcov" style="--c:{m["bg"]};--a:{m["ac"]};--mf:{f};--tt:{tt}"><img src="{B}/img/portrait-sm.webp" alt="" decoding="async"><div class="mh">{e(name)}</div><div class="cl"><b>Manuel R. Aragon</b><span>{e(m["ft"])}</span></div></div>'
def lazy(h,k):
    return h if k<6 else h.replace(' decoding="async"',' loading="lazy" decoding="async"')
def rack():
    n=len(MAGS);h=(n+1)//2
    def mz(k,m):
        c=mcov(m)
        if m.get('img'):c=c.replace(f'{B}/img/{m["img"]}',f'{B}/img/ms/{m["img"]}')
        return f'<div class="mz" data-i="{k}">{c.replace(' decoding="async"',' loading="lazy" decoding="async"') if k%h>=6 else c}</div>'
    rows=''.join(f'<div class="srow"><div class="trk">'+''.join(mz(k,MAGS[k]) for k in rng)+'</div></div><div class="shp"><i></i></div>' for rng in (range(0,h),range(h,n)))
    return f'<div class="crw shv"><div class="wall">{rows}</div><div class="cnav"><button class="arr l" type="button" aria-label="Previous">{LA}</button><button class="key" type="button" aria-label="Open all magazines"><span class="kic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2.586 17.414A2 2 0 0 0 2 18.828V21a1 1 0 0 0 1 1h3a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h1a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h.172a2 2 0 0 0 1.414-.586l.814-.814a6.5 6.5 0 1 0-4-4z"/><circle cx="16.5" cy="7.5" r=".5" fill="currentColor"/></svg></span><span>Open all</span></button><button class="arr r" type="button" aria-label="Next">{RA}</button></div></div>'
RACK_CAP='<div class="rcap"><div class="in"><h3></h3><div class="s"></div><div class="l"></div></div></div>'
RACK_JS="<script>(()=>{const M="+json.dumps([dict(t=m['t'],s=m['s'],u=m['u'],img=B+'/img/'+m['img'],c=MAGCAT.get(m['t'],'Business & Leadership')) for m in MAGS])+",X='"+EXT.replace("'","\\'")+"';"+r"""
const SAFE=u=>typeof u==='string'&&/^https?:\/\/[^\s"'<>]+$/i.test(u)?u:'';
try{const s=JSON.parse(localStorage.getItem('ma-cover-links')||'{}');M.forEach(m=>{if(!m.u&&SAFE(s[m.t]))m.u=SAFE(s[m.t])})}catch(e){}
fetch('/api/cover-links',{cache:'no-store'}).then(r=>r.ok?r.json():null).then(d=>{if(!d||!d.links)return;M.forEach(m=>{if(!m.u&&SAFE(d.links[m.t]))m.u=SAFE(d.links[m.t])});document.querySelectorAll('.crw').forEach(W=>W.refresh&&W.refresh())}).catch(()=>{});
const POS=[[0,0,0,1],[-20,-12,-4,.95],[20,-21,4,.9],[-10,-28,-2,.86]];
document.querySelectorAll('.crw').forEach(W=>{const cap=W.parentElement.querySelector('.rcap .in'),ms=[...W.querySelectorAll('.mz')];let order=ms.map((_,i)=>i);const SH=W.classList.contains('shv'),TR=[...W.querySelectorAll('.trk')];let off=0;
 const shMax=()=>Math.max(0,...TR.map(t=>t.scrollWidth-t.parentElement.clientWidth));
 const shSet=v=>{off=Math.max(0,Math.min(shMax(),v));TR.forEach(t=>t.style.transform=`translateX(${-Math.min(off,Math.max(0,t.scrollWidth-t.parentElement.clientWidth))}px)`);W.querySelector('.arr.l').disabled=off<=0;W.querySelector('.arr.r').disabled=off>=shMax()-1};
 if(SH){let sx=null,so=0;TR.forEach(t=>{const r=t.parentElement;r.addEventListener('touchstart',e=>{sx=e.touches[0].clientX;so=off;TR.forEach(x=>x.style.transition='none')},{passive:true});r.addEventListener('touchmove',e=>{if(sx===null)return;const d=e.touches[0].clientX-sx;if(Math.abs(d)>6){e.stopPropagation();shSet(so-d)}},{passive:true});r.addEventListener('touchend',()=>{sx=null;TR.forEach(x=>x.style.transition='')});r.addEventListener('wheel',e=>{if(Math.abs(e.deltaX)>Math.abs(e.deltaY)){e.preventDefault();e.stopPropagation();TR.forEach(x=>x.style.transition='none');shSet(off+e.deltaX);clearTimeout(r._t);r._t=setTimeout(()=>TR.forEach(x=>x.style.transition=''),120)}},{passive:false})});addEventListener('resize',()=>shSet(off))}
 const place=()=>{if(SH){const m=M[order[0]];if(cap){cap.querySelector('h3').textContent=m.t;cap.querySelector('.s').textContent=m.s;cap.querySelector('.l').innerHTML=m.u?`<a href="${m.u}" target="_blank" rel="noopener">Read the feature${X}</a>`:''}return}order.forEach((idx,k)=>{const p=POS[Math.min(k,POS.length-1)],el=ms[idx];el.style.zIndex=40-k;el.style.transform=`translate(${p[0]}%,${p[1]}%) rotate(${p[2]}deg) scale(${p[3]})`;el.style.filter=k?`brightness(${1-k*.07})`:'none'});
  const m=M[order[0]];cap.classList.add('sw');setTimeout(()=>{cap.querySelector('h3').textContent=m.t;cap.querySelector('.s').textContent=m.s;cap.querySelector('.l').innerHTML=m.u?`<a href="${m.u}" target="_blank" rel="noopener">Read the feature${X}</a>`:'';cap.classList.remove('sw')},200)};
 const front=i=>{order=[i,...order.filter(x=>x!==i)];place()};
 W.refresh=()=>place();W.go=d=>{if(SH){const r=TR[0].parentElement;shSet(off+d*r.clientWidth*.8);return}if(d>0)order.push(order.shift());else order.unshift(order.pop());place()};
 const MV=document.createElement('div');MV.className='mov';MV.innerHTML='<button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg></button><div class="mrow"><button class="ma l" type="button" aria-label="Previous">'+W.querySelector('.arr.l').innerHTML+'</button><div class="mst"><div class="mbk"><img alt=""><i class="sp"></i><i class="gl"></i></div></div><button class="ma r" type="button" aria-label="Next">'+W.querySelector('.arr.r').innerHTML+'</button></div><div class="minf"><h3></h3><div class="s"></div><div class="l"></div></div>';document.body.appendChild(MV);
 const GV=document.createElement('div');GV.className='mgv';
 const ORD=['Business & Leadership','Finance & Wealth','Lifestyle & Culture','News & World','Hollywood & Entertainment'];const cats=[...ORD.filter(c=>M.some(m=>m.c===c)),...new Set(M.map(m=>m.c).filter(c=>!ORD.includes(c)))];
 const key=t=>t.replace(/^the\s+/i,'').toLowerCase(),inCat=c=>M.map((m,i)=>[m,i]).filter(x=>x[0].c===c).sort((x,y)=>key(x[0].t).localeCompare(key(y[0].t)));
 const SI='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>';
 GV.innerHTML='<div class="mgvh"><div class="in"><div class="mgvt"><div class="tt"><b>Magazines</b><span>'+M.length+' covers · '+cats.length+' categories</span></div><label class="mgs">'+SI+'<input type="search" placeholder="Search magazines" aria-label="Search magazines" autocomplete="off"></label><button class="mgx" type="button" aria-label="Close">'+MV.querySelector('.x').innerHTML+'</button></div><div class="mgvc"><button type="button" class="on" data-c="">All <i>'+M.length+'</i></button>'+cats.map(c=>'<button type="button" data-c="'+c+'">'+c+' <i>'+inCat(c).length+'</i></button>').join('')+'</div></div></div><div class="mgvb">'+cats.map(c=>'<section data-c="'+c+'"><div class="mgsh"><h4>'+c+'</h4><span>'+inCat(c).length+' magazines</span></div><div class="mgg">'+inCat(c).map(([m,i])=>'<button type="button" class="mgc" data-i="'+i+'" data-q="'+(m.t+' '+m.s+' '+c).toLowerCase().replace(/"/g,'')+'"><span class="mgi"><img loading="lazy" decoding="async" src="'+m.img+'" alt="'+m.t.replace(/"/g,'&quot;')+' cover"></span><b>'+m.t+'</b><small>'+m.s+'</small></button>').join('')+'</div></section>').join('')+'<p class="mge">No magazines match your search.</p></div>';
 document.body.appendChild(GV);
 ['wheel','touchstart','touchmove','touchend'].forEach(t=>GV.addEventListener(t,e=>e.stopPropagation(),{passive:true}));
 GV.querySelectorAll('.mgg').forEach(g=>[...g.children].forEach((c,k)=>c.style.setProperty('--d',Math.min(k,12)*30+'ms')));
 const HD=GV.querySelector('.mgvh'),CH=[...GV.querySelectorAll('.mgvc button')],SE=[...GV.querySelectorAll('.mgvb section')],SQ=GV.querySelector('.mgs input');
 const act=c=>CH.forEach(x=>{const on=x.dataset.c===c;if(on&&!x.classList.contains('on')){const r=x.parentElement;r.scrollTo({left:x.offsetLeft-r.clientWidth/2+x.offsetWidth/2,behavior:'smooth'})}x.classList.toggle('on',on)});
 let lockSpy=0;
 GV.addEventListener('scroll',()=>{if(performance.now()<lockSpy||SQ.value)return;const y=HD.offsetHeight+24;let c='';SE.forEach(sec=>{if(sec.style.display!=='none'&&sec.getBoundingClientRect().top<=y)c=sec.dataset.c});act(c)},{passive:true});
 CH.forEach(b=>b.onclick=()=>{if(SQ.value){SQ.value='';search()}const c=b.dataset.c;act(c);lockSpy=performance.now()+700;const sec=c&&GV.querySelector('section[data-c="'+c+'"]');GV.scrollTo({top:sec?sec.offsetTop-HD.offsetHeight-6:0,behavior:'smooth'})});
 const search=()=>{const q=SQ.value.trim().toLowerCase();let n=0;SE.forEach(sec=>{let k=0;sec.querySelectorAll('.mgc').forEach(c=>{const ok=!q||c.dataset.q.includes(q);c.style.display=ok?'':'none';if(ok)k++});sec.style.display=k?'':'none';sec.querySelector('.mgsh span').textContent=k+(k===1?' magazine':' magazines');n+=k});GV.classList.toggle('none',!n);act(q?'#':'');GV.scrollTop=0};
 SQ.addEventListener('input',search);
 const KB=W.querySelector('.key');
 const openGrid=i=>{GV.classList.add('on');GV.querySelectorAll('.mgc.hit').forEach(x=>x.classList.remove('hit'));if(i!=null){const c=GV.querySelector('.mgc[data-i="'+i+'"]');if(c){c.classList.add('hit');setTimeout(()=>c.scrollIntoView({block:'center'}),60)}}else GV.scrollTop=0};
 const closeGrid=()=>{GV.classList.remove('on');KB.classList.remove('turn');if(SQ.value){SQ.value='';search()}};
 GV.querySelector('.mgx').onclick=closeGrid;
 GV.querySelectorAll('.mgvc button').forEach(b=>b.onclick=()=>{GV.querySelectorAll('.mgvc button').forEach(x=>x.classList.toggle('on',x===b));const c=b.dataset.c;GV.querySelectorAll('.mgvb section').forEach(sec=>sec.style.display=!c||sec.dataset.c===c?'':'none');GV.scrollTop=0;b.scrollIntoView({inline:'center',block:'nearest'})});
 GV.querySelectorAll('.mgc').forEach(c=>c.onclick=()=>open(+c.dataset.i));
 KB.onclick=()=>{KB.classList.add('turn');setTimeout(()=>openGrid(),420)};
 addEventListener('keydown',e=>{if(!GV.classList.contains('on')||MV.classList.contains('on'))return;e.stopImmediatePropagation();if(e.key==='Escape')closeGrid()},true);
 const bk=MV.querySelector('.mbk'),im=bk.querySelector('img');let cur=-1,busy=0;
 const fill=i=>{cur=i;im.src=M[i].img;im.alt=M[i].t+' cover';MV.querySelector('h3').textContent=M[i].t;MV.querySelector('.minf .s').textContent=M[i].s;MV.querySelector('.minf .l').innerHTML=M[i].u?`<a href="${M[i].u}" target="_blank" rel="noopener">Read the feature${X}</a>`:''};
 let src=null;const srcFor=i=>GV.classList.contains('on')?GV.querySelector('.mgc[data-i="'+i+'"] .mgi'):ms[i];
 const fromEl=(el,inv)=>{const a=el.getBoundingClientRect(),b=bk.getBoundingClientRect();const sx=a.width/b.width,dx=a.left+a.width/2-(b.left+b.width/2),dy=a.top+a.height/2-(b.top+b.height/2);return `translate(${dx}px,${dy}px) scale(${sx}) rotateY(${inv?0:-28}deg)`};
 const open=i=>{if(busy)return;busy=1;fill(i);document.body.classList.add('ov');MV.classList.add('on');bk.style.transition='none';bk.style.transform=fromEl(srcFor(i));bk.offsetWidth;requestAnimationFrame(()=>{bk.style.transition='';bk.style.transform='';MV.classList.add('ready');setTimeout(()=>busy=0,700)})};
 const close=()=>{if(busy||!MV.classList.contains('on'))return;busy=1;MV.classList.remove('ready');bk.style.transform=fromEl(srcFor(cur),1);MV.classList.add('out');setTimeout(()=>{MV.classList.remove('on','out');bk.style.transform='';bk.style.transition='none';document.body.classList.remove('ov');busy=0},520)};
 const step=d=>{if(busy)return;const n=(cur+d+M.length)%M.length;bk.classList.add(d>0?'fl':'fr');busy=1;setTimeout(()=>{fill(n);front(n);bk.classList.remove('fl','fr');bk.classList.add(d>0?'il':'ir');bk.offsetWidth;bk.classList.remove('il','ir');setTimeout(()=>busy=0,420)},300)};
 MV.querySelector('.x').onclick=close;MV.onclick=e=>{if(e.target===MV||e.target.classList.contains('mrow'))close()};MV.querySelector('.ma.l').onclick=()=>step(-1);MV.querySelector('.ma.r').onclick=()=>step(1);
 addEventListener('keydown',e=>{if(!MV.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1)});
 MV.addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;const r=MV.getBoundingClientRect();bk.parentElement.style.setProperty('--ry',((e.clientX/r.width)-.5)*16+'deg');bk.parentElement.style.setProperty('--rx',(.5-(e.clientY/r.height))*10+'deg')});
 let tx=null;MV.addEventListener('touchstart',e=>{tx=e.touches[0].clientX},{passive:true});MV.addEventListener('touchend',e=>{if(tx===null)return;const d=e.changedTouches[0].clientX-tx;tx=null;if(Math.abs(d)>45)step(d<0?1:-1)});
 ms.forEach((el,i)=>el.onclick=()=>{if(SH){front(i);open(i);return}front(i);KB.classList.add('turn');setTimeout(()=>openGrid(i),380)});
 W.querySelector('.arr.r').onclick=()=>W.go(1);W.querySelector('.arr.l').onclick=()=>W.go(-1);place();if(SH)requestAnimationFrame(()=>shSet(0))})})()</script>"""
WALL_CSS=r"""
.wallw{--fw:clamp(70px,min(11vw,14.5svh),150px);display:grid;grid-template-columns:repeat(4,var(--fw));column-gap:calc(var(--fw)*.34);row-gap:calc(var(--fw)*.46);justify-content:center;padding-top:calc(var(--fw)*.24)}
.fr{position:relative;width:var(--fw);aspect-ratio:5/6;cursor:pointer;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.fr::before{content:"";position:absolute;left:-30%;right:-30%;top:-22%;height:85%;background:radial-gradient(50% 60% at 50% 0,rgba(255,236,196,.55),rgba(255,236,196,0) 70%);pointer-events:none}
.fr .lamp{position:absolute;left:50%;top:calc(var(--fw)*-.15);width:46%;height:calc(var(--fw)*.05);min-height:4px;margin-left:-23%;border-radius:3px;background:linear-gradient(180deg,#F1DCA4,#B58A3A 60%,#7E5D22);box-shadow:0 2px 3px rgba(0,0,0,.2);z-index:2}
.fr .lamp::after{content:"";position:absolute;left:50%;bottom:100%;width:2px;height:calc(var(--fw)*.06);margin-left:-1px;background:#9C7A35}
.fr .bx{position:absolute;inset:0;padding:8%;border-radius:2px;background:linear-gradient(135deg,#3A342E 0%,#1B1815 40%,#120F0D 60%,#2A2520 100%);
 box-shadow:inset 1px 1px 0 rgba(255,255,255,.22),inset -1px -1px 0 rgba(0,0,0,.6),inset 0 0 0 3px rgba(0,0,0,.25),2px 3px 3px rgba(20,25,40,.22),8px 18px 22px -4px rgba(20,25,40,.32)}
.fr .mat{position:relative;width:100%;height:100%;padding:11%;background:linear-gradient(160deg,#FFFFFF,#F3F0EA 70%,#ECE8E0);
 box-shadow:inset 2px 2px 0 rgba(0,0,0,.18),inset -1px -1px 0 rgba(255,255,255,.9),inset 0 0 0 5px #F8F6F1,inset 1px 1px 0 6px rgba(0,0,0,.08),inset 3px 4px 10px rgba(0,0,0,.12);display:flex;align-items:center;justify-content:center;overflow:hidden}
.fr .mat::after{content:"";position:absolute;inset:0;background:linear-gradient(118deg,rgba(255,255,255,0) 20%,rgba(255,255,255,.55) 36%,rgba(255,255,255,0) 48%),linear-gradient(118deg,rgba(255,255,255,0) 54%,rgba(255,255,255,.25) 60%,rgba(255,255,255,0) 66%);pointer-events:none}
.fr svg{width:100%;height:auto;display:block;filter:drop-shadow(1px 3px 3px rgba(0,0,0,.25))}
.fr .lgc{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:calc(var(--fw)*.06);width:100%;height:100%}.fr .lgc .bimg{height:auto;max-height:62%;flex:none}.fr .lgc small{display:block;margin-top:calc(var(--fw)*-.04);font:600 calc(var(--fw)*.042)/1 Inter,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:#8A6A2E}.fr .lgc .pre{display:block;margin:calc(var(--fw)*-.03) 0 calc(var(--fw)*-.045);font:italic 500 calc(var(--fw)*.05)/1 'Playfair Display',Georgia,serif;color:#8A6A2E;letter-spacing:.02em}.fr .lgc b{display:block;text-align:center;font:700 calc(var(--fw)*.072)/1.2 'Playfair Display',Georgia,serif;color:#1F2A44;letter-spacing:-.005em;text-wrap:balance}
.fr .bimg{width:100%;height:100%;object-fit:contain;display:block;filter:drop-shadow(1px 3px 3px rgba(0,0,0,.22))}
.fr:hover{transform:translateY(-2px)}
.fr.on{transform:scale(1.06)}
.fr.on .bx{box-shadow:inset 1px 1px 0 rgba(255,255,255,.22),inset -1px -1px 0 rgba(0,0,0,.6),0 0 0 2px #C9A14E,10px 22px 28px -4px rgba(20,25,40,.36)}
@media(max-width:820px){.wallw{--fw:min(19vw,15svh);column-gap:calc(var(--fw)*.22);row-gap:calc(var(--fw)*.42)}}
"""
BADGE_THEME=[('#0B2350','gold'),('#121212','gold'),('#6E1B2B','gold'),('#0F4A35','gold'),('#13306B','gold'),('#1A1A1A','gold'),('#173A6B','silver'),('#222831','silver')]
def badge(i,t,o,y):
    if t in LOGO_CAP:return f'<div class="lgc"><img class="bimg" src="/manuel-aragon/img/aw-{BADGE_IMG[t]}.webp" alt="{html.escape(LOGO_ALT.get(t,o))}" loading="lazy">{'<i class="pre">presents</i>' if t in LOGO_PRE else ''}<b>{html.escape(t)}</b>{f'<small>{html.escape(LOGO_SUB[t])}</small>' if t in LOGO_SUB else ''}</div>'
    if t in BADGE_IMG:return f'<img class="bimg" src="/manuel-aragon/img/aw-{BADGE_IMG[t]}.webp" alt="{html.escape(t)}" loading="lazy">'
    import math,html as H
    ring,metal=BADGE_THEME[i%len(BADGE_THEME)]
    g=('#7A5520','#F6E2A2','#C99A45','#8A6526') if metal=='gold' else ('#5E6672','#F4F7FA','#AEB6C2','#626A76')
    id_=f'b{i}'
    pts=[]
    for k in range(64):
        r=97 if k%2==0 else 91;an=k*math.pi/32
        pts.append(f'{100+r*math.cos(an):.1f},{100+r*math.sin(an):.1f}')
    words=t.replace('#1','No.1').split();lines=[''];mx=11
    for w in words:
        c=(lines[-1]+' '+w).strip()
        if len(c)>mx and lines[-1]:lines.append(w)
        else:lines[-1]=c
    lines=lines[:3];fs={1:17,2:15,3:13}[len(lines)];lh=fs*1.12
    y0=112-(len(lines)-1)*lh/2
    tl=''.join(f'<tspan x="100" y="{y0+k*lh:.1f}">{H.escape(l)}</tspan>' for k,l in enumerate(lines))
    top=H.escape(o.upper());bot=H.escape(y if y else 'HONOREE')
    star=f'<path d="M100 60l4.7 9.5 10.5 1.5-7.6 7.4 1.8 10.4L100 83.9l-9.4 4.9 1.8-10.4-7.6-7.4 10.5-1.5z" fill="url(#{id_}g)"/><path d="M100 60v23.9l9.4 4.9-1.8-10.4 7.6-7.4-10.5-1.5z" fill="#000" opacity=".18"/>'
    return f"""<svg viewBox="0 0 200 200" role="img" aria-label="{H.escape(t)}"><defs><linearGradient id="{id_}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{g[1]}"/><stop offset=".45" stop-color="{g[2]}"/><stop offset=".75" stop-color="{g[0]}"/><stop offset="1" stop-color="{g[3]}"/></linearGradient>
<path id="{id_}t" d="M28,100 A72,72 0 0 1 172,100"/><path id="{id_}b" d="M24,100 A76,76 0 0 0 176,100"/></defs>
<polygon points="{' '.join(pts)}" fill="url(#{id_}g)"/><circle cx="100" cy="100" r="86" fill="{ring}"/><circle cx="100" cy="100" r="86" fill="none" stroke="url(#{id_}g)" stroke-width="2"/>
<circle cx="100" cy="100" r="60" fill="url(#{id_}g)"/><circle cx="100" cy="100" r="55" fill="#FBF6EA"/><circle cx="100" cy="100" r="55" fill="none" stroke="url(#{id_}g)" stroke-width="1.5"/>
<text font-family="Inter,sans-serif" font-weight="700" font-size="11" letter-spacing="1.6" fill="{g[1]}"><textPath href="#{id_}t" startOffset="50%" text-anchor="middle">{top}</textPath></text>
<text font-family="Inter,sans-serif" font-weight="700" font-size="11" letter-spacing="2.4" fill="{g[1]}" dominant-baseline="hanging"><textPath href="#{id_}b" startOffset="50%" text-anchor="middle">{bot}</textPath></text>
<circle cx="19" cy="100" r="3" fill="url(#{id_}g)"/><circle cx="181" cy="100" r="3" fill="url(#{id_}g)"/>
{star}<text text-anchor="middle" font-family="'Playfair Display',Georgia,serif" font-weight="700" font-size="{fs}" fill="{ring}">{tl}</text></svg>"""
def wall():
    return '<div class="wallw">'+''.join(f'<div class="fr{" on" if i==0 else ""}"><i class="lamp"></i><div class="bx"><div class="mat">{badge(i,t,o,y)}</div></div></div>' for i,(t,o,y) in enumerate(AWARDS))+'</div>'
LA='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>'
RA='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>'
AW3_CSS=r"""
.awx{width:100%;display:flex;flex-direction:column;align-items:center}
.aw3{--ch:clamp(220px,52svh,540px);position:relative;width:min(960px,100%);height:var(--ch)}
.aw3 .it{position:absolute;left:50%;top:50%;will-change:transform;cursor:pointer}
.aw3 .fr{--fw:calc(var(--ch)*.74)}
.aw3 .lamp,.aw3 .fr::before,.awg .lamp,.awg .fr::before{display:none}
.aw3 .fr.on{transform:none}.aw3 .fr.on .bx{box-shadow:inset 1px 1px 0 rgba(255,255,255,.22),inset -1px -1px 0 rgba(0,0,0,.6),2px 3px 3px rgba(20,25,40,.22),10px 22px 28px -4px rgba(20,25,40,.34)}
.aw3 .arr{position:absolute;top:50%;margin-top:-24px;width:48px;height:48px;border-radius:var(--rad);border:0;cursor:pointer;display:grid;place-items:center;color:var(--navy);background:#fff;box-shadow:inset 0 0 0 1px var(--line),0 8px 20px rgba(11,35,80,.1);z-index:300}
.aw3 .arr svg{width:20px;height:20px}.aw3 .arr.l{left:0}.aw3 .arr.r{right:0}
.awx .rcap{margin-top:6px}
.awg{--fw:clamp(40px,min(5.4vw,7.2svh),72px);display:grid;grid-template-columns:repeat(8,var(--fw));gap:calc(var(--fw)*.28);margin-top:22px}
.awg .fr{--fw:inherit}.awg .fr .bx{padding:7%}.awg .fr .mat{padding:8%}
.awg .fr.on{transform:translateY(-3px)}
@media(max-width:820px){.aw3{--ch:min(44svh,96vw)}.aw3 .arr{width:40px;height:40px;margin-top:-20px}.awg{--fw:min(15vw,8.5svh);grid-template-columns:repeat(4,var(--fw));gap:calc(var(--fw)*.3);margin-top:16px}}
@media(max-width:820px) and (max-height:700px){.aw3{--ch:38svh}.awg{--fw:min(13vw,7.5svh)}}
"""
def frame(i,t,o,y,on=False):
    return f'<div class="fr{" on" if on else ""}"><i class="wire"></i><i class="nail"></i><div class="bx"><div class="mat">{badge(i,t,o,y)}</div></div></div>'
def aw3(pre,full=False):
    if full:
        slots='<div class="slots">'+''.join(f'<div class="fx" data-i="{i}">{frame(i,t,o,y).replace(f"b{i}",f"{pre}x{i}")}</div>' for i,(t,o,y) in enumerate(AWARDS))+'</div>'
        grid=''.join(f'<button class="gi{" on" if i==0 else ""}" type="button" data-i="{i}">{html.escape(t)}</button>' for i,(t,o,y) in enumerate(AWARDS))
        lamps='<div class="lamps">'+''.join(f'<img class="lmp" style="--k:{k}" src="/manuel-aragon/img/lamp.webp" alt="" width="900" height="371">' for k in (-1,0,1))+'</div>'
        return f'<div class="awx gwx full"><div class="gw"><img class="gwi" src="/manuel-aragon/img/wall-full.webp" alt="Award wall" width="1448" height="1086">{slots}{lamps}<button class="arr l" type="button" aria-label="Previous">{LA}</button><button class="arr r" type="button" aria-label="Next">{RA}</button><div class="aws">{grid}</div></div></div>'
    slots='<div class="slots">'+''.join(f'<div class="fx" data-i="{i}">{frame(i,t,o,y).replace(f"b{i}",f"{pre}x{i}")}</div>' for i,(t,o,y) in enumerate(AWARDS))+'</div>'
    grid=''.join(f'<button class="gi{" on" if i==0 else ""}" type="button" data-i="{i}">{html.escape(t)}</button>' for i,(t,o,y) in enumerate(AWARDS))
    return f'<div class="awx gwx"><div class="gw"><img class="gwi" src="/manuel-aragon/img/wall.webp" alt="Award wall" width="1600" height="900"><img class="gwi gwm" src="/manuel-aragon/img/wall-m.webp" alt="" width="1122" height="1402">{slots}<button class="arr l" type="button" aria-label="Previous">{LA}</button><button class="arr r" type="button" aria-label="Next">{RA}</button><div class="aws">{grid}</div></div></div>'
GW_CSS=r"""
.gwx{--gw:min(1100px,92vw,calc((100svh - 190px)*1.778))}.gw{position:relative;width:var(--gw);aspect-ratio:16/9;border-radius:14px;overflow:hidden;box-shadow:0 30px 50px -18px rgba(11,35,80,.35),0 0 0 1px rgba(60,30,10,.25)}
.gw .gwi{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.gw .gwm{display:none}
.gw .slots{position:absolute;inset:0;--sp:32.35%;--fwp:22%}
.gw .fx{position:absolute;top:21.5%;width:var(--fwp);aspect-ratio:5/6;--fw:calc(var(--gw)*.22);left:calc(50% - var(--fwp)/2 + var(--p,9)*var(--sp));transition:left .8s cubic-bezier(.5,.05,.25,1)}
.gw .fx{filter:brightness(.32) saturate(.7)}
.gw .fx.lit{filter:none;transition:left .8s cubic-bezier(.5,.05,.25,1),filter .6s ease}
.gw .fx:not(.lit){transition:left .8s cubic-bezier(.5,.05,.25,1),filter .3s ease}
.gw .fx.nt{transition:none}
.gw .fx .fr{transform-origin:50% -8%}
.gw .fx.swl .fr{animation:swl 1.5s ease-in-out}.gw .fx.swr .fr{animation:swr 1.5s ease-in-out}
@keyframes swl{0%{transform:rotate(0)}25%{transform:rotate(-3.2deg)}55%{transform:rotate(2.4deg)}75%{transform:rotate(-1.1deg)}90%{transform:rotate(.4deg)}100%{transform:rotate(0)}}
@keyframes swr{0%{transform:rotate(0)}25%{transform:rotate(3.2deg)}55%{transform:rotate(-2.4deg)}75%{transform:rotate(1.1deg)}90%{transform:rotate(-.4deg)}100%{transform:rotate(0)}}
.gw .fr{--fw:inherit;width:100%;cursor:pointer}
.gw .fx.c .fr{cursor:zoom-in}
.gw .wire,.gw .nail{display:none}
.gw .fr .bx,.afly .fr .bx,.gwx .awg .fr .bx{background:linear-gradient(135deg,#E9CF8E 0%,#B88A3C 30%,#7C5A22 55%,#C9A256 80%,#8E6A2C 100%);padding:7%;box-shadow:inset 1px 1px 0 rgba(255,255,255,.45),inset -1px -1px 0 rgba(0,0,0,.45),inset 0 0 0 3px rgba(0,0,0,.12),0 3px 4px rgba(0,0,0,.35),0 calc(var(--fw)*.12) calc(var(--fw)*.12) calc(var(--fw)*-.02) rgba(0,0,0,.55)}
.gw .fr:hover{transform:none}
.gw .arr{position:absolute;top:50%;margin-top:-22px;width:44px;height:44px;border-radius:var(--rad);border:0;cursor:pointer;display:grid;place-items:center;color:var(--navy);background:rgba(255,255,255,.92);box-shadow:0 8px 20px rgba(0,0,0,.25);z-index:3}
.gw .arr svg{width:20px;height:20px}.gw .arr{top:auto;margin-top:0;bottom:calc(5.2% + 60px)}.gw .arr.l{left:calc(50% - 50px)}.gw .arr.r{left:calc(50% + 6px)}
.gwx .rcap{margin-top:14px}
.gwx .awg{margin-top:14px}
.aws{position:absolute;left:8px;right:8px;bottom:calc(5.2% + 2px);z-index:3;display:flex;gap:6px;padding:0 50%;overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent);mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent);touch-action:pan-x}
.aws::-webkit-scrollbar{display:none}
.aws .gi{flex:none;scroll-snap-align:center;padding:10px 16px;border:1px solid rgba(255,255,255,.26);border-radius:6px;background:rgba(255,255,255,.13);-webkit-backdrop-filter:blur(14px) saturate(1.5);backdrop-filter:blur(14px) saturate(1.5);box-shadow:inset 0 1px 0 rgba(255,255,255,.22),0 6px 18px rgba(0,0,0,.18);font:600 13px/1.2 var(--sans);color:rgba(255,255,255,.88);white-space:nowrap;cursor:pointer;transition:background .3s,color .3s,border-color .3s}
.aws .gi:hover{background:rgba(255,255,255,.22);color:#fff}.aws .gi.on{background:rgba(255,255,255,.94);border-color:rgba(255,255,255,.94);color:var(--navy)}
@media(max-width:820px) and (orientation:portrait){
 .gwx{--gw:calc(100vw - 36px);--gh:min(calc(var(--gw)*1.4),calc(100svh - 120px))}.gw{aspect-ratio:auto;height:var(--gh)}.gw .gwm{object-position:50% 0}
 .aws .gi{padding:9px 13px;font-size:12.5px}
 .gw .gwi:not(.gwm){display:none}.gw .gwm{display:block}
 .gw .slots{--sp:100%;--fw:min(calc(var(--gw)*.54),calc((var(--gh) - var(--gw)*.25 - 118px)/1.2));--fwp:var(--fw)}.gw .fx{--fw:inherit;top:calc(var(--gw)*.25);width:var(--fw)}
 .gw .arr{width:40px;height:40px;bottom:calc(3.4% + 56px)}.aws{bottom:calc(3.4% + 2px)}.gw .arr.l{left:calc(50% - 45px)}.gw .arr.r{left:calc(50% + 5px)}
 .gwx .awg{--fw:min(10vw,6.5svh);grid-template-columns:repeat(8,var(--fw));gap:calc(var(--fw)*.22)}
}
@media(max-width:350px) and (orientation:portrait){.gwx{--gw:calc(100vw - 24px)}}
@media(max-width:820px) and (orientation:portrait) and (max-height:740px){.gwx{--gh:min(calc(var(--gw)*1.4),calc(100svh - 130px))}}
@media(max-height:500px){.gwx{--gw:min(92vw,calc((100svh - 150px)*1.778))}.gwx .rcap{margin-top:6px}}
#awards{padding:0!important}#awards>.wrap{max-width:none;padding:0;margin:0;height:100%}#awards .lib{height:100%}
.gwx.full{--iw:max(100vw,calc(100svh*1.3333));--ih:max(100svh,calc(100vw*.75));--ledge:calc(var(--ih)*.07);--top:92px;--bot:calc(var(--ledge) + 124px);
 --FW:min(330px,calc(var(--iw)*.2),calc((100svh - var(--top) - var(--bot))/1.5));--ft:calc(var(--top) + (100svh - var(--top) - var(--bot) - var(--FW)*1.5)/2 + var(--FW)*.3);height:100%;width:100%}
.gwx.full .gw{width:100%;height:100%;aspect-ratio:auto;border-radius:0;box-shadow:none}
.gwx.full .gwi{object-fit:cover;object-position:50% 100%}
.gwx.full .slots{--sp:calc(var(--iw)/3);--fwp:var(--FW)}
.gwx.full .fx{--fw:var(--FW);top:var(--ft);width:var(--FW)}
.gwx.full .lamps{position:absolute;inset:0;pointer-events:none;z-index:2}
.gwx.full .lmp{position:absolute;width:calc(var(--FW)*.82);height:auto;left:calc(50% - var(--FW)*.41 + var(--k)*var(--iw)/3);top:calc(var(--ft) - var(--FW)*.3)}
.gwx.full .arr{bottom:calc(var(--ledge) + 64px)}.gwx.full .aws{left:0;right:0;bottom:calc(var(--ledge) + 12px)}
@media(max-width:820px) and (orientation:portrait){.gwx.full{--top:84px;--FW:min(calc(100vw - 110px),calc(var(--iw)*.235),calc((100svh - var(--top) - var(--bot))/1.5))}.gwx.full .gw{height:100%}.gwx.full .gwi{display:block}.gwx.full .slots{--sp:calc(var(--iw)/3);--fwp:var(--FW)}.gwx.full .fx{top:var(--ft);width:var(--FW)}.gwx.full .arr{bottom:calc(var(--ledge) + 60px)}.gwx.full .aws{bottom:calc(var(--ledge) + 10px)}}
"""
WSL_CSS=r"""
.fr .wire{position:absolute;left:18%;right:18%;top:calc(var(--fw)*-.15);height:calc(var(--fw)*.15 + 4px);z-index:0;background:linear-gradient(to top left,transparent calc(50% - .8px),#7D838F calc(50% - .2px),#7D838F calc(50% + .2px),transparent calc(50% + .8px)) left/50% 100% no-repeat,linear-gradient(to top right,transparent calc(50% - .8px),#7D838F calc(50% - .2px),#7D838F calc(50% + .2px),transparent calc(50% + .8px)) right/50% 100% no-repeat}
.fr .nail{position:absolute;left:50%;top:calc(var(--fw)*-.15 - 4px);width:9px;height:9px;margin-left:-4.5px;border-radius:50%;z-index:1;background:radial-gradient(circle at 35% 35%,#fff,#B9BFC9 45%,#646B78);box-shadow:1px 2px 3px rgba(0,0,0,.3)}
.fr::before{display:none}
.awg .wire,.awg .nail,.afly .wire,.afly .nail{display:none}
.wsl{--H:clamp(220px,min(44svh,calc((100vw - 160px)/1.44)),520px);--F:calc(var(--H)*.78);--G:calc(var(--F)*.2);position:relative;display:flex;align-items:center;justify-content:center;gap:14px}
.wsl .vp{width:calc(var(--F)*1.44 + var(--G)*2);height:calc(var(--H) + 64px);overflow:hidden;position:relative;-webkit-mask-image:linear-gradient(90deg,transparent,#000 4%,#000 96%,transparent);mask-image:linear-gradient(90deg,transparent,#000 4%,#000 96%,transparent)}
.wsl .tr{display:flex;align-items:flex-end;gap:var(--G);height:100%;padding-bottom:36px;transition:transform .7s cubic-bezier(.2,.8,.2,1);will-change:transform;touch-action:pan-y}
.wsl .it{flex:none;transition:opacity .5s,filter .5s,transform .7s cubic-bezier(.2,.8,.2,1)}
.wsl .it .fr{--fw:var(--F)}
.wsl .it:not(.cur){opacity:.7;filter:saturate(.85);transform:scale(.94)}
.wsl .it.cur{cursor:zoom-in}
.wsl .fr.on{transform:none}
.wsl .arr{position:relative;flex:none;width:48px;height:48px;border-radius:var(--rad);border:0;cursor:pointer;display:grid;place-items:center;color:var(--navy);background:#fff;box-shadow:inset 0 0 0 1px var(--line),0 8px 20px rgba(11,35,80,.1);z-index:3}
.wsl .arr svg{width:20px;height:20px}
.afly{position:fixed;left:0;top:0;z-index:210;transform-origin:0 0;will-change:transform;pointer-events:none}
.afly .fr{transform:none!important}.afly .fr::before,.afly .lamp{display:none}
.afly .gl{position:absolute;inset:0;z-index:5;background:linear-gradient(105deg,transparent 35%,rgba(255,255,255,.7) 50%,transparent 65%);background-size:260% 100%;background-position:130% 0}
.afly.glint .gl{animation:glint 1.1s ease-out forwards}
.aov .ph{aspect-ratio:5/6;height:min(66svh,600px)}
@media(max-width:820px){.wsl{--H:min(36svh,calc((100vw - 96px)/1.44));gap:4px}.wsl .arr{width:38px;height:38px}.aov .ph{height:min(52svh,100vw)}}
@media(max-width:820px) and (max-height:700px){.wsl{--H:min(30svh,calc((100vw - 96px)/1.44))}}
"""
AW3_JS="<script>(()=>{const A="+json.dumps([[t,' · '.join(x for x in (o,y) if x),AWARD_URL.get(t,'')] for t,o,y in AWARDS])+r""";
const {whoosh,chime,slide,click,back}=SFX;
const ov=document.createElement('div');ov.className='bov aov';ov.innerHTML='<button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg></button><div class="ph"></div><div class="inf"></div>';document.body.appendChild(ov);
let fly=null,srcEl=null,pend=null,pt=null;
function fin(){clearTimeout(pt);if(!pend)return;const p=pend;pend=null;p.f.remove();p.e.style.visibility='';if(!fly)document.body.classList.remove('ov')}
function pop(el,i){if(fly)return;fin();srcEl=el;const r0=el.getBoundingClientRect();ov.querySelector('.inf').innerHTML=`<div class="lb"><h3>${A[i][0]}</h3><div style="margin-top:10px;font:500 15px Inter,sans-serif;color:#6B7A93">${A[i][1]}</div>${A[i][2]?`<a href="${A[i][2]}" target="_blank" rel="noopener" style="display:inline-flex;margin-top:16px;padding:10px 16px;border-radius:var(--rad);background:var(--navy);color:#fff;font:600 14px Inter,sans-serif;text-decoration:none">Read the feature</a>`:''}</div>`;
 fly=document.createElement('div');fly.className='afly';const cl=el.cloneNode(true);cl.style.setProperty('--fw',r0.width+'px');cl.querySelector('.bx').insertAdjacentHTML('beforeend','<i class="gl"></i>');fly.appendChild(cl);
 Object.assign(fly.style,{width:r0.width+'px',height:r0.height+'px',transform:`translate(${r0.left}px,${r0.top}px)`});document.body.appendChild(fly);el.style.visibility='hidden';
 document.body.classList.add('ov');ov.classList.add('on');whoosh();
 requestAnimationFrame(()=>requestAnimationFrame(()=>{const r1=ov.querySelector('.ph').getBoundingClientRect(),sc=r1.height/r0.height;fly.style.transition='transform .78s cubic-bezier(.2,.85,.25,1)';fly.style.transform=`translate(${r1.left+(r1.width-r0.width*sc)/2}px,${r1.top}px) scale(${sc})`;
  const f=fly;pt=setTimeout(()=>{if(fly!==f)return;ov.classList.add('ready');pt=setTimeout(()=>{if(fly!==f)return;f.classList.add('glint');chime()},420)},360)}))}
function unpop(){if(!fly)return;clearTimeout(pt);const f=fly,e0=srcEl,r0=e0.getBoundingClientRect();fly=null;ov.classList.remove('ready','on');f.classList.remove('glint');back();f.style.transition='transform .6s cubic-bezier(.4,0,.2,1)';f.style.transform=`translate(${r0.left}px,${r0.top}px) scale(1)`;
 pend={f,e:e0};pt=setTimeout(fin,620)}
ov.addEventListener('click',e=>{if(e.target===ov||e.target.closest('.x'))unpop()});addEventListener('keydown',e=>{if(e.key==='Escape')unpop()},true);
addEventListener('pageshow',e=>{if(e.persisted){document.querySelectorAll('.afly').forEach(x=>x.remove());fly=null;document.querySelectorAll('.wsl .fr,.gw .fr').forEach(x=>x.style.visibility='');ov.classList.remove('on','ready');document.body.classList.remove('ov')}});
document.querySelectorAll('.gwx').forEach(X=>{const fx=[...X.querySelectorAll('.fx')],gs=[...X.querySelectorAll('.gi')],cap=X.querySelector('.rcap .in'),N=fx.length;let i=0,prev={};
 const st=X.querySelector('.aws');let pu=0,stt;const cen=sm=>{const g=gs[i];if(!st||!g)return;pu=performance.now()+700;st.scrollTo({left:g.offsetLeft+g.offsetWidth/2-st.clientWidth/2,behavior:sm?'smooth':'auto'})};
 let lt=null;const rel=k=>{let p=((k-i)%N+N)%N;if(p>N/2)p-=N;return p};
 const place=(d=0)=>{fx.forEach((e,k)=>{const p=rel(k),o=prev[k];e.classList.toggle('c',p===0);
   const jump=o!==undefined&&Math.abs(p-o)>2;if(jump){e.classList.add('nt')}
   e.style.setProperty('--p',Math.max(-3,Math.min(3,p)));if(jump){e.offsetWidth;e.classList.remove('nt')}
   if(d)e.classList.remove('lit');e.classList.remove('swl','swr');if(d&&Math.abs(p)<=2){e.offsetWidth;e.classList.add(d>0?'swl':'swr')}prev[k]=p});clearTimeout(lt);lt=setTimeout(()=>{fx.forEach((e,k)=>e.classList.toggle('lit',Math.abs(rel(k))<=1));if(d)click()},d?820:0);
  gs.forEach((g,k)=>g.classList.toggle('on',k===i));cen(true);
  if(cap){cap.classList.add('sw');setTimeout(()=>{cap.querySelector('h3').textContent=A[i][0];cap.querySelector('.s').textContent=A[i][1];cap.querySelector('.l').innerHTML='';cap.classList.remove('sw')},260)}};
 const go=d=>{if(fly)return;if(d>0&&i===N-1&&window.__secGo&&X.closest('#awards')){window.__secGo(1);return}i=(i+d+N)%N;slide();place(d)},to=k=>{if(k===i||fly)return;const d=rel(k);i=k;slide();place(d>0?1:-1)};
 X.querySelector('.arr.r').onclick=()=>go(1);X.querySelector('.arr.l').onclick=()=>go(-1);
 fx.forEach((e,k)=>e.onclick=()=>{const p=rel(k);if(p===0)pop(e.querySelector('.fr'),k);else to(k)});
 gs.forEach((g,k)=>g.onclick=()=>to(k));
 if(st){st.addEventListener('scroll',()=>{clearTimeout(stt);stt=setTimeout(()=>{if(performance.now()<pu)return;const c=st.scrollLeft+st.clientWidth/2;let b=0,bd=1e9;gs.forEach((g,k)=>{const d=Math.abs(g.offsetLeft+g.offsetWidth/2-c);if(d<bd){bd=d;b=k}});if(b!==i)to(b);else cen(true)},140)},{passive:true});requestAnimationFrame(()=>cen(false));addEventListener('resize',()=>cen(false))}
 const gw=X.querySelector('.gw');let sx=null,sy=0;gw.addEventListener('touchstart',e=>{if(e.target.closest('.aws')){sx=null;return}sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});gw.addEventListener('touchend',e=>{if(sx===null)return;const d=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;sx=null;if(Math.abs(d)>45&&Math.abs(d)>Math.abs(dy)*2){e.stopPropagation();go(d<0?1:-1)}});
 X.go=go;place()})})()</script>"""
WALL_JS="<script>(()=>{const A="+json.dumps([[t,' · '.join(x for x in (o,y) if x)] for t,o,y in AWARDS])+r""";
document.querySelectorAll('.wallw').forEach(w=>{const cap=w.parentElement.querySelector('.rcap .in'),fr=[...w.querySelectorAll('.fr')];
 const pick=i=>{fr.forEach((x,k)=>x.classList.toggle('on',k===i));w.dataset.i=i;cap.classList.add('sw');setTimeout(()=>{cap.querySelector('h3').textContent=A[i][0];cap.querySelector('.s').textContent=A[i][1];cap.querySelector('.l').innerHTML='';cap.classList.remove('sw')},200)};
 fr.forEach((x,k)=>x.onclick=()=>pick(k));w.pick=pick;pick(0)})})()</script>"""
RACK_CSS+=CRATE_CSS
RACK_CSS+=r'''
#magazines{background:linear-gradient(180deg,rgba(28,10,2,.30),rgba(28,10,2,.52)),radial-gradient(ellipse 120% 90% at 50% 45%,transparent 45%,rgba(10,3,0,.55) 100%),#2A1206 url(/manuel-aragon/img/desk.webp) center/cover no-repeat}
body[data-sec=magazines] .hint{color:#EBD9BE}body[data-sec=magazines] .hint i{background:rgba(255,235,205,.25)}body[data-sec=magazines] .hint i::after{background:#F2D7A8}
.shv{--mh:clamp(118px,min(21svh,15vw),205px);width:100%;max-width:1120px;margin:0 auto}
.shv .wall{--pd:0px;position:relative;width:100%;padding:0}
.shv .srow{position:relative;overflow:hidden;padding-top:clamp(10px,2svh,22px);touch-action:pan-y}
.shv .srow::before{content:"";position:absolute;left:8%;right:8%;top:0;height:60%;background:radial-gradient(50% 60% at 50% 0,rgba(255,190,110,.32),transparent 75%);pointer-events:none}
.shv .trk{position:relative;display:flex;align-items:flex-end;gap:clamp(12px,1.8vw,24px);height:var(--mh);padding:0 6px;transition:transform .7s cubic-bezier(.2,.8,.2,1);will-change:transform}
.shv .mz{position:relative;flex:none;height:100%;aspect-ratio:3/4;cursor:pointer;transform-origin:50% 100%;transition:transform .35s cubic-bezier(.2,.8,.2,1)}
.shv .mz .mcov{height:100%;width:100%;box-shadow:0 1px 1px rgba(0,0,0,.3),6px 10px 16px rgba(0,0,0,.45)}
.shv .mz:hover{transform:translateY(-10px) rotate(-1.2deg)}
.shv .shp{position:relative;z-index:2;height:clamp(12px,1.7svh,18px);margin-left:calc(-1*var(--pd));width:calc(100% + 2*var(--pd));background:linear-gradient(180deg,#D29A62 0,#B07A47 30%,#8A5A30 70%,#6A4222);box-shadow:0 12px 20px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,228,185,.55)}
.shv .shp i{position:absolute;left:0;right:0;top:100%;height:clamp(10px,1.6svh,16px);background:linear-gradient(180deg,rgba(0,0,0,.35),transparent)}
.shv .srow+.shp+.srow{margin-top:clamp(6px,1svh,10px)}
.shv .cnav{margin-top:clamp(14px,2.4svh,24px);justify-content:center}
.shv .arr:disabled{opacity:.35;cursor:default}
@media(max-width:820px){.shv{--mh:clamp(120px,24svh,190px)}}
'''
RACK_CSS+=r"""
.crw .cnav{align-items:center}
.crw .key{height:46px;padding:0 16px 0 5px;border-radius:var(--rad);border:0;display:inline-flex;align-items:center;gap:9px;background:var(--navy,#0B2350);color:#fff;font:600 14px var(--sans);cursor:pointer;box-shadow:0 10px 22px rgba(11,35,80,.25);transition:transform .15s}
.crw .key:active{transform:scale(.96)}
.crw .key .kic{width:36px;height:36px;border-radius:5px;background:linear-gradient(150deg,#F3DC9B,#C99A45);display:grid;place-items:center;color:#0B2350}
.crw .key svg{width:16px;height:16px;transition:transform .45s cubic-bezier(.3,1.5,.5,1);animation:kw 4.5s ease-in-out 2s infinite}
.crw .key.turn svg{transform:rotate(90deg);animation:none}
@keyframes kw{0%,86%,100%{transform:rotate(0)}90%{transform:rotate(28deg)}94%{transform:rotate(-12deg)}}
.mgv{position:fixed;inset:0;z-index:190;background:#F5F6F9;overflow-y:auto;overscroll-behavior:contain;opacity:0;visibility:hidden;transform:scale(1.02);transition:opacity .35s ease,transform .45s cubic-bezier(.2,.8,.2,1),visibility 0s .45s;-webkit-overflow-scrolling:touch}
.mgv.on{opacity:1;visibility:visible;transform:none;transition:opacity .35s ease,transform .45s cubic-bezier(.2,.8,.2,1)}
.mgvh{position:sticky;top:0;z-index:3;background:rgba(255,255,255,.86);-webkit-backdrop-filter:blur(16px) saturate(1.4);backdrop-filter:blur(16px) saturate(1.4);box-shadow:0 1px 0 #E6E9F0,0 8px 24px -18px rgba(11,35,80,.35)}
.mgvh .in,.mgvb{max-width:1160px;margin:0 auto;padding-left:24px;padding-right:24px}
.mgvh .in{padding-top:16px;padding-bottom:12px}
.mgvt{display:flex;align-items:center;gap:14px}
.mgvt .tt{flex:1;min-width:0}
.mgvt b{display:block;font:800 26px/1.1 var(--sans);letter-spacing:-.02em;color:var(--navy)}
.mgvt .tt span{display:block;font:500 13px var(--sans);color:var(--mut);margin-top:3px}
.mgs{display:flex;align-items:center;gap:9px;width:300px;height:44px;padding:0 14px;border-radius:var(--rad);background:#F2F4F8;box-shadow:inset 0 0 0 1px #E1E5EC;color:#8A94A6;transition:box-shadow .2s,background .2s}
.mgs:focus-within{background:#fff;box-shadow:inset 0 0 0 1.5px var(--navy),0 0 0 4px rgba(11,35,80,.08)}
.mgs svg{width:17px;height:17px;flex:none}
.mgs input{flex:1;min-width:0;border:0;background:none;outline:none;font:500 15px var(--sans);color:var(--navy);-webkit-appearance:none;appearance:none}
.mgs input::-webkit-search-cancel-button{-webkit-appearance:none}
.mgx{width:44px;height:44px;flex:none;border-radius:var(--rad);border:0;box-shadow:inset 0 0 0 1px #E1E5EC;background:#fff;color:var(--navy);display:grid;place-items:center;cursor:pointer}.mgx svg{width:18px;height:18px}
.mgvc{display:flex;gap:6px;margin-top:14px;overflow-x:auto;scrollbar-width:none;padding:2px 1px}.mgvc::-webkit-scrollbar{display:none}
.mgvc button{flex:none;height:36px;padding:0 13px;border-radius:var(--rad);border:0;box-shadow:inset 0 0 0 1px #E1E5EC;background:#fff;font:600 13.5px var(--sans);color:#344054;cursor:pointer;white-space:nowrap;transition:background .2s,color .2s,box-shadow .2s}
.mgvc button i{font-style:normal;color:#98A2B3;margin-left:4px;font-weight:600}
.mgvc button:hover{box-shadow:inset 0 0 0 1px #C9D0DC}
.mgvc button.on{background:var(--navy);box-shadow:none;color:#fff}.mgvc button.on i{color:#E9C77A}
.mgvb{padding-top:6px;padding-bottom:80px}
.mgvb section{padding-top:34px;scroll-margin-top:140px}
.mgsh{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding-bottom:12px;margin-bottom:20px;border-bottom:1px solid #E4E8EF}
.mgsh h4{margin:0;font:800 20px/1.2 var(--sans);letter-spacing:-.015em;color:var(--navy)}
.mgsh span{font:600 13px var(--sans);color:#9A7531}
.mgg{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:28px 20px}
.mgc{all:unset;display:block;min-width:0;cursor:zoom-in;text-align:left;-webkit-tap-highlight-color:transparent}
.mgv.on .mgc{animation:mgin .5s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d,0ms)}
@keyframes mgin{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.mgi{display:block;position:relative;aspect-ratio:3/4;border-radius:2px 4px 4px 2px;overflow:hidden;background:#E9ECF2;box-shadow:0 1px 2px rgba(11,35,80,.08),0 12px 24px -10px rgba(11,35,80,.3);transition:transform .3s cubic-bezier(.2,.8,.2,1),box-shadow .3s}
.mgi::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.2),rgba(255,255,255,.12) 3%,transparent 7%),linear-gradient(118deg,rgba(255,255,255,.18),transparent 40%);pointer-events:none}
.mgi img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 0}
.mgc:hover .mgi{transform:translateY(-4px);box-shadow:0 1px 2px rgba(11,35,80,.08),0 22px 32px -12px rgba(11,35,80,.38)}
.mgc:focus-visible .mgi{outline:2px solid var(--navy);outline-offset:3px}
.mgc.hit .mgi{box-shadow:0 0 0 3px #D9B866,0 18px 30px -10px rgba(11,35,80,.34)}
.mgc b,.mgc small{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mgc b{margin-top:11px;font:700 14px/1.3 var(--sans);color:var(--navy)}
.mgc small{margin-top:2px;font:500 12px/1.35 var(--sans);color:var(--mut)}
.mge{display:none;text-align:center;padding:60px 0;font:500 15px var(--sans);color:var(--mut)}.mgv.none .mge{display:block}
@media(max-width:820px){.mgvh .in,.mgvb{padding-left:16px;padding-right:16px}.mgvh .in{padding-top:12px;padding-bottom:10px}.mgvt{flex-wrap:wrap;gap:10px}.mgvt b{font-size:22px}.mgs{order:3;width:100%;height:42px}.mgx{width:40px;height:40px}.mgvc{margin-top:10px}.mgvb section{padding-top:26px}.mgsh{margin-bottom:14px}.mgsh h4{font-size:17px}.mgg{grid-template-columns:repeat(3,1fr);gap:20px 10px}.mgc b{font-size:12.5px;margin-top:8px}.mgc small{font-size:11px}.crw .key{height:38px;font-size:13px;padding:0 13px 0 4px}.crw .key .kic{width:30px;height:30px;border-radius:6px}}
"""
NEWS=[("The Los Angeles Tribune","June 2026","The Boy on the Front Page","https://thelosangelestribune.com/2026/06/23/the-boy-on-the-front-page/"),
 ("ACCESS Newswire","November 2026","Business Elite 40 Under 40 honoree Manuel Aragon expands his tax and accounting services","https://www.pr-inside.com/business-elite-40-under-40-honoree-manuel-aragon-expands-tax-and-accounting-r5241142.htm"),
 ("Under30CEO","January 2025","What taxpayers should know about the evolving landscape of compliance","https://www.under30ceo.com/what-taxpayers-should-know-about-the-evolving-landscape-of-compliance-manuel-aragon-highlights-key-takeaways/"),
 ("Benzinga","November 2024","Aragon Tax Return Services redefines the industry with transparent, personalized support","https://benzinga.com/partner/general/24/11/42194232/aragon-tax-return-services-redefines-the-industry-with-transparent-personalized-support")]
ALSO=["USA Today","MSN","Investing.com","LuxeStavia","The Influential Today"]
NEWS_CSS=r"""
.np-list{display:grid;grid-template-columns:1fr 1fr;border-top:3px double #1A1915;border-bottom:3px double #1A1915}
.np-list .st{padding:2.4cqw 2.6cqw}
.np-list .st:nth-child(odd){border-right:1px solid #1A1915}
.np-list .st:nth-child(n+3){border-top:1px solid #1A1915}
.np-list h4{margin:.8cqw 0 1cqw;font:700 2.9cqw/1.12 'Playfair Display',Georgia,serif;color:#14130F}
.np-list .d{font:500 1.2cqw var(--sans);color:#6C685D}
.np-list .st:first-child h4{font-size:3.4cqw}
@container (max-width:600px){.np-list{grid-template-columns:1fr}.np-list .st{padding:3.6cqw 1cqw}.np-list .st:nth-child(odd){border-right:0}.np-list .st+.st{border-top:1px solid #1A1915}.np-list h4,.np-list .st:first-child h4{font-size:5.4cqw;margin:1.2cqw 0}.np-list .d{font-size:2.8cqw}}

.paper{container-type:inline-size;width:min(1000px,92vw,120svh);position:relative;background:#FBF8F1;color:#1A1915;padding:2.6cqw 3cqw 2.2cqw;border-radius:2px;transform:rotate(-.6deg);
 box-shadow:0 1px 1px rgba(0,0,0,.06),0 24px 50px -10px rgba(11,35,80,.28),0 6px 14px rgba(11,35,80,.08);text-align:left}
.paper::before{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,transparent 49.6%,rgba(0,0,0,.05) 50%,rgba(255,255,255,.5) 50.4%,transparent 51.5%),linear-gradient(180deg,rgba(120,100,60,0),rgba(120,100,60,.05))}
.paper>*{position:relative;z-index:1}
.paper::before{z-index:2;mix-blend-mode:multiply}
.np-top{display:flex;justify-content:space-between;align-items:center;font:600 1.05cqw var(--sans);letter-spacing:.14em;text-transform:uppercase;color:#55524A;padding-bottom:.8cqw}
.np-mast{text-align:center;font:700 6.4cqw/1 'Playfair Display',Georgia,serif;letter-spacing:-.01em;padding:.4cqw 0 1cqw;border-top:3px double #1A1915;border-bottom:1px solid #1A1915}
.np-sub{display:flex;justify-content:center;gap:2cqw;font:600 1.05cqw var(--sans);letter-spacing:.16em;text-transform:uppercase;color:#55524A;padding:.7cqw 0;border-bottom:3px double #1A1915;margin-bottom:1.8cqw}
.np-grid{display:grid;grid-template-columns:1.75fr 1fr;gap:2.4cqw}
.np a{color:inherit;text-decoration:none;display:block}
.np a:hover h3,.np a:hover h4{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
.np .src{font:700 1.05cqw var(--sans);letter-spacing:.16em;text-transform:uppercase;color:#8B6A2B}
.lead h3{margin:.5cqw 0 1.2cqw;font:700 4.4cqw/1.02 'Playfair Display',Georgia,serif;letter-spacing:-.015em;color:#14130F}
.lead .body{display:grid;grid-template-columns:1fr 1fr 1fr;gap:1.4cqw}
.lead figure{margin:0;grid-column:span 2;aspect-ratio:16/10;overflow:hidden;background:#ddd}
.lead figure img{width:100%;height:100%;object-fit:cover;object-position:50% 25%;filter:grayscale(.85) contrast(1.05) sepia(.12)}
.lines{background:repeating-linear-gradient(180deg,#CFC9BC 0 .42cqw,transparent .42cqw 1.25cqw);border-radius:1px}
.lead .lines{min-height:100%}
.np .more{display:inline-flex;align-items:center;gap:.4cqw;margin-top:1cqw;font:700 1.15cqw var(--sans);color:#14130F}
.np .more svg{width:1.3cqw;height:1.3cqw}
.side{border-left:1px solid #1A1915;padding-left:2.2cqw;display:flex;flex-direction:column;gap:1.4cqw}
.side a+a{border-top:1px solid #C9C2B2;padding-top:1.4cqw}
.side h4{margin:.4cqw 0 .5cqw;font:700 2cqw/1.15 'Playfair Display',Georgia,serif;color:#14130F}
.side .d{font:500 1.05cqw var(--sans);color:#6C685D}
.side .lines{height:2.5cqw;margin-top:.8cqw}
.np-also{margin-top:1.8cqw;padding-top:1cqw;border-top:3px double #1A1915;display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:.6cqw 2.2cqw}
.np-also span{font:600 1.05cqw var(--sans);letter-spacing:.16em;text-transform:uppercase;color:#6C685D}
.np-also b{font:700 1.7cqw 'Playfair Display',Georgia,serif;color:#14130F}
@container (max-width:600px){
 .paper{padding:4cqw 4.5cqw}
 .np-top{font-size:2.4cqw}.np-mast{font-size:11cqw}.np-sub{font-size:2.3cqw;margin-bottom:3cqw}
 .np-grid{grid-template-columns:1fr;gap:3cqw}
 .np .src{font-size:2.5cqw}
 .lead h3{font-size:7.4cqw;margin:1cqw 0 2cqw}
 .lead .body{grid-template-columns:1.6fr 1fr;gap:3cqw}.lead figure{grid-column:span 1}.lead .lines{background-size:100% 3cqw;background-image:repeating-linear-gradient(180deg,#CFC9BC 0 1cqw,transparent 1cqw 3cqw)}
 .np .more{font-size:2.7cqw;margin-top:2cqw}.np .more svg{width:3cqw;height:3cqw}
 .side{border-left:0;border-top:1px solid #1A1915;padding:2.5cqw 0 0;gap:2.4cqw}.side a+a{padding-top:2.4cqw}.side h4{font-size:4.2cqw}.side .d{font-size:2.5cqw}.side .lines,.side .more{display:none}
 .np-also{margin-top:3cqw;padding-top:2cqw;gap:1cqw 3cqw}.np-also span{font-size:2.3cqw}.np-also b{font-size:3.6cqw}}
@media(max-width:820px){.paper{width:94vw;transform:none}}
"""
def news():
    it=''.join(f'<a class="st" href="{n[3]}" target="_blank" rel="noopener"><div class="src">{e(n[0])}</div><h4>{e(n[2])}</h4><div class="d">{e(n[1])}</div><span class="more">Read the story{EXT}</span></a>' for n in NEWS)
    return f'<div class="paper np"><div class="np-list">{it}</div></div>'
SHELF_CSS=LIB_CSS[LIB_CSS.index(".lib{"):]
HOME_CSS=r"""
html,body{height:100%;overflow:hidden;overscroll-behavior:none}
header{position:fixed;left:0;right:0;background:transparent;border:0;-webkit-backdrop-filter:none;backdrop-filter:none}
#track{position:relative;height:100vh;height:100svh;touch-action:none}
.scr{position:absolute;inset:0;opacity:0;visibility:hidden;transition:opacity .2s ease,visibility 0s .2s;display:flex;align-items:center;padding:84px 0 56px;overflow:hidden}
.scr.on{opacity:1;visibility:visible;transition:opacity .45s ease .12s,visibility 0s}
.scr>.wrap{width:100%}
.g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:56px;align-items:center}
.ttl{margin:14px 0 0;font:800 clamp(34px,4.4vw,58px)/1.04 var(--sans);letter-spacing:-.035em;color:var(--navy);max-width:13ch}
.meta{margin-top:14px;font:500 16px var(--sans);color:var(--mut)}
.acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.pb{display:inline-flex;align-items:center;gap:10px;height:48px;padding:0 22px;border-radius:var(--rad);font:600 15px var(--sans);color:#fff;background:var(--navy);transition:background .2s}
.pb:hover{background:#173E86}
.pb svg{width:17px;height:17px}
.pb.alt{color:var(--navy);background:#fff;box-shadow:inset 0 0 0 1px var(--line)}
.panel{height:min(66svh,580px);border-radius:var(--rad2);background:#E9EEF5;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}
/* entrance motion for every screen */
.scr .rv{opacity:0;transform:translateY(18px);transition:opacity .6s ease,transform .8s cubic-bezier(.2,.8,.2,1)}
.scr.on .rv{opacity:1;transform:none}
.scr.on .rv:nth-child(2){transition-delay:.08s}.scr.on .rv:nth-child(3){transition-delay:.16s}.scr.on .rv:nth-child(4){transition-delay:.24s}
.scr .panel>*{transition:transform .9s cubic-bezier(.2,.8,.2,1),opacity .7s ease}
.scr:not(.on) .panel>*{opacity:0}
/* fanned groups */
.fan{position:relative;width:100%;height:100%}
.fan>*{position:absolute;left:50%;top:50%}
.fan.books .book{--bw:min(190px,calc(min(66svh,580px)*.36))}
.fan.books .b1{transform:translate(-128%,-46%) rotate(-6deg)}
.fan.books .b3{transform:translate(28%,-46%) rotate(6deg)}
.scr:not(.on) .fan.books .b3{transform:translate(-40%,-40%) rotate(0)}
.fan.books .b2{transform:translate(-50%,-52%);z-index:2}
.scr:not(.on) .fan.books .b1{transform:translate(-60%,-40%) rotate(0)}
.scr:not(.on) .fan.books .b2{transform:translate(-50%,-40%) rotate(0)}
.fan.mags .mag{--mw:min(230px,calc(min(66svh,580px)*.4))}
.fan.mags .m1{transform:translate(-112%,-46%) rotate(-7deg)}
.fan.mags .m2{transform:translate(-50%,-52%);z-index:2}
.fan.mags .m3{transform:translate(12%,-46%) rotate(7deg)}
.scr:not(.on) .fan.mags>*{transform:translate(-50%,-44%)}
.fan.clips .clip{--cw:min(250px,calc(min(66svh,580px)*.44))}
.fan.clips .c1{transform:translate(-72%,-70%) rotate(-4deg)}
.fan.clips .c2{transform:translate(-28%,-30%) rotate(2deg);z-index:2}
.scr:not(.on) .fan.clips>*{transform:translate(-50%,-50%)}
.medals{display:flex;align-items:flex-start;justify-content:center;gap:4%;width:100%;height:100%;padding:0 8%;position:relative}
.medals::before{content:"";position:absolute;left:8%;right:8%;top:0;height:6px;border-radius:0 0 3px 3px;background:linear-gradient(180deg,#F6E3A8,#B8892E 60%,#8C6526)}
.medals img{height:72%;width:auto;filter:drop-shadow(0 14px 14px rgba(11,35,80,.18));transform-origin:50% 0;animation:swing 5s ease-in-out infinite}
.medals img:nth-child(2){height:84%;animation-delay:-1.6s}.medals img:nth-child(3){animation-delay:-3.2s}
.scr:not(.on) .medals img{transform:translateY(-30px)}
/* hero */
.hero .g{grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr)}
.hero h1{margin:0;font:800 clamp(52px,7.4vw,110px)/.95 var(--sans);letter-spacing:-.045em;color:var(--navy)}
.hero h1 span{display:block;overflow:hidden;padding-bottom:.1em;margin-bottom:-.1em}
.hero h1 span i{display:block;font-style:normal;transform:translateY(105%);transition:transform 1s cubic-bezier(.2,.8,.2,1)}
.hero.on h1 span i{transform:none}.hero.on h1 span+span i{transition-delay:.1s}
.hero .role{margin-top:22px;font:500 18px/1.5 var(--sans);color:var(--mut);max-width:30ch}
.stats{display:flex;gap:34px;margin-top:30px}
.stats b{display:block;font:800 34px/1 var(--sans);letter-spacing:-.03em;color:var(--navy)}
.stats span{display:block;margin-top:6px;font:500 13px var(--sans);color:var(--mut)}
.halo{position:relative;height:min(76svh,660px);aspect-ratio:1/1;justify-self:center}
.halo.seat{aspect-ratio:1000/1271;height:min(74svh,680px)}
.halo .me2{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;opacity:0;transform:translateY(24px);transition:transform 1.1s cubic-bezier(.2,.8,.2,1) .1s,opacity .9s .1s}
.hero.on .halo .me2{opacity:1;transform:none}
.halo.seat .chip.c1{left:-22%;top:46%;right:auto;bottom:auto}.halo.seat .chip.c2{right:-26%;top:22%;left:auto;bottom:auto}.halo.seat .chip.c3{right:-24%;top:62%;left:auto;bottom:auto}
.halo .disc{position:absolute;left:10%;right:10%;bottom:4%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 50% 35%,#1E4FA3,#0B2350 70%);transform:scale(.6);opacity:0;transition:transform 1.1s cubic-bezier(.2,.8,.2,1),opacity .8s}
.halo .ring{position:absolute;left:2%;right:2%;bottom:-2%;aspect-ratio:1;border-radius:50%;border:1.5px dashed rgba(11,35,80,.18);animation:spin 60s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.halo .me{position:absolute;left:0;right:0;bottom:4%;margin:auto;width:88%;height:auto;transform:translateY(30px);opacity:0;transition:transform 1.1s cubic-bezier(.2,.8,.2,1) .15s,opacity .9s .15s;-webkit-mask-image:radial-gradient(45.4% 45.4% at 50% 54.5%,#000 99.4%,transparent 100%),linear-gradient(#000 54.5%,transparent 54.5%);mask-image:radial-gradient(45.4% 45.4% at 50% 54.5%,#000 99.4%,transparent 100%),linear-gradient(#000 54.5%,transparent 54.5%)}
.hero.on .halo .disc{transform:none;opacity:1}.hero.on .halo .me{transform:none;opacity:1}
.chip{position:absolute;display:flex;align-items:center;gap:10px;padding:8px 14px 8px 8px;border-radius:14px;background:rgba(255,255,255,.92);box-shadow:0 12px 30px rgba(11,35,80,.14);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);font:600 13px/1.25 var(--sans);color:var(--navy);opacity:0;transform:translateY(12px) scale(.96);transition:opacity .6s,transform .8s cubic-bezier(.2,.8,.2,1)}
.chip img{width:36px;height:36px;object-fit:cover;border-radius:6px;background:#EEF2F8}
.chip img.bk{width:26px;height:38px;border-radius:6px;object-fit:cover;box-shadow:0 2px 6px rgba(11,35,80,.25)}
.chip img.md{object-fit:contain;object-position:50% 100%;padding:2px}
.chip small{display:block;font:500 11.5px var(--sans);color:var(--mut)}
.hero.on .chip{opacity:1;transform:none;animation:float 6s ease-in-out infinite}
.chip.c1{left:-10%;top:58%;transition-delay:.6s}.chip.c2{right:-8%;top:32%;transition-delay:.75s;animation-delay:-2s!important}.chip.c3{right:-4%;bottom:14%;transition-delay:.9s;animation-delay:-4s!important}
@keyframes float{0%,100%{translate:0 0}50%{translate:0 -8px}}
.marq{position:absolute;left:0;right:0;bottom:62px;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent);mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent);opacity:0;transition:opacity 1s .8s}
.hero.on .marq{opacity:1}
.marq div{display:flex;gap:44px;width:max-content;animation:mq 40s linear infinite;font:600 13px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:rgba(11,35,80,.4)}
.marq span::after{content:"✦";margin-left:44px;color:var(--amber)}
@keyframes mq{to{transform:translateX(-50%)}}
.hint{position:fixed;left:50%;transform:translateX(-50%);bottom:16px;z-index:9;font:600 10.5px var(--sans);letter-spacing:.2em;padding-left:.2em;text-transform:uppercase;color:var(--mut);display:flex;flex-direction:column;align-items:center;gap:8px}
.hint{transition:opacity .3s}@media(max-width:820px){body[data-sec=awards] .hint{opacity:0}}
.hint i{width:1.5px;height:22px;background:rgba(11,35,80,.18);position:relative;overflow:hidden}
.hint i::after{content:"";position:absolute;left:0;right:0;top:-40%;height:40%;background:var(--navy);animation:hint 1.6s ease-in-out infinite}
@keyframes hint{to{top:100%}}
.dots{display:none}
.secs{display:flex;gap:4px;padding:0}.hp nav.secs{position:absolute}
.secs a{position:relative;z-index:1;padding:12px 18px;background:none!important;border-radius:var(--rad);font:600 13.5px var(--sans);color:var(--mut);transition:color .35s}
.secs a.on{color:#fff}
.secs .ind{position:absolute;z-index:0;top:0;bottom:0;left:0;width:0;border-radius:7px;background:var(--navy);transition:transform .5s cubic-bezier(.6,0,.2,1),width .5s cubic-bezier(.6,0,.2,1)}
@media(min-width:821px) and (max-width:1100px){.halo.seat .chip.c2,.halo.seat .chip.c3{right:-6%!important}.halo.seat .chip.c1{left:-12%!important}.g{gap:36px}.halo{height:auto;width:min(100%,66svh)}.chip.c1{left:-4%}.chip.c2,.chip.c3{right:-2%}}
@media(max-width:820px){
 .scr{padding:78px 0 44px}#awards{padding-bottom:8px}
 .g,.hero .g{grid-template-columns:1fr;gap:18px;text-align:center}
 .panel{height:42svh;order:-1;border-radius:var(--rad2)}
 .fan.books .book{--bw:min(27vw,calc(42svh*.36))}.fan.mags .mag{--mw:calc(42svh*.37)}.fan.clips .clip{--cw:min(64vw,calc(42svh*.6))}
 .ttl{font-size:28px;margin:6px auto 0}.meta{font-size:14px;margin-top:6px}.acts{justify-content:center;margin-top:16px}.pb{height:44px;padding:0 18px;font-size:14px}
 .halo{height:min(48svh,88vw);order:-1}.halo.seat{height:min(46svh,100vw)}.halo.seat .chip.c1{left:-8%;top:56%}.halo.seat .chip.c2{right:-10%;top:13%}.chip{font-size:11.5px;padding:6px 10px 6px 6px;gap:8px}.chip img{width:28px;height:28px}.chip small{display:none}
 .chip.c1{left:-2%;top:64%}.chip.c2{right:-3%;top:40%}.chip.c3{display:none}.chip img.bk{width:22px;height:33px}.chip{border-radius:11px}.chip img,.chip img.bk{border-radius:5px}
 .hero h1{font-size:44px}.hero .role{font-size:14.5px;margin:12px auto 0}.stats{justify-content:center;gap:26px;margin-top:18px}.stats b{font-size:26px}
 .marq{display:none}
 .hint{right:auto;left:50%;transform:translateX(-50%);bottom:12px}
.hp nav.secs{position:relative!important;padding:0!important}.secs .ind{border-radius:6px}.hp nav.secs a{padding:9px 13px;font-size:13px}}
@media(max-width:400px){.hp nav.secs a{padding:9px 9px;font-size:12.5px}}@media(max-width:820px){.hp nav.secs{gap:0}header .hp nav.secs a{padding:9px 8px;font-size:12.5px;letter-spacing:-.005em}}@media(max-width:400px){header .hp nav.secs a{padding:9px 5.5px;font-size:12.5px}}@media(max-width:375px){header .hp nav.secs a{padding:9px 4px;font-size:12px;letter-spacing:-.01em}}@media(max-width:345px){header .hp nav.secs a{padding:8px 3px;font-size:11px}}@media(max-width:360px){.hp nav.secs a{padding:9px 7px;font-size:12px}}@media(max-width:330px){.hp nav.secs a{padding:9px 5px;font-size:11.5px}}

@media(max-width:820px) and (max-height:700px){.panel{height:34svh}.halo{height:min(37svh,80vw)}.fan.books .book{--bw:min(27vw,calc(34svh*.36))}.fan.mags .mag{--mw:calc(34svh*.37)}.fan.clips .clip{--cw:min(64vw,calc(34svh*.6))}.hero h1{font-size:36px}.hero .role{font-size:13.5px;margin-top:8px}.ttl{font-size:24px}.stats{margin-top:12px;gap:22px}.stats b{font-size:22px}.stats span{font-size:12px;margin-top:3px}.hint{display:none}}
@media(max-height:560px) and (orientation:landscape){.scr{overflow-y:auto;align-items:flex-start;padding:70px 0 30px;touch-action:pan-y}.g,.hero .g{grid-template-columns:1fr 1fr;gap:28px;text-align:left}.panel,.halo{height:70svh;order:0}.acts,.stats{justify-content:flex-start}.hint,.marq{display:none}
 .fan.books .book{--bw:calc(70svh*.3)}.fan.mags .mag{--mw:calc(70svh*.37)}.fan.clips .clip{--cw:calc(70svh*.6)}.hero h1{font-size:40px}}
@media (prefers-reduced-motion:reduce){.chip,.ring,.marq div,.medals img{animation:none!important}}
.halo .me2{z-index:1}
.belt{position:absolute;left:50%;top:50%;width:150%;height:40%;transform:translate(-50%,-50%);perspective:1500px;perspective-origin:50% 0%;pointer-events:none;z-index:0;
 --bw:min(980px,calc(var(--hw,600px)*1.5));--N:72;--sw:calc(var(--bw)*3.1416/var(--N) + 2px);--bh:clamp(40px,6.8svh,64px);
 -webkit-mask-image:linear-gradient(90deg,transparent 2%,#000 24%,#000 76%,transparent 98%);mask-image:linear-gradient(90deg,transparent 2%,#000 24%,#000 76%,transparent 98%);opacity:0;transition:opacity 1.2s .5s}
.hero.on .belt{opacity:1}
.bring{position:absolute;left:50%;top:50%;width:0;height:0;transform-style:preserve-3d;animation:belt 60s linear infinite}
.crown{--cr:5deg;position:absolute;left:37.45%;top:-4.3%;width:18.5%;aspect-ratio:1228/934;z-index:2;transform:rotate(var(--cr));transform-origin:55.94% 73.02%;pointer-events:none;filter:drop-shadow(0 1px .8px rgba(25,12,0,.3)) drop-shadow(0 2px 2.5px rgba(25,12,0,.12))}.crown.cbk{z-index:1;filter:none}
.crown img{display:block;width:100%;height:100%}
.crown .gl{position:absolute;inset:0;-webkit-mask:url(/manuel-aragon/img/crown.webp) center/100% 100% no-repeat;mask:url(/manuel-aragon/img/crown.webp) center/100% 100% no-repeat;background:linear-gradient(110deg,transparent 38%,rgba(255,250,215,.0) 42%,rgba(255,250,215,.85) 50%,rgba(255,250,215,0) 58%,transparent 62%) 0 0/300% 100% no-repeat;animation:cgl 3.6s ease-in-out infinite;mix-blend-mode:screen}
@keyframes cgl{0%{background-position:120% 0}55%,100%{background-position:-20% 0}}
.crown .tw{position:absolute;left:var(--x);top:var(--y);width:11%;aspect-ratio:1;margin:-5.5% 0 0 -5.5%;background:radial-gradient(circle,#fff 0 6%,rgba(255,255,255,.0) 7%),conic-gradient(from 0deg,transparent 0 40deg,#fff 45deg,transparent 50deg 130deg,#fff 135deg,transparent 140deg 220deg,#fff 225deg,transparent 230deg 310deg,#fff 315deg,transparent 320deg);-webkit-mask:radial-gradient(circle,#000 0 20%,transparent 52%);mask:radial-gradient(circle,#000 0 20%,transparent 52%);opacity:0;animation:ctw 2.8s ease-in-out var(--d) infinite;filter:drop-shadow(0 0 3px #fff)}
@keyframes ctw{0%,100%{opacity:0;transform:scale(.2) rotate(0)}12%{opacity:1;transform:scale(1) rotate(45deg)}26%{opacity:0;transform:scale(.3) rotate(90deg)}}
#sky{position:fixed;left:0;right:0;top:0;height:200vh;z-index:0;pointer-events:none;will-change:transform;background:linear-gradient(180deg,#3F86D6 0%,#79B3EA 22%,#B9DBF5 40%,#E4F0FA 52%,#F7F9FC 62%,#F7F9FC 100%)}
#sky canvas{position:absolute;left:0;top:0;width:100%;height:100vh;-webkit-mask-image:linear-gradient(#000 55%,transparent 100%);mask-image:linear-gradient(#000 55%,transparent 100%)}
body.sky:not(.landed) .hint{display:flex!important;bottom:calc(16px + env(safe-area-inset-bottom));color:var(--navy)}
.skc{position:fixed;left:0;top:0;z-index:4;pointer-events:none;will-change:transform;transform-origin:55.94% 73.02%}
.skc img{display:block;width:100%;height:auto;filter:drop-shadow(0 18px 24px rgba(20,40,90,.35))}.skc .kc{position:absolute;left:0;top:0}.skc.near img{filter:drop-shadow(0 1px .8px rgba(25,12,0,.3)) drop-shadow(0 2px 2.5px rgba(25,12,0,.12))}
.skc .gl{position:absolute;inset:0;-webkit-mask:url(/manuel-aragon/img/crown-back.webp) center/100% 100% no-repeat;mask:url(/manuel-aragon/img/crown-back.webp) center/100% 100% no-repeat;background:linear-gradient(110deg,transparent 40%,rgba(255,250,215,.85) 50%,transparent 60%) 0 0/300% 100% no-repeat;animation:cgl 3.6s ease-in-out infinite;mix-blend-mode:screen}
.skp{position:fixed;left:0;top:0;z-index:3;pointer-events:none;white-space:nowrap;padding:10px 16px;border-radius:999px;background:rgba(255,255,255,.78);border:1px solid rgba(255,255,255,.9);-webkit-backdrop-filter:blur(12px) saturate(1.4);backdrop-filter:blur(12px) saturate(1.4);box-shadow:0 10px 26px rgba(20,50,110,.22),inset 0 1px 0 #fff;font:600 13.5px/1 var(--sans);color:var(--navy);will-change:transform,opacity}
.skp b{color:var(--gold);font-weight:800;margin-right:6px}
@media(max-width:820px){.skp{font-size:11.5px;padding:8px 12px}}
#ifx{position:fixed;inset:0;width:100%;height:100%;z-index:6;pointer-events:none}
body.sky .hero .crown,body.sky .hero .globe{visibility:hidden}
.hero .globe{position:absolute;left:6%;top:-3%;width:88%;aspect-ratio:1;z-index:0;pointer-events:none}
.globe canvas,.skc canvas{display:block;width:100%;height:100%}
.hero .gfx{position:absolute;left:-45%;top:-25%;width:190%;height:150%;z-index:0;pointer-events:none}
.skc{aspect-ratio:1}.skc canvas{filter:drop-shadow(0 26px 40px rgba(10,30,80,.35))}
body.sky:not(.landed) .hero .belt{opacity:0!important}
body.sky .hero .belt{transition:opacity 1.3s ease .25s}
body.sky .hero .wrap{will-change:transform}
.hero{z-index:1}
@media (prefers-reduced-motion:reduce){.crown .gl,.crown .tw{animation:none}}
@keyframes belt{from{transform:rotateX(-13deg) rotateY(0deg)}to{transform:rotateX(-13deg) rotateY(-360deg)}}
.belt .sg{position:absolute;left:0;top:0;width:var(--sw);height:var(--bh);margin:calc(var(--bh)/-2) 0 0 calc(var(--sw)/-2);
 transform:rotateY(var(--a)) translateZ(calc(var(--bw)/2)) rotateY(180deg);backface-visibility:hidden;-webkit-backface-visibility:hidden;
 background:#0B2350 var(--tex,none) no-repeat;background-size:var(--tw,100%) 100%;background-position:var(--bx,0) 0}
@media(max-width:820px){.belt{width:118vw;top:50%;--bw:min(118vw,calc(var(--hw,360px)*1.9));--bh:clamp(30px,4.6svh,40px)}}
@media (prefers-reduced-motion:reduce){.bring{animation:none;transform:rotateX(-16deg)}}

"""
m=MAGS[0];p=PRESS[0];bk=BOOKS[0];a=AWARDS[0]
PB=lambda href,label,alt=False:f'<a class="pb{" alt" if alt else ""}" href="{href}">{label}{ARR}</a>'
def scr(id_,stage,kick,ttl,meta,acts):
    return f"""<section class="scr" id="{id_}"><div class="wrap"><div class="g"><div><div class="k rv">{kick}</div><h2 class="ttl rv">{ttl}</h2><div class="meta rv">{meta}</div><div class="acts rv">{acts}</div></div>
<div class="panel">{stage}</div></div></div></section>"""
MED=lambda i:f'<img src="{B}/img/cut/medal_{i}.webp" alt="{e(AWARDS[i][0])}" width="388" height="986" decoding="async">'
BELTN=["IAOTP","Global Tax Leaders","Marquis Who's Who","Azteca University","The Silicon Review","Passion Vista","Brainz Magazine","Benzinga","Under30CEO"]*2
GLOBE_JS=r'''<script>(()=>{const P=[-534,-720,-534,-681,-511,-738,-511,-701,-488,-718,-488,-683,-465,-731,-465,-697,-442,-709,-442,-677,-442,1697,-419,-718,-419,-688,-419,-657,-419,1476,-419,1723,-396,-725,-396,-696,-396,-666,-396,-636,-396,1752,-373,-730,-373,-701,-373,-672,-373,-643,-373,-615,-373,-586,-373,1409,-373,1438,-373,1467,-373,1496,-373,1756,-350,-705,-350,-677,-350,-649,-350,-621,-350,-593,-350,1176,-350,1373,-350,1401,-350,1429,-350,1457,-350,1485,-327,-707,-327,-679,-327,-652,-327,-625,-327,-597,-327,-570,-327,-543,-327,195,-327,223,-327,250,-327,277,-327,1179,-327,1206,-327,1234,-327,1343,-327,1370,-327,1398,-327,1425,-327,1452,-327,1480,-327,1507,-304,-707,-304,-680,-304,-653,-304,-627,-304,-600,-304,-573,-304,-547,-304,-520,-304,173,-304,200,-304,227,-304,253,-304,280,-304,307,-304,1160,-304,1187,-304,1213,-304,1240,-304,1267,-304,1293,-304,1320,-304,1347,-304,1373,-304,1400,-304,1427,-304,1453,-304,1480,-304,1507,-281,-705,-281,-679,-281,-653,-281,-627,-281,-601,-281,-575,-281,-548,-281,-522,-281,-496,-281,182,-281,208,-281,234,-281,260,-281,286,-281,312,-281,1146,-281,1172,-281,1198,-281,1225,-281,1251,-281,1277,-281,1303,-281,1329,-281,1355,-281,1381,-281,1407,-281,1433,-281,1459,-281,1485,-281,1511,-258,-702,-258,-676,-258,-650,-258,-625,-258,-599,-258,-574,-258,-548,-258,-523,-258,-497,-258,167,-258,193,-258,218,-258,244,-258,269,-258,295,-258,320,-258,1163,-258,1189,-258,1214,-258,1240,-258,1266,-258,1291,-258,1317,-258,1342,-258,1368,-258,1393,-258,1419,-258,1444,-258,1470,-258,1495,-258,1521,-235,-696,-235,-671,-235,-646,-235,-621,-235,-596,-235,-571,-235,-546,-235,-521,-235,-496,-235,-471,-235,156,-235,181,-235,206,-235,231,-235,257,-235,282,-235,307,-235,332,-235,457,-235,1159,-235,1185,-235,1210,-235,1235,-235,1260,-235,1285,-235,1310,-235,1335,-235,1360,-235,1385,-235,1410,-235,1435,-235,1460,-235,1485,-235,1511,-212,-690,-212,-665,-212,-641,-212,-616,-212,-591,-212,-567,-212,-542,-212,-517,-212,-493,-212,-468,-212,-443,-212,-419,-212,149,-212,174,-212,198,-212,223,-212,248,-212,272,-212,297,-212,322,-212,346,-212,445,-212,470,-212,1160,-212,1185,-212,1210,-212,1234,-212,1259,-212,1284,-212,1308,-212,1333,-212,1358,-212,1382,-212,1407,-212,1432,-212,1456,-212,1481,-212,1654,-189,-682,-189,-657,-189,-633,-189,-609,-189,-584,-189,-560,-189,-536,-189,-512,-189,-487,-189,-463,-189,-439,-189,-414,-189,145,-189,169,-189,193,-189,218,-189,242,-189,266,-189,291,-189,315,-189,339,-189,461,-189,485,-189,1239,-189,1263,-189,1287,-189,1312,-189,1336,-189,1360,-189,1385,-189,1409,-189,1433,-189,1458,-166,-720,-166,-696,-166,-672,-166,-648,-166,-624,-166,-600,-166,-576,-166,-552,-166,-528,-166,-504,-166,-480,-166,-456,-166,-432,-166,-408,-166,120,-166,144,-166,168,-166,192,-166,216,-166,240,-166,264,-166,288,-166,312,-166,336,-166,360,-166,384,-166,456,-166,480,-166,1248,-166,1272,-166,1296,-166,1320,-166,1344,-166,1368,-166,1392,-166,1416,-166,1440,-143,-756,-143,-732,-143,-708,-143,-684,-143,-661,-143,-637,-143,-613,-143,-589,-143,-566,-143,-542,-143,-518,-143,-495,-143,-471,-143,-447,-143,-423,-143,-400,-143,146,-143,170,-143,194,-143,218,-143,241,-143,265,-143,289,-143,312,-143,336,-143,360,-143,384,-143,407,-143,479,-143,1262,-143,1309,-143,1333,-143,1357,-143,1428,-120,-765,-120,-742,-120,-718,-120,-695,-120,-671,-120,-648,-120,-624,-120,-601,-120,-577,-120,-554,-120,-530,-120,-507,-120,-483,-120,-460,-120,-436,-120,-413,-120,-389,-120,152,-120,175,-120,199,-120,222,-120,246,-120,269,-120,293,-120,316,-120,340,-120,363,-120,387,-120,1327,-120,1421,-97,-773,-97,-750,-97,-727,-97,-703,-97,-680,-97,-657,-97,-633,-97,-610,-97,-587,-97,-563,-97,-540,-97,-517,-97,-493,-97,-470,-97,-447,-97,-423,-97,-400,-97,-377,-97,137,-97,160,-97,183,-97,207,-97,230,-97,253,-97,277,-97,300,-97,323,-97,347,-97,370,-97,393,-97,1490,-74,-780,-74,-756,-74,-733,-74,-710,-74,-687,-74,-664,-74,-640,-74,-617,-74,-594,-74,-571,-74,-548,-74,-524,-74,-501,-74,-478,-74,-455,-74,-432,-74,-408,-74,-385,-74,-362,-74,148,-74,171,-74,195,-74,218,-74,241,-74,264,-74,287,-74,311,-74,334,-74,357,-74,380,-74,1076,-74,1099,-74,1122,-74,1401,-74,1424,-74,1447,-74,1470,-51,-807,-51,-784,-51,-761,-51,-738,-51,-715,-51,-692,-51,-669,-51,-645,-51,-622,-51,-599,-51,-576,-51,-553,-51,-530,-51,-507,-51,-484,-51,-461,-51,-438,-51,-415,-51,-391,-51,-368,-51,140,-51,163,-51,186,-51,209,-51,232,-51,255,-51,278,-51,301,-51,324,-51,348,-51,371,-51,1040,-51,1202,-51,1225,-51,1387,-51,1410,-51,1433,-51,1456,-28,-787,-28,-764,-28,-741,-28,-718,-28,-695,-28,-672,-28,-649,-28,-626,-28,-603,-28,-580,-28,-557,-28,-533,-28,-510,-28,-487,-28,-464,-28,-441,-28,-418,-28,111,-28,134,-28,157,-28,180,-28,203,-28,226,-28,249,-28,272,-28,296,-28,319,-28,342,-28,365,-28,388,-28,1032,-28,1055,-28,1078,-28,1124,-28,1148,-28,1194,-28,1217,-28,1332,-28,1378,-28,1401,-5,-903,-5,-788,-5,-765,-5,-742,-5,-719,-5,-696,-5,-673,-5,-650,-5,-627,-5,-604,-5,-581,-5,-558,-5,-535,-5,-512,-5,-489,-5,109,-5,132,-5,155,-5,178,-5,201,-5,224,-5,247,-5,270,-5,293,-5,316,-5,339,-5,362,-5,385,-5,408,-5,1006,-5,1029,-5,1098,-5,1121,-5,1144,-5,1167,-5,1305,-5,1328,18,-764,18,-741,18,-718,18,-695,18,-672,18,-649,18,-626,18,-603,18,-580,18,-557,18,-534,18,-511,18,110,18,133,18,156,18,179,18,202,18,225,18,248,18,271,18,294,18,317,18,340,18,363,18,386,18,409,18,432,18,1007,18,1030,18,1122,18,1145,18,1168,41,-762,41,-739,41,-716,41,-693,41,-670,41,-647,41,-624,41,-601,41,-578,41,-555,41,-532,41,91,41,114,41,137,41,160,41,183,41,206,41,229,41,252,41,275,41,298,41,321,41,344,41,368,41,391,41,414,41,437,41,460,41,967,41,1013,41,1152,64,-759,64,-735,64,-712,64,-689,64,-666,64,-643,64,-620,64,-596,64,-87,64,-64,64,-41,64,-18,64,5,64,28,64,52,64,75,64,98,64,121,64,144,64,167,64,190,64,214,64,237,64,260,64,283,64,306,64,329,64,352,64,376,64,399,64,422,64,445,64,468,64,815,64,1255,87,-823,87,-799,87,-776,87,-753,87,-730,87,-706,87,-683,87,-660,87,-637,87,-613,87,-125,87,-101,87,-78,87,-55,87,-32,87,-8,87,15,87,38,87,61,87,85,87,108,87,131,87,154,87,178,87,201,87,224,87,248,87,271,87,294,87,317,87,341,87,364,87,387,87,410,87,434,87,457,87,480,87,504,87,806,87,992,87,1248,110,-839,110,-746,110,-722,110,-699,110,-136,110,-113,110,-90,110,-66,110,-43,110,-19,110,4,110,28,110,51,110,74,110,98,110,121,110,145,110,168,110,192,110,215,110,238,110,262,110,285,110,309,110,332,110,356,110,379,110,402,110,426,110,473,110,496,110,777,110,988,110,1059,110,1082,110,1223,133,-878,133,-855,133,-146,133,-122,133,-98,133,-75,133,-51,133,-27,133,-4,133,20,133,43,133,67,133,91,133,114,133,138,133,162,133,185,133,209,133,233,133,256,133,280,133,303,133,327,133,351,133,374,133,398,133,422,133,445,133,752,133,776,133,800,133,989,133,1012,133,1036,133,1060,133,1083,133,1225,156,-916,156,-893,156,-869,156,-845,156,-152,156,-128,156,-105,156,-81,156,-57,156,-33,156,-9,156,15,156,39,156,63,156,86,156,110,156,134,156,158,156,182,156,206,156,230,156,254,156,278,156,301,156,325,156,349,156,373,156,445,156,469,156,492,156,516,156,755,156,779,156,994,156,1018,156,1042,156,1066,156,1209,179,-1002,179,-978,179,-954,179,-930,179,-906,179,-712,179,-156,179,-132,179,-108,179,-84,179,-60,179,-36,179,-11,179,13,179,37,179,61,179,85,179,109,179,134,179,158,179,182,179,206,179,230,179,254,179,279,179,303,179,327,179,351,179,375,179,424,179,448,179,472,179,496,179,520,179,544,179,738,179,762,179,786,179,810,179,835,179,955,179,980,179,1004,179,1028,179,1052,179,1221,202,-1040,202,-1016,202,-991,202,-893,202,-771,202,-746,202,-158,202,-133,202,-109,202,-84,202,-60,202,-35,202,-11,202,14,202,38,202,63,202,87,202,112,202,136,202,161,202,185,202,210,202,234,202,259,202,283,202,308,202,332,202,357,202,406,202,430,202,455,202,479,202,504,202,528,202,553,202,577,202,749,202,773,202,798,202,822,202,847,202,945,202,969,202,994,202,1018,202,1043,225,-1053,225,-1028,225,-1003,225,-804,225,-157,225,-132,225,-107,225,-82,225,-57,225,-32,225,-8,225,17,225,42,225,67,225,92,225,117,225,142,225,167,225,192,225,216,225,241,225,266,225,291,225,316,225,341,225,391,225,416,225,441,225,465,225,490,225,515,225,540,225,565,225,590,225,714,225,739,225,764,225,789,225,814,225,839,225,864,225,889,225,938,225,963,225,988,225,1013,225,1038,225,1063,225,1088,225,1113,248,-1116,248,-1065,248,-1040,248,-1015,248,-989,248,-128,248,-102,248,-77,248,-52,248,-26,248,-1,248,24,248,50,248,75,248,100,248,126,248,151,248,176,248,202,248,227,248,252,248,278,248,303,248,328,248,379,248,404,248,430,248,455,248,480,248,506,248,556,248,683,248,708,248,734,248,759,248,784,248,810,248,835,248,860,248,886,248,911,248,936,248,962,248,987,248,1012,248,1038,248,1063,248,1088,248,1114,248,1139,248,1164,248,1215,271,-1128,271,-1077,271,-1051,271,-1025,271,-999,271,-818,271,-121,271,-95,271,-69,271,-43,271,-17,271,9,271,34,271,60,271,86,271,112,271,138,271,164,271,189,271,215,271,241,271,267,271,293,271,319,271,370,271,396,271,422,271,448,271,474,271,551,271,577,271,603,271,629,271,654,271,680,271,706,271,732,271,758,271,784,271,809,271,835,271,861,271,887,271,913,271,939,271,965,271,990,271,1016,271,1042,271,1068,271,1094,271,1120,271,1145,271,1171,271,1197,294,-1140,294,-1114,294,-1087,294,-1061,294,-1034,294,-1008,294,-982,294,-955,294,-902,294,-823,294,-84,294,-58,294,-31,294,-5,294,22,294,48,294,74,294,101,294,127,294,154,294,180,294,206,294,233,294,259,294,286,294,312,294,338,294,365,294,391,294,418,294,444,294,470,294,523,294,550,294,576,294,602,294,629,294,655,294,682,294,708,294,734,294,761,294,787,294,814,294,840,294,866,294,893,294,919,294,946,294,972,294,998,294,1025,294,1051,294,1078,294,1104,294,1130,294,1157,294,1183,294,1210,317,-1151,317,-1124,317,-1097,317,-1070,317,-1043,317,-1016,317,-989,317,-962,317,-935,317,-908,317,-881,317,-854,317,-827,317,-70,317,-43,317,-16,317,11,317,38,317,65,317,92,317,119,317,146,317,200,317,227,317,363,317,390,317,417,317,444,317,471,317,498,317,525,317,552,317,579,317,606,317,633,317,660,317,687,317,714,317,741,317,768,317,795,317,822,317,849,317,876,317,903,317,930,317,957,317,984,317,1011,317,1038,317,1066,317,1093,317,1120,317,1147,317,1174,317,1201,317,1309,340,-1162,340,-1134,340,-1106,340,-1079,340,-1051,340,-1023,340,-995,340,-968,340,-940,340,-912,340,-884,340,-857,340,-829,340,-801,340,-52,340,-24,340,3,340,31,340,59,340,87,340,364,340,392,340,419,340,447,340,475,340,503,340,530,340,558,340,586,340,614,340,641,340,669,340,697,340,725,340,752,340,780,340,808,340,836,340,863,340,891,340,919,340,947,340,974,340,1002,340,1030,340,1058,340,1085,340,1113,340,1141,340,1169,340,1196,340,1363,363,-1201,363,-1172,363,-1144,363,-1115,363,-1087,363,-1058,363,-1029,363,-1001,363,-972,363,-944,363,-915,363,-887,363,-858,363,-830,363,-801,363,-773,363,-59,363,26,363,55,363,84,363,369,363,397,363,426,363,455,363,483,363,512,363,540,363,569,363,597,363,626,363,654,363,683,363,711,363,740,363,768,363,797,363,826,363,854,363,883,363,911,363,940,363,968,363,997,363,1025,363,1054,363,1082,363,1111,363,1139,363,1168,363,1197,363,1282,363,1368,363,1396,386,-1211,386,-1182,386,-1153,386,-1123,386,-1094,386,-1064,386,-1035,386,-1005,386,-976,386,-947,386,-917,386,-888,386,-858,386,-829,386,-799,386,-770,386,-64,386,-34,386,-5,386,231,386,260,386,290,386,319,386,348,386,378,386,407,386,437,386,466,386,496,386,525,386,554,386,584,386,613,386,643,386,672,386,702,386,731,386,760,386,790,386,819,386,849,386,878,386,908,386,937,386,966,386,996,386,1025,386,1055,386,1084,386,1114,386,1143,386,1172,386,1261,386,1408,409,-1222,409,-1191,409,-1161,409,-1131,409,-1100,409,-1070,409,-1039,409,-1009,409,-978,409,-948,409,-918,409,-887,409,-857,409,-826,409,-796,409,-765,409,-66,409,-35,409,-5,409,147,409,208,409,239,409,269,409,300,409,330,409,360,409,391,409,421,409,452,409,482,409,513,409,543,409,573,409,604,409,634,409,665,409,695,409,726,409,756,409,786,409,817,409,847,409,878,409,908,409,939,409,969,409,999,409,1030,409,1060,409,1091,409,1121,409,1152,409,1182,409,1212,409,1243,409,1273,432,-1232,432,-1201,432,-1169,432,-1137,432,-1106,432,-1074,432,-1043,432,-1011,432,-980,432,-948,432,-917,432,-885,432,-853,432,-822,432,-790,432,-759,432,-727,432,-65,432,-33,432,-2,432,30,432,62,432,125,432,188,432,219,432,251,432,409,432,440,432,472,432,503,432,535,432,566,432,598,432,629,432,661,432,693,432,724,432,756,432,787,432,819,432,850,432,882,432,913,432,945,432,977,432,1008,432,1040,432,1071,432,1103,432,1134,432,1166,432,1197,432,1229,432,1260,432,1292,432,1418,432,1450,455,-1209,455,-1177,455,-1144,455,-1111,455,-1078,455,-1045,455,-1012,455,-980,455,-947,455,-914,455,-881,455,-848,455,-816,455,-783,455,-750,455,-717,455,-684,455,-619,455,5,455,38,455,70,455,103,455,136,455,169,455,202,455,235,455,267,455,333,455,399,455,431,455,464,455,497,455,530,455,563,455,595,455,628,455,661,455,694,455,727,455,760,455,792,455,825,455,858,455,891,455,924,455,956,455,989,455,1022,455,1055,455,1088,455,1120,455,1153,455,1186,455,1219,455,1252,455,1285,455,1317,455,1350,478,-1218,478,-1184,478,-1149,478,-1115,478,-1081,478,-1047,478,-1012,478,-978,478,-944,478,-910,478,-876,478,-841,478,-807,478,-773,478,-739,478,-704,478,-670,478,-567,478,-533,478,-19,478,15,478,49,478,83,478,117,478,152,478,186,478,220,478,254,478,289,478,323,478,357,478,391,478,426,478,460,478,494,478,528,478,563,478,597,478,631,478,665,478,700,478,734,478,768,478,802,478,837,478,871,478,905,478,939,478,973,478,1008,478,1042,478,1076,478,1110,478,1145,478,1179,478,1213,478,1247,478,1282,478,1316,478,1350,478,1384,501,-1262,501,-1226,501,-1190,501,-1155,501,-1119,501,-1083,501,-1047,501,-1011,501,-975,501,-939,501,-904,501,-868,501,-832,501,-796,501,-760,501,-724,501,-688,501,-617,501,29,501,65,501,100,501,136,501,172,501,208,501,244,501,280,501,316,501,351,501,387,501,423,501,459,501,495,501,531,501,567,501,602,501,638,501,674,501,710,501,746,501,782,501,818,501,853,501,889,501,925,501,961,501,997,501,1033,501,1069,501,1104,501,1140,501,1176,501,1212,501,1248,501,1284,501,1319,501,1355,501,1391,501,1427,524,-1235,524,-1197,524,-1159,524,-1121,524,-1084,524,-1046,524,-1008,524,-971,524,-933,524,-895,524,-858,524,-820,524,-782,524,-745,524,-707,524,-669,524,-631,524,-594,524,-66,524,-28,524,9,524,47,524,85,524,122,524,160,524,198,524,236,524,273,524,311,524,349,524,386,524,424,524,462,524,499,524,537,524,575,524,613,524,650,524,688,524,726,524,763,524,801,524,839,524,876,524,914,524,952,524,990,524,1027,524,1065,524,1103,524,1140,524,1178,524,1216,524,1253,524,1291,524,1329,524,1366,524,1404,547,-1641,547,-1283,547,-1243,547,-1203,547,-1163,547,-1123,547,-1084,547,-1044,547,-1004,547,-964,547,-924,547,-885,547,-845,547,-765,547,-725,547,-686,547,-646,547,-606,547,230,547,270,547,310,547,349,547,389,547,429,547,469,547,509,547,548,547,588,547,628,547,668,547,708,547,747,547,787,547,827,547,867,547,907,547,946,547,986,547,1026,547,1066,547,1106,547,1145,547,1185,547,1225,547,1265,547,1305,547,1344,547,1583,570,-1335,570,-1293,570,-1251,570,-1209,570,-1167,570,-1124,570,-1082,570,-1040,570,-998,570,-955,570,-913,570,-744,570,-702,570,-660,570,-618,570,-26,570,100,570,143,570,227,570,269,570,311,570,354,570,396,570,438,570,480,570,523,570,565,570,607,570,649,570,692,570,734,570,776,570,818,570,860,570,903,570,945,570,987,570,1029,570,1072,570,1114,570,1156,570,1198,570,1241,570,1283,570,1325,570,1367,570,1578,570,1621,593,-1575,593,-1349,593,-1304,593,-1259,593,-1214,593,-1169,593,-1124,593,-1079,593,-1034,593,-989,593,-764,593,-719,593,92,593,137,593,182,593,272,593,317,593,362,593,407,593,453,593,498,593,543,593,588,593,633,593,678,593,723,593,768,593,813,593,858,593,903,593,948,593,993,593,1038,593,1083,593,1128,593,1173,593,1218,593,1263,593,1308,593,1354,593,1399,593,1489,593,1534,593,1624,616,-1655,616,-1607,616,-1558,616,-1510,616,-1461,616,-1413,616,-1365,616,-1316,616,-1268,616,-1220,616,-1171,616,-1123,616,-1075,616,-1026,616,-978,616,-736,616,-446,616,86,616,134,616,231,616,279,616,328,616,376,616,424,616,473,616,521,616,570,616,618,616,666,616,715,616,763,616,811,616,860,616,908,616,956,616,1005,616,1053,616,1101,616,1150,616,1198,616,1247,616,1295,616,1343,616,1392,616,1440,616,1488,616,1537,616,1682,616,1730,639,-1591,639,-1539,639,-1486,639,-1434,639,-1382,639,-1329,639,-1277,639,-1225,639,-1173,639,-1120,639,-1068,639,-1016,639,-964,639,-911,639,-859,639,-807,639,-702,639,-650,639,-493,639,-441,639,-179,639,134,639,187,639,239,639,291,639,343,639,396,639,448,639,500,639,553,639,605,639,657,639,709,639,762,639,814,639,866,639,919,639,971,639,1023,639,1075,639,1128,639,1180,639,1232,639,1285,639,1337,639,1389,639,1441,639,1494,639,1546,639,1598,639,1650,639,1703,639,1755,662,-1800,662,-1743,662,-1572,662,-1515,662,-1458,662,-1401,662,-1344,662,-1287,662,-1230,662,-1173,662,-1116,662,-1059,662,-1002,662,-945,662,-888,662,-717,662,-660,662,-489,662,-432,662,195,662,252,662,309,662,423,662,480,662,537,662,594,662,651,662,708,662,765,662,822,662,879,662,936,662,993,662,1050,662,1107,662,1164,662,1221,662,1278,662,1335,662,1392,662,1449,662,1506,662,1563,662,1620,662,1677,662,1734,662,1791,685,-1800,685,-1612,685,-1549,685,-1486,685,-1423,685,-1361,685,-1298,685,-1235,685,-1172,685,-1110,685,-1047,685,-921,685,-733,685,-482,685,-419,685,-357,685,-294,685,208,685,271,685,334,685,585,685,647,685,710,685,836,685,898,685,961,685,1024,685,1087,685,1150,685,1212,685,1275,685,1338,685,1401,685,1463,685,1526,685,1589,685,1652,685,1714,685,1777,708,-1590,708,-1171,708,-1101,708,-961,708,-891,708,-821,708,-751,708,-541,708,-471,708,-401,708,-331,708,-261,708,718,708,788,708,858,708,928,708,997,708,1067,708,1137,708,1207,708,1277,708,1347,708,1417,708,1487,708,1557,731,-1246,731,-930,731,-851,731,-771,731,-534,731,-455,731,-376,731,-297,731,811,731,890,731,969,731,1048,731,1127,731,1286,754,-1161,754,-1070,754,-888,754,-796,754,-523,754,-431,754,-340,754,-249,754,937,754,1029,754,1120,754,1394,777,-880,777,-788,777,-604,777,-512,777,-420,777,-328,777,-236,777,224],N=P.length/2,D=Math.PI/180,TL=-20*D,cT=Math.cos(TL),sT=Math.sin(TL);
const X=new Float32Array(N),Y=new Float32Array(N),Z=new Float32Array(N);for(let i=0;i<N;i++){const la=P[2*i]/10*D,lo=P[2*i+1]/10*D;X[i]=Math.cos(la)*Math.sin(lo);Y[i]=Math.sin(la);Z[i]=Math.cos(la)*Math.cos(lo)}
window.MAGlobe=(cv,t,m=0)=>{const L=(a,b)=>a+(b-a)*m,q=1-m;const w=cv.clientWidth;if(!w)return;const r=Math.min(2,devicePixelRatio||1),S=Math.round(w*r);if(cv.width!==S){cv.width=S;cv.height=S}const c=cv.getContext('2d');c.setTransform(r,0,0,r,0,0);c.clearRect(0,0,w,w);
 const cx=w/2,cy=w/2,R=w*.42;
 const at=c.createRadialGradient(cx,cy,R*.9,cx,cy,R*1.18);at.addColorStop(0,`rgba(120,170,255,${.35*q})`);at.addColorStop(1,'rgba(120,170,255,0)');c.fillStyle=at;c.beginPath();c.arc(cx,cy,R*1.18,0,7);c.fill();
 const g=c.createRadialGradient(cx-R*.38,cy-R*.42,R*.05,cx,cy,R);g.addColorStop(0,'#3A6FBF');g.addColorStop(.45,'#163F80');g.addColorStop(.8,'#0B2350');g.addColorStop(1,'#06142E');c.globalAlpha=q;c.fillStyle=g;c.beginPath();c.arc(cx,cy,R,0,7);c.fill();c.globalAlpha=1;
 c.save();c.beginPath();c.arc(cx,cy,R,0,7);c.clip();c.strokeStyle=`rgba(${L(160,11)|0},${L(200,35)|0},${L(255,80)|0},${L(.10,.13)})`;c.lineWidth=1;
 for(let la=-60;la<=60;la+=30){const y=Math.sin(la*D),k=Math.cos(la*D);c.beginPath();c.ellipse(cx,cy-(y*cT)*R,k*R,Math.abs(k*sT)*R,0,0,7);c.stroke()}
 const rot=t*0.00012;for(let m=0;m<12;m++){const a=rot+m*Math.PI/6;c.beginPath();for(let k=0;k<=40;k++){const la=-Math.PI/2+k*Math.PI/40,x=Math.cos(la)*Math.sin(a),y=Math.sin(la),z=Math.cos(la)*Math.cos(a),y2=y*cT-z*sT,z2=y*sT+z*cT;if(z2<0){c.moveTo(cx+x*R,cy-y2*R);continue}c.lineTo(cx+x*R,cy-y2*R)}c.stroke()}
 const cr=Math.cos(rot),sr=Math.sin(rot),dr=Math.max(.9,R*.0105);
 for(let i=0;i<N;i++){const x=X[i]*cr+Z[i]*sr,z=-X[i]*sr+Z[i]*cr,y=Y[i],y2=y*cT-z*sT,z2=y*sT+z*cT;if(z2<=0.02||q<.01)continue;const f=z2;c.globalAlpha=(.25+.75*f)*q;c.fillStyle=f>.55?'#F3DC9B':'#D9B866';c.beginPath();c.arc(cx+x*R,cy-y2*R,dr*(.55+.45*f),0,7);c.fill()}
 c.globalAlpha=1;const sp=c.createRadialGradient(cx-R*.45,cy-R*.5,0,cx-R*.45,cy-R*.5,R*.9);sp.addColorStop(0,`rgba(255,255,255,${.22*q})`);sp.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=sp;c.fillRect(cx-R,cy-R,2*R,2*R);
 const sh=c.createRadialGradient(cx+R*.35,cy+R*.4,R*.2,cx,cy,R*1.02);sh.addColorStop(0,'rgba(0,0,0,0)');sh.addColorStop(.7,'rgba(0,0,0,0)');sh.addColorStop(1,`rgba(2,8,24,${.45*q})`);c.fillStyle=sh;c.fillRect(cx-R,cy-R,2*R,2*R);c.restore();
 c.strokeStyle=`rgba(${L(170,11)|0},${L(210,35)|0},${L(255,80)|0},${L(.45,.22)})`;c.lineWidth=L(1.2,1.4);c.beginPath();c.arc(cx,cy,R,0,7);c.stroke()};
let lastT=0,la=0;
const dots=(w,t)=>{const R=w*.42,cx=w/2,rot=t*0.00012,cr=Math.cos(rot),sr=Math.sin(rot),o=[];for(let i=0;i<N;i++){const x=X[i]*cr+Z[i]*sr,z=-X[i]*sr+Z[i]*cr,y=Y[i],y2=y*cT-z*sT,z2=y*sT+z*cT;if(z2>.02)o.push([cx+x*R,cx-y2*R,z2,x])}return o};
const hc=document.querySelector('.hero .globe canvas');if(!hc)return;
const gfx=document.querySelector('.hero .gfx');let job=0;
window.MAGlobeStop=()=>{job++;if(gfx){const c=gfx.getContext('2d');c.clearRect(0,0,gfx.width,gfx.height)}};
window.MAGlobeUnravel=()=>{if(!gfx)return;const me=++job;const halo=gfx.parentElement,hw=halo.clientWidth,hh=halo.clientHeight,gw=hc.clientWidth;if(!gw)return;
 const W=gfx.clientWidth,Hh=gfx.clientHeight,r=Math.min(2,devicePixelRatio||1);gfx.width=W*r;gfx.height=Hh*r;const c=gfx.getContext('2d');c.setTransform(r,0,0,r,0,0);
 const ox=hw*.45,oy=hh*.25,gx=hc.parentElement.offsetLeft+ox,gy=hc.parentElement.offsetTop+oy,ccx=hw*.5+ox,ccy=hh*.44+oy,rx=Math.min(480,hw*.72),ry=rx*.17,R=gw*.42;
 const P=dots(gw,lastT).map(([x,y,f,ux])=>{const sx=gx+x,sy=gy+y,th=Math.PI*(.5-ux*.95)+(Math.random()-.5)*.5,dx=sx-(gx+gw/2),dy=sy-(gy+gw/2);
  return{sx,sy,cx1:sx+dx*.55,cy1:sy+dy*.55-R*.15,th,d:.12+(1-f)*.35+Math.random()*.3,f,px:sx,py:sy}});
 const t0=performance.now(),DUR=1.15,SPIN=.55;
 const fr=now=>{if(me!==job)return;const T=(now-t0)/1000;c.clearRect(0,0,W,Hh);c.lineCap='round';let alive=0;
  for(const p of P){const k=Math.min(1,Math.max(0,(T-p.d)/DUR));const e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;const th=p.th+Math.max(0,T-p.d-DUR*.6)*SPIN;
   const tx=ccx+Math.cos(th)*rx,ty=ccy+Math.sin(th)*ry,u=1-e;const x=u*u*p.sx+2*u*e*p.cx1+e*e*tx,y=u*u*p.sy+2*u*e*p.cy1+e*e*ty;
   const fade=Math.max(0,Math.min(1,(T-(p.d+DUR))/.9)),a=(.35+.65*p.f)*(1-fade);if(a<=0.01){p.px=x;p.py=y;continue}alive++;
   c.strokeStyle=p.f>.55?`rgba(243,220,155,${a})`:`rgba(217,184,102,${a})`;c.lineWidth=Math.max(1.2,R*.016*(.6+.4*p.f));c.beginPath();c.moveTo(p.px,p.py);c.lineTo(x,y);c.stroke();p.px=x;p.py=y}
  if(alive||T<.3)requestAnimationFrame(fr);else c.clearRect(0,0,W,Hh)};requestAnimationFrame(fr)};const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const loop=t=>{const B=document.body,sky=B.classList.contains('sky'),ld=B.classList.contains('landed');lastT=RM?0:t;
 if(!B.dataset.sec||B.dataset.sec==='me'){let m=1;if(sky){if(ld){if(!la)la=t;const k=Math.min(1,(t-la)/1400);m=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2}else{la=0;m=0}}MAGlobe(hc,lastT,m)}
 requestAnimationFrame(loop)};requestAnimationFrame(loop)})()</script>'''
INTRO_JS=r'''<script>(()=>{const ACH=__ACH__;const hero=document.getElementById('me'),halo=document.querySelector('.halo.seat'),crown=document.querySelector('.hero .globe'),wrap=hero&&hero.querySelector('.wrap');if(!hero||!halo||!crown)return;
const path=location.pathname.replace(/\/+$/,'');if(path!=='')return;
const B=document.body;B.classList.add('sky');
const sky=document.createElement('div');sky.id='sky';sky.innerHTML='<canvas></canvas>';B.prepend(sky);
const scv=sky.querySelector('canvas');
const clouds=()=>{const w=innerWidth,h=innerHeight,r=Math.min(2,devicePixelRatio||1);scv.width=w*r;scv.height=h*r;const c=scv.getContext('2d');c.setTransform(r,0,0,r,0,0);let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
 const g=c.createRadialGradient(w*.78,h*.14,0,w*.78,h*.14,w*.5);g.addColorStop(0,'rgba(255,248,220,.55)');g.addColorStop(1,'rgba(255,248,220,0)');c.fillStyle=g;c.fillRect(0,0,w,h);
 const cloud=(x,y,s,a)=>{for(let k=0;k<26;k++){const px=x+(rnd()-.5)*s*2.4,py=y+(rnd()-.6)*s*.55,rr=s*(.25+rnd()*.42);const gg=c.createRadialGradient(px,py-rr*.2,0,px,py,rr);gg.addColorStop(0,`rgba(255,255,255,${a})`);gg.addColorStop(.6,`rgba(255,255,255,${a*.55})`);gg.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=gg;c.beginPath();c.arc(px,py,rr,0,7);c.fill()}
  for(let k=0;k<8;k++){const px=x+(rnd()-.5)*s*2,py=y+s*.18,rr=s*(.3+rnd()*.3);const gg=c.createRadialGradient(px,py,0,px,py,rr);gg.addColorStop(0,'rgba(160,190,225,.16)');gg.addColorStop(1,'rgba(160,190,225,0)');c.fillStyle=gg;c.beginPath();c.arc(px,py,rr,0,7);c.fill()}};
 const S=Math.max(w,h);[[.12,.2,.09,.75],[.85,.32,.1,.7],[.5,.08,.06,.5],[.3,.62,.13,.85],[.75,.72,.14,.85],[.05,.85,.12,.9],[.95,.92,.12,.9],[.55,.95,.15,.95]].forEach(([x,y,s,a])=>cloud(w*x,h*y,S*s,a))};
clouds();
const sk=document.createElement('div');sk.className='skc';sk.innerHTML='<canvas></canvas>';const skv=sk.querySelector('canvas');B.appendChild(sk);
const pills=ACH.map(([b,t])=>{const e=document.createElement('div');e.className='skp';e.innerHTML=(b?`<b>${b}</b>`:'')+t;B.appendChild(e);return e});
const cv=document.createElement('canvas');cv.id='ifx';B.appendChild(cv);const fx=cv.getContext('2d');let P=[],fraf=0;
const fit=()=>{const r=devicePixelRatio||1;cv.width=innerWidth*r;cv.height=innerHeight*r;fx.setTransform(r,0,0,r,0,0)};fit();
const floop=()=>{fx.clearRect(0,0,innerWidth,innerHeight);const now=performance.now();P=P.filter(p=>now-p.t0<p.life);
 for(const p of P){const k=(now-p.t0)/p.life;p.x+=p.vx;p.y+=p.vy;p.vx*=.93;p.vy=p.vy*.93+p.g;
  if(p.glow){const r=p.r*(1+k*.6),g=fx.createRadialGradient(p.x,p.y,0,p.x,p.y,r);g.addColorStop(0,`rgba(255,214,120,${.5*(1-k)})`);g.addColorStop(1,'rgba(255,214,120,0)');fx.fillStyle=g;fx.beginPath();fx.arc(p.x,p.y,r,0,7);fx.fill();continue}
  const r=p.r*(1-k);fx.save();fx.translate(p.x,p.y);fx.rotate(k*3);fx.globalAlpha=1-k;fx.fillStyle=p.col;fx.beginPath();for(let a=0;a<8;a++){const rr=a%2?r*.32:r,an=a*Math.PI/4;fx.lineTo(Math.cos(an)*rr,Math.sin(an)*rr)}fx.fill();fx.restore()}
 fraf=P.length?requestAnimationFrame(floop):0};
const sparkle=()=>{const q=crown.getBoundingClientRect(),cx=q.left+q.width/2,cy=q.top+q.height*.5,now=performance.now();P.push({t0:now,life:1400,x:cx,y:cy,vx:0,vy:0,g:0,r:q.width*1.1,glow:1});
 for(let i=0;i<34;i++){const an=Math.random()*7,v=Math.random()*5+2;P.push({t0:now+Math.random()*120,life:800+Math.random()*700,x:cx+(Math.random()-.5)*q.width*.6,y:cy,vx:Math.cos(an)*v,vy:Math.sin(an)*v-1.5,g:.06,r:Math.random()*8+4,col:Math.random()<.5?'#FFF4C2':'#E7C980'})}
 if(!fraf)fraf=requestAnimationFrame(floop)};
let p=0,tp=0,landed=false,hold=0;const ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2,lerp=(a,b,t)=>a+(b-a)*t;
const target=()=>{const prev=wrap.style.transform;wrap.style.transform='none';const hr=halo.getBoundingClientRect();wrap.style.transform=prev;return{x:hr.left+crown.offsetLeft,y:hr.top+crown.offsetTop,w:crown.offsetWidth,h:crown.offsetHeight}};
let T=target();addEventListener('resize',()=>{clouds();fit();T=target()});
const render=t=>{const e=ease(p),vh=innerHeight,vw=innerWidth;
 sky.style.transform=`translateY(${-e*100}vh)`;wrap.style.transform=`translateY(${(1-e)*92}vh)`;
 const sw=Math.min(vw*.7,vh*.56,470),w=lerp(sw,T.w,e),h=w;const x=lerp(vw/2-sw/2,T.x,e),y=lerp(vh*.47-sw/2+Math.sin(t/900)*8,T.y,e);
 sk.style.width=w+'px';sk.style.transform=`translate(${x}px,${y}px)`;sk.style.zIndex=e>.45?0:4;if(!landed&&window.MAGlobe)MAGlobe(skv,t);
 sk.style.opacity=landed?0:1;
 const n=pills.length,cx=x+w/2,cy=y+h*.5,nar=vw<700,rx=lerp(Math.max(w*.62,Math.min(vw*.44,360)),w*.9,e),ry=lerp(h*.26*(nar?Math.max(1,n/5):1),h*.3,e),out=landed?1:0;
 pills.forEach((el,i)=>{const an=t/2600+i/n*Math.PI*2,z=Math.sin(an),px=cx+Math.cos(an)*rx*(1+out*.8),py=cy+z*ry,sc=(.78+.22*(z+1)/2)*lerp(1,.7,e);
  el.style.transform=`translate(${px}px,${py}px) translate(-50%,-50%) scale(${sc})`;el.style.zIndex=z>0?5:3;el.style.visibility=landed?'hidden':'';el.style.opacity=((.55+.45*(z+1)/2)*(1-Math.max(0,(e-.85)/.15))).toFixed(3)});
 B.classList.toggle('skyon',e<1)};
const tick=t=>{if(!onHero()){tp=1;p=1}const d=tp-p;p+=Math.abs(d)<.0005?d:d*.12;
 if(p>.999&&!landed){landed=true;B.classList.add('landed');crown.style.visibility='visible';hold=performance.now()+800}
 if(p<.99&&landed){landed=false;B.classList.remove('landed');crown.style.visibility=''}
 render(t);requestAnimationFrame(tick)};requestAnimationFrame(tick);
const onHero=()=>!B.dataset.sec||B.dataset.sec==='me';
const want=d=>{if(!onHero())return false;if(d>0&&(tp<1||!landed||performance.now()<hold))return true;if(d<0&&tp>0)return true;return false};
addEventListener('wheel',e=>{const d=Math.abs(e.deltaY)>=Math.abs(e.deltaX)?e.deltaY:e.deltaX;if(!want(d))return;e.preventDefault();e.stopImmediatePropagation();tp=Math.max(0,Math.min(1,tp+d*.0009))},{passive:false,capture:true});
let ty=null,used=false;addEventListener('touchstart',e=>{ty=e.touches[0].clientY;used=false},{passive:true,capture:true});
addEventListener('touchmove',e=>{if(ty===null)return;const y=e.touches[0].clientY,d=ty-y;if(!want(d)&&!used)return;used=true;e.preventDefault();ty=y;tp=Math.max(0,Math.min(1,tp+d*.0032))},{passive:false,capture:true});
addEventListener('touchend',e=>{if(used){e.stopImmediatePropagation();used=false;if(tp>.6&&tp<1)tp=1;else if(tp<.4&&tp>0)tp=tp}ty=null},{capture:true});
addEventListener('keydown',e=>{const k=e.key;const d=['ArrowDown','PageDown',' '].includes(k)?1:['ArrowUp','PageUp'].includes(k)?-1:0;if(!d||!want(d))return;e.preventDefault();e.stopImmediatePropagation();tp=Math.max(0,Math.min(1,tp+d*.34))},{capture:true});
document.querySelectorAll('#secnav a').forEach((a,k)=>a.addEventListener('click',()=>{if(k===0)return;tp=1;p=1},{capture:true}));
})()</script>'''
BELT='<div class="belt" aria-hidden="true"><div class="bring">'+''.join(f'<span class="sg" style="--a:{k*360/72:.3f}deg;--k:{k}"></span>' for k in range(72))+'</div></div>'
_cmb=[BOOKS[j] for j in [0,1]]
CMSEC='<section class="scr cmscr" id="community"><style>'+r"""
.cmscr .wrap{display:flex;flex-direction:column;align-items:center}
.cm3h{display:inline-flex;align-items:center;gap:8px;padding:8px 14px 8px 10px;border-radius:var(--rad);background:#fff;box-shadow:0 8px 24px rgba(11,35,80,.14),inset 0 0 0 1px var(--line);font:600 13px var(--sans);color:var(--navy)}
.cm3h svg{width:18px;height:18px;color:var(--gold)}
.cm3{display:flex;justify-content:center;gap:clamp(40px,10vw,150px);margin-top:clamp(26px,5svh,56px)}
.cm3 a{display:flex;flex-direction:column;align-items:center;--bw:clamp(120px,min(17vw,26svh),210px)}
.cm3 .stg{position:relative;perspective:1200px;perspective-origin:50% 40%;padding-bottom:calc(var(--bw)*.22)}
.cm3 .b3{animation:cmsw 7s ease-in-out infinite;transition:none}
.cm3 a:nth-child(2) .b3{animation-delay:-3.5s}
.cm3 a:hover .b3{animation-play-state:paused}
@keyframes cmsw{0%,100%{transform:rotateY(-24deg) translateY(0)}50%{transform:rotateY(24deg) translateY(-10px)}}
.cm3 .pd{position:absolute;left:50%;bottom:0;width:calc(var(--bw)*1.5);height:calc(var(--bw)*.34);transform:translateX(-50%);border-radius:50%;background:radial-gradient(closest-side,rgba(11,35,80,.28),rgba(11,35,80,.08) 60%,transparent);z-index:-1}
.cm3 .pd::after{content:"";position:absolute;inset:18% 14%;border-radius:50%;background:radial-gradient(closest-side,rgba(242,179,61,.55),transparent);filter:blur(6px)}
.cm3 .lb3{margin-top:clamp(12px,2svh,20px);display:flex;flex-direction:column;align-items:center;text-align:center}
.cm3 .lb3 b{font:700 17px/1.25 var(--sans);color:var(--navy)}
.cm3 .lb3 span{display:inline-flex;align-items:center;gap:7px;margin-top:10px;padding:9px 16px;border-radius:var(--rad);background:var(--navy);color:#fff;font:600 14px var(--sans);transition:transform .2s}
.cm3 .lb3 span svg{width:15px;height:15px}
.cm3 a:hover .lb3 span{transform:translateY(-2px)}
@media(max-width:820px){.cm3{gap:22px}.cm3 a{--bw:clamp(104px,min(33vw,22svh),150px)}.cm3 .lb3 b{font-size:14.5px}.cm3 .lb3 span{padding:8px 11px;font-size:12.5px;gap:5px;white-space:nowrap}.cm3 .lb3 span svg{width:13px;height:13px}}
@media(prefers-reduced-motion:reduce){.cm3 .b3{animation:none;transform:rotateY(18deg)}}
"""+'</style><div class="wrap"><span class="cm3h"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/></svg>Pick a book to join its community</span><div class="cm3">'+''.join(f'<a href="/community/{CMSLUG[b[0]]}/"><div class="stg">{b3(b)}<i class="pd"></i></div><div class="lb3"><b>{e({"Your Past Is a Lesson, Not a Life Sentence":"Your Past Is a Lesson"}.get(b[0],b[0]))}</b><span>Join the community{ARR}</span></div></a>' for b in _cmb)+'</div></div></section>'
home=f"""<div class="dots" id="dots"><a href="#me"></a><a href="#books"></a><a href="#awards"></a><a href="#magazines"></a><a href="#community"></a><a href="#info"></a></div>
<div id="track"><section class="scr hero" id="me"><div class="wrap"><div class="g"><div>
<h1><span><i>Manuel R.</i></span><span><i>Aragon</i></span></h1>
<div class="role rv">Tax specialist, author and founder of Aragon Tax Return Services.</div></div>
<div class="halo seat">{BELT}<div class="globe" aria-hidden="true"><canvas></canvas></div><img class="me2" src="{B}/img/seated.webp" alt="Manuel R. Aragon" width="1000" height="1271" fetchpriority="high">
</div></div></div></section>
<section class="scr libscr" id="books"><div class="wrap"><div class="lhead rv"><div class="k">The library</div><h2 class="ttl">Books</h2></div>
<div class="lib"><div class="cabw"><span class="lhint"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 11V5a2 2 0 0 1 4 0v6"/><path d="M13 9.5a2 2 0 0 1 4 0V11"/><path d="M17 10.5a2 2 0 0 1 4 0V15a6 6 0 0 1-6 6h-2a6 6 0 0 1-4.8-2.4L5 15.5a2 2 0 0 1 3-2.6L9 14"/></svg><span><span class="hc">Click</span><span class="ht">Tap</span> a book to open</span></span><img class="cabi" src="{B}/img/cabinet2.webp" alt="The Aragon Library" width="1286" height="844"><img class="cabi cabm" src="{B}/img/cabinet2-m.webp" alt="" width="834" height="1158" loading="lazy"><div class="row">{''.join(f'<div class="cell">{b3(BOOKS[j])}</div>' for j in SHELF[:3])}</div><div class="row row2">{''.join(f'<div class="cell">{b3(BOOKS[j])}</div>' for j in SHELF[3:])}</div></div><div class="labels">{''.join(lab(BOOKS[j]) for j in SHELF)}</div></div></div></section>
<section class="scr libscr" id="awards"><div class="wrap"><div class="lib">{aw3("h",True)}</div></div></section>
<section class="scr libscr" id="magazines"><div class="wrap"><div class="lib mlib">{rack()}</div></div></section>{CMSEC}<!--INFOSEC-->

</div>
<div class="hint"><i></i>Scroll</div>
"""
LIBHOME=r"""
#books .lhint{top:auto;bottom:calc(100% + 14px)}
#books .lib{--cw:min(980px,94vw,calc((100svh - 250px)*1.5))!important}#books .cabw{margin-top:50px}
@media(max-width:820px) and (orientation:portrait){#books .lib{--cw:min(80vw,calc((100svh - 230px)*.72))!important}#books .cabw{margin-top:46px}}
@media(max-height:500px){#books .lib{--cw:min(94vw,calc((100svh - 130px)*1.5))!important}#books .cabw{margin-top:0}}

.libscr .wrap{display:flex;flex-direction:column;align-items:center;text-align:center}
.libscr .ttl{max-width:none;margin:6px auto 0}.lhead{margin-bottom:3svh}
.libscr .lib{flex:none;padding:0;width:100%;transition:opacity .7s ease .15s,transform .9s cubic-bezier(.2,.8,.2,1) .15s}
.scr.libscr:not(.on) .lib{opacity:0;transform:translateY(24px)}
@media(max-width:820px){.lhead{margin-bottom:2svh}.libscr .ttl{font-size:28px}}
"""
HOME_JS=r"""<style>html,body{overscroll-behavior:none}</style><script>
const track=document.getElementById('track'),secs=[...track.children],dl=[...document.querySelectorAll('#dots a')],sn=[...document.querySelectorAll('#secnav a')],ind=document.getElementById('ind');
function mark(i){sn.forEach((a,k)=>a.classList.toggle('on',k===i));const a=sn[i];if(a){ind.style.width=a.offsetWidth+'px';ind.style.transform=`translateX(${a.offsetLeft}px)`}}
sn.forEach((a,k)=>a.onclick=e=>{e.preventDefault();go(k)});window.__goInfo=()=>go(secs.length-1);window.__secGo=d=>go(cur+d);addEventListener('resize',()=>mark(cur));let cur=0,lock=0,wl=0,armed=true,acc=0,la=0;
function go(i){i=Math.max(0,Math.min(secs.length-1,i));if(i===cur)return;secs[cur].classList.remove('on');cur=i;try{history.replaceState(null,'',i?'/manuel-aragon/'+secs[i].id:'/manuel-aragon/')}catch(e){}document.body.dataset.sec=secs[i].id;secs[i].classList.add('on');if(secs[i].scrollTop)secs[i].scrollTop=0;dl.forEach((d,k)=>d.classList.toggle('on',k===i));mark(i);lock=performance.now()+650}
dl.forEach((d,k)=>{d.onclick=e=>{e.preventDefault();go(k)}});dl[0].classList.add('on');
const inner=e=>{const sc=e.target.closest&&e.target.closest('.scr.on');return sc&&sc.scrollHeight>sc.clientHeight+4&&/auto|scroll/.test(getComputedStyle(sc).overflowY)?sc:null};
addEventListener('wheel',e=>{if(document.body.classList.contains('ov')){e.preventDefault();return}if(e.target.closest&&e.target.closest('.aws')&&Math.abs(e.deltaX)>Math.abs(e.deltaY))return;const sc=inner(e);const d=Math.abs(e.deltaY)>=Math.abs(e.deltaX)?e.deltaY:e.deltaX;
 if(sc){if((d>0&&sc.scrollTop+sc.clientHeight<sc.scrollHeight-2)||(d<0&&sc.scrollTop>1)){wl=0;return}}
 e.preventDefault();const t=performance.now(),gap=t-wl,a=Math.abs(d);wl=t;if(t<lock){la=a;return}if(gap>220||(t>lock&&a>12&&a>la*1.4)){armed=true;acc=0}la=a;if(!armed||t<lock)return;acc+=d;if(Math.abs(acc)<40)return;armed=false;go(cur+(acc>0?1:-1));acc=0},{passive:false});
addEventListener('keydown',e=>{if(document.body.classList.contains('ov'))return;if(['ArrowDown','ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();go(cur+1)}if(['ArrowUp','ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();go(cur-1)}});
let sx=null,sy=0,st0=0;addEventListener('touchstart',e=>{if(e.target.closest('input,textarea,.aws'))return;sx=e.touches[0].clientX;sy=e.touches[0].clientY;const s0=inner(e);st0=s0?s0.scrollTop:0},{passive:true});
addEventListener('touchend',e=>{if(sx===null||document.body.classList.contains('ov')){sx=null;return}const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;sx=null;if(Math.abs(dy)<40||Math.abs(dy)<Math.abs(dx)*1.2||performance.now()<lock-350)return;const sc=inner(e);if(sc){if(dy>0&&sc.scrollTop<=1&&st0<=1)go(cur-1);else if(dy<0&&sc.scrollTop+sc.clientHeight>=sc.scrollHeight-2&&st0+sc.clientHeight>=sc.scrollHeight-2)go(cur+1);return}go(cur+(dy<0?1:-1))});
const hl=document.querySelector('.halo.seat');const hw=()=>hl&&hl.style.setProperty('--hw',hl.offsetWidth+'px');hw();addEventListener('resize',hw);
(()=>{const belt=document.querySelector('.belt');if(!belt)return;const sg=[...belt.querySelectorAll('.sg')],N=sg.length,NAMES=__BELTNAMES__;
const draw=()=>{const sw=sg[0].getBoundingClientRect().width||sg[0].offsetWidth;const bh=sg[0].offsetHeight;if(!bh)return;const step=parseFloat(getComputedStyle(belt).getPropertyValue('--bw'))||0;
 const circ=(parseFloat(getComputedStyle(sg[0]).width)-2)*N,dpr=Math.min(2,devicePixelRatio||1),cv=document.createElement('canvas');cv.width=Math.round(circ*dpr);cv.height=Math.round(bh*dpr);const c=cv.getContext('2d');c.scale(dpr,dpr);
 const g=c.createLinearGradient(0,0,0,bh);g.addColorStop(0,'#16397A');g.addColorStop(.48,'#0B2350');g.addColorStop(1,'#071833');c.fillStyle=g;c.fillRect(0,0,circ,bh);
 c.fillStyle='rgba(255,255,255,.16)';c.fillRect(0,0,circ,1.2);c.fillStyle='rgba(231,201,128,.55)';c.fillRect(0,2.4,circ,.8);c.fillRect(0,bh-3.2,circ,.8);c.fillStyle='rgba(0,0,0,.35)';c.fillRect(0,bh-1.2,circ,1.2);
 const reps=Math.max(1,Math.floor(circ/(NAMES.length*230))),LIST=Array.from({length:reps},()=>NAMES).flat().map(t=>t.toUpperCase());
 let f=Math.round(bh*.3);const ls=.16,minGap=bh*1.1;
 const tw=(t,f)=>{c.font=`700 ${f}px Inter,system-ui,sans-serif`;let w=0;for(const ch of t)w+=c.measureText(ch).width+f*ls;return w-f*ls};
 const tot=f=>LIST.reduce((a,t)=>a+tw(t,f),0);while(f>7&&tot(f)+minGap*LIST.length>circ)f-=.5;
 const ws=LIST.map(t=>tw(t,f)),gap=(circ-ws.reduce((a,b)=>a+b,0))/LIST.length;let x0=gap/2;
 c.textBaseline='middle';
 LIST.forEach((t,k)=>{c.font=`700 ${f}px Inter,system-ui,sans-serif`;c.fillStyle='#E7C980';let x=x0;for(const ch of t){c.fillText(ch,x,bh/2+.5);x+=c.measureText(ch).width+f*ls}
  const sx=x0+ws[k]+gap/2,sy=bh/2,R=bh*.11;c.fillStyle='#C99A45';c.beginPath();for(let a=0;a<8;a++){const rr=a%2?R*.32:R,an=a*Math.PI/4-Math.PI/2;c.lineTo(sx+Math.cos(an)*rr,sy+Math.sin(an)*rr)}c.closePath();c.fill();x0+=ws[k]+gap});
 const url=cv.toDataURL('image/webp',.92);belt.style.setProperty('--tex',`url(${url})`);belt.style.setProperty('--tw',circ+'px');
 const seg=circ/N;sg.forEach((e,k)=>e.style.setProperty('--bx',(1-((N-1-k)*seg)).toFixed(2)+'px'))};
const run=()=>requestAnimationFrame(draw);(document.fonts&&document.fonts.load?document.fonts.load('700 16px Inter').then(run,run):run());let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(draw,200)})})();

secs[0].classList.add('on');document.fonts.ready.then(()=>mark(cur));mark(0);
const pid=location.pathname.replace(/\/+$/,'').split('/').pop()||location.hash.slice(1);const h=pid?secs.findIndex(x=>x.id===pid):-1;if(h>0){secs.forEach(x=>x.style.transition='none');go(h);track.offsetHeight;secs.forEach(x=>x.style.transition='')}
</script>"""
write(f'{ROOT}/index.html',page("Manuel R. Aragon (Manuel Robert Aragon) · Tax Specialist & Author","Official website of Manuel R. Aragon (Manuel Robert Aragon): tax specialist, author of Your Past Is a Lesson, Not a Life Sentence, and founder of Aragon Tax Return Services.",home+HOME_JS.replace('__BELTNAMES__',json.dumps(BELTN[:len(BELTN)//2]))+GLOBE_JS+INTRO_JS.replace('__ACH__',json.dumps([['#1','Global Tax Specialist'],['','Marquis Who\'s Who Inductee'],['','IAOTP Top Tax Specialist'],['','Honorary Doctorate in Finance'],['','Best of Mile High Gold'],['','Global Power Leader · London'],['','Upcoming Entrepreneur · Dubai'],['','Brainz 500 Global']]))+RACK_JS+AW3_JS+bov_js(),HOME_CSS+SHELF_CSS+LIBHOME+RACK_CSS+WALL_CSS+AW3_CSS+NEWS_CSS+BOV_CSS+WSL_CSS+GW_CSS).replace('<footer>','<footer style="display:none">').replace(NAVHTML,SECNAV))

# ---------------- rooms: one screen, swipe sideways ----------------
ROOM_CSS=r"""
:root{--rv:calc(100svh - 330px)}
html,body{height:100%;overflow:hidden}
body{display:flex;flex-direction:column}
footer{display:none}
.room{flex:1;display:flex;flex-direction:column;min-height:0}
.room>.wrap{width:100%}
.phead{padding:26px 0 8px}
.phead h1{font-size:clamp(30px,4vw,52px);letter-spacing:-.02em}
.stripw{position:relative;flex:1;min-height:0;display:flex}
.strip{flex:1;display:flex;align-items:center;gap:28px;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scroll-behavior:smooth;padding:10px max(28px,calc((100vw - var(--w))/2 + 28px)) 26px;scrollbar-width:none}
.strip::-webkit-scrollbar{display:none}
.it{flex:none;scroll-snap-align:center;display:flex;flex-direction:column;align-items:center;text-align:center;height:100%;justify-content:center}
.it h3{margin:16px 0 0;font-size:18px;line-height:1.25;max-width:240px}
.it .s{margin-top:4px;font-size:13.5px;color:var(--mut)}
.it .ghost,.it .btn,.it .soon{margin-top:12px;padding:9px 16px;font-size:13px}
.soon{display:inline-block;border-radius:var(--rad);font:600 13px var(--sans);color:var(--mut);box-shadow:inset 0 0 0 1px var(--line)}
.arr{position:absolute;top:50%;margin-top:-24px;width:48px;height:48px;border-radius:var(--rad);border:0;cursor:pointer;display:grid;place-items:center;color:var(--navy);background:#fff;box-shadow:inset 0 0 0 1px var(--line),0 8px 20px rgba(11,35,80,.1);z-index:2}
.arr svg{width:20px;height:20px}.arr.l{left:18px}.arr.r{right:18px}
.arr[disabled]{opacity:.35;cursor:default}
@media(max-width:820px){.phead{padding:14px 0 2px}.phead p{display:none}.arr{display:none}.strip{gap:16px;padding:6px 18vw 18px}}
@media(max-height:560px){:root{--rv:calc(100svh - 190px)}.phead p,.backl{display:none!important}.md .hold,.bh{height:var(--rv)!important}.it .mag{--mw:calc((var(--rv) - 30px)*.75)!important}.it .clip{--cw:calc((var(--rv) - 30px)*.75)!important}.bk .book{--bw:calc(var(--rv)*.6)!important}.phead{padding:10px 0 0}.phead .k{display:none}.phead h1{font-size:24px;margin:4px 0 0}.it h3{font-size:15px;margin-top:8px}}
"""
SCRIPT="""<script>const st=document.querySelector('.strip'),L=document.querySelector('.arr.l'),Rb=document.querySelector('.arr.r');
const items=[...st.children];const cur=()=>{const c=st.scrollLeft+st.clientWidth/2;let b=0,d=1e9;items.forEach((x,i)=>{const m=x.offsetLeft+x.offsetWidth/2,dd=Math.abs(m-c);if(dd<d){d=dd;b=i}});return b};
const go=i=>{i=Math.max(0,Math.min(items.length-1,i));const x=items[i];st.scrollTo({left:x.offsetLeft+x.offsetWidth/2-st.clientWidth/2,behavior:'smooth'})};
const upd=()=>{L.disabled=st.scrollLeft<4;Rb.disabled=st.scrollLeft+st.clientWidth>st.scrollWidth-4};st.addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd();
L.onclick=()=>go(cur()-1);Rb.onclick=()=>go(cur()+1);
let lk=0;addEventListener('wheel',e=>{if(Math.abs(e.deltaY)<=Math.abs(e.deltaX))return;e.preventDefault();const t=performance.now();if(t<lk)return;lk=t+350;go(cur()+Math.sign(e.deltaY))},{passive:false});
addEventListener('keydown',e=>{if(['ArrowRight','ArrowDown'].includes(e.key)){e.preventDefault();go(cur()+1)}if(['ArrowLeft','ArrowUp'].includes(e.key)){e.preventDefault();go(cur()-1)}});</script>"""
def room(slug,title,desc,kick,h1,sub,items_html,css):
    body=f"""<main class="room"><div class="wrap"><div class="phead"><div><a class="backl" href="{B}/">{BACK}Home</a><div class="k" style="display:flex;margin-top:16px">{kick}</div><h1>{h1}</h1></div></div></div>
<div class="stripw"><button class="arr l" type="button" aria-label="Previous">{LA}</button><div class="strip">{items_html}</div><button class="arr r" type="button" aria-label="Next">{RA}</button></div></main>{SCRIPT}"""
    write(f'{ROOT}/{slug}/index.html',page(title,desc,body,ROOM_CSS+css,slug))
VH="var(--rv)"
body=f"""<main class="room"><div class="wrap"><div class="phead"><div><a class="backl" href="{B}/">{BACK}Home</a></div></div></div>
<div class="lib">{aw3("p")}</div></main>{AW3_JS}
<script>const X=document.querySelector('.awx');addEventListener('keydown',e=>{{if(['ArrowRight','ArrowDown'].includes(e.key)){{e.preventDefault();X.go(1)}}if(['ArrowLeft','ArrowUp'].includes(e.key)){{e.preventDefault();X.go(-1)}}}});
</script>"""
write(f'{ROOT}/award-room/index.html',page("Awards · Manuel R. Aragon","All awards and honours of Manuel R. Aragon.",body,LIB_CSS+RACK_CSS+WALL_CSS+AW3_CSS+BOV_CSS+WSL_CSS+GW_CSS,'award-room'))

shelf=[BOOKS[j] for j in SHELF]
body=f"""<main class="room"><div class="wrap"><div class="phead"><div><a class="backl" href="{B}/">{BACK}Home</a><div class="k" style="display:flex;margin-top:16px">The library</div><h1>Books</h1></div></div></div>
<div class="lib"><div class="cabw"><span class="lhint"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 11V5a2 2 0 0 1 4 0v6"/><path d="M13 9.5a2 2 0 0 1 4 0V11"/><path d="M17 10.5a2 2 0 0 1 4 0V15a6 6 0 0 1-6 6h-2a6 6 0 0 1-4.8-2.4L5 15.5a2 2 0 0 1 3-2.6L9 14"/></svg><span><span class="hc">Click</span><span class="ht">Tap</span> a book to open</span></span><img class="cabi" src="{B}/img/cabinet2.webp" alt="The Aragon Library" width="1286" height="844"><img class="cabi cabm" src="{B}/img/cabinet2-m.webp" alt="" width="834" height="1158" loading="lazy"><div class="row">{''.join(f'<div class="cell">{b3(b)}</div>' for b in shelf[:3])}</div><div class="row row2">{''.join(f'<div class="cell">{b3(b)}</div>' for b in shelf[3:])}</div></div><div class="labels">{''.join(lab(b) for b in shelf)}</div></div></main>
{bov_js()}"""
write(f'{ROOT}/library/index.html',page("Books · Manuel R. Aragon","Books by Manuel R. Aragon.",body,LIB_CSS+BOV_CSS,'library'))

# ---------------- magazines: front-view rack ----------------
body=f"""<main class="room"><div class="wrap"><div class="phead"><div><a class="backl" href="{B}/">{BACK}Home</a><div class="k" style="display:flex;margin-top:16px">On the cover</div><h1>Magazines</h1></div></div></div>
<div class="lib">{rack()}{RACK_CAP}</div></main>{RACK_JS}
<script>const R=document.querySelector('.crw');
addEventListener('keydown',e=>{{if(['ArrowRight','ArrowDown'].includes(e.key)){{e.preventDefault();R.go(1)}}if(['ArrowLeft','ArrowUp'].includes(e.key)){{e.preventDefault();R.go(-1)}}}});
let lk=0;addEventListener('wheel',e=>{{const t=performance.now();const d=Math.abs(e.deltaY)>Math.abs(e.deltaX)?e.deltaY:e.deltaX;if(t<lk||Math.abs(d)<6)return;lk=t+500;R.go(d>0?1:-1)}},{{passive:true}});
let sx=null;addEventListener('touchstart',e=>{{sx=e.touches[0].clientX}},{{passive:true}});addEventListener('touchend',e=>{{if(sx===null)return;const d=e.changedTouches[0].clientX-sx;sx=null;if(Math.abs(d)>40)R.go(d<0?1:-1)}});</script>"""
write(f'{ROOT}/cover-room/index.html',page("Magazines · Manuel R. Aragon","Magazine covers of Manuel R. Aragon.",body,LIB_CSS+RACK_CSS,'cover-room'))
# ---------------- contact ----------------
CONTACT_CSS=r"""
html,body{height:100%}body{display:flex;flex-direction:column;min-height:100svh}.ctp{flex:1;display:flex;align-items:center;padding:24px 0 40px}
.ctp .wrap{width:100%}.ctg{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.ctp .k{display:block;font:600 12px var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--gold)}
.ctp h1{margin:12px 0 0;font-size:clamp(34px,4.4vw,56px);line-height:1.04}
.ctp p{margin:16px 0 0;max-width:42ch;font:400 16px/1.6 var(--sans);color:var(--mut)}
.ctp .acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
.offs{display:grid;gap:12px}
.off{display:flex;gap:16px;align-items:flex-start;padding:22px;border-radius:var(--rad2);background:#fff;box-shadow:inset 0 0 0 1px var(--line),0 12px 30px rgba(11,35,80,.06)}
.off i{flex:none;width:44px;height:44px;border-radius:var(--rad);display:grid;place-items:center;color:var(--navy);background:var(--bg)}
.off i svg{width:20px;height:20px}
.off b{display:block;font:700 15px var(--sans);color:var(--navy)}
.off span{display:block;margin-top:4px;font:400 14.5px/1.5 var(--sans);color:var(--mut)}
@media(max-width:820px){.ctg{grid-template-columns:1fr;gap:28px}.ctp{align-items:flex-start;padding:20px 0 30px}.ctp p{font-size:15px}.off{padding:16px}}
"""
PIN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>'
CLK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
OFFS=[("Thornton, Colorado","14350 Ivanhoe St, Thornton, CO 80602"),("Houston, Texas","3120 Southwest Freeway 1st Flr, PMB 2003, Houston, TX 77098")]
offs=''.join(f'<div class="off"><i>{PIN}</i><div><b>{e(t)}</b><span>{e(a)}</span></div></div>' for t,a in OFFS)+f'<div class="off"><i>{CLK}</i><div><b>Hours</b><span>Monday to Sunday, 24/7</span></div></div>'
INFO_CSS=r"""
html,body{height:auto!important;overflow:auto!important}body{display:block!important}
.inf{padding-top:28px;padding-bottom:64px}
.inf .k{display:block;font:600 12px var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--gold)}
.ih{text-align:center}.inf .ih .lead{margin:10px auto 0}.inf h1{margin:0;font-size:clamp(32px,4vw,48px);line-height:1.06}
.inf .lead{margin:12px 0 0;max-width:52ch;font:400 16px/1.6 var(--sans);color:var(--mut)}
.ig{display:grid;grid-template-columns:1.35fr 1fr;gap:20px;margin-top:0;align-items:start}
.card{padding:28px;border-radius:var(--rad2);background:#fff;box-shadow:inset 0 0 0 1px var(--line),0 12px 30px rgba(11,35,80,.06)}
.card h2{margin:0;font:700 18px var(--sans);color:var(--navy);letter-spacing:0}
.card .sub{margin:6px 0 0;font:400 14px/1.5 var(--sans);color:var(--mut)}
.cf{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:20px}
.cf label{display:grid;gap:6px;font:600 13px var(--sans);color:var(--ink)}.cf .full{grid-column:1/-1}
.cf input,.cf textarea{width:100%;box-sizing:border-box;padding:12px 14px;border:0;border-radius:var(--rad);background:var(--bg);box-shadow:inset 0 0 0 1px var(--line);font:400 15px var(--sans);color:var(--ink);outline:none;transition:box-shadow .2s}
.cf input:focus,.cf textarea:focus{box-shadow:inset 0 0 0 2px var(--navy)}
.cf textarea{min-height:140px;resize:vertical}
.cf .frow{display:flex;align-items:center;gap:14px;flex-wrap:wrap}.cf button{border:0;cursor:pointer}
.cf .msg{font:500 14px var(--sans);color:var(--mut)}.cf .msg.ok{color:#1F7A4D}.cf .msg.err{color:#B42318}
.hp-f{position:absolute;left:-9999px}
.iside{display:grid;gap:12px}
.off{display:flex;gap:14px;align-items:flex-start;padding:20px}
.off i{flex:none;width:40px;height:40px;border-radius:var(--rad);display:grid;place-items:center;color:var(--navy);background:var(--bg)}
.off i svg{width:19px;height:19px}
.off b{display:block;font:700 15px var(--sans);color:var(--navy)}
.off span{display:block;margin-top:3px;font:400 14px/1.5 var(--sans);color:var(--mut)}
.pol{margin-top:20px}
.tabs{display:inline-flex;gap:4px;padding:5px;border-radius:var(--rad2);background:var(--bg);box-shadow:inset 0 0 0 1px var(--line)}
.tabs button{border:0;cursor:pointer;padding:9px 16px;border-radius:9px;font:600 14px var(--sans);color:var(--mut);background:none;transition:color .25s,background .25s}
.tabs button.on{color:#fff;background:var(--navy)}
.pols{display:grid;gap:12px;margin-top:20px}.acc{padding:0}.acc summary{list-style:none;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:20px 24px;cursor:pointer;font:700 16px var(--sans);color:var(--navy)}.acc summary::-webkit-details-marker{display:none}.acc summary i{width:10px;height:10px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg) translateY(-3px);transition:transform .25s}.acc[open] summary i{transform:rotate(-135deg) translate(-2px,-2px)}.acc .pane{padding:0 24px 22px}
.pane{display:block;margin-top:0;font:400 15px/1.7 var(--sans);color:var(--ink);max-width:78ch}.pane.on{display:block}
.pane h3{margin:22px 0 6px;font:700 15px var(--sans);color:var(--navy);letter-spacing:0}.pane h3:first-child{margin-top:0}
.pane p{margin:0 0 10px}.pane .up{font-size:13px;color:var(--mut)}
@media(max-width:820px){.inf{padding-top:18px;padding-bottom:40px}.ig{grid-template-columns:1fr}.card{padding:20px}.cf{grid-template-columns:1fr}.tabs{display:flex}.tabs button{flex:1}}
"""
PRIV="""<h3>Overview</h3><p>This website shares information about Manuel R. Aragon: his books, awards and magazine features. It has no accounts or sign-up.</p>
<h3>Contact form</h3><p>When you send a message, we receive your name, email address and message so we can reply. Messages are delivered by email through FormSubmit, a third-party form service. We use these details only to respond to you and do not sell or share them.</p>
<h3>Information we collect</h3><p>Apart from messages you choose to send, we do not ask for or store personal information. We do not use advertising or analytics tools, and we do not set tracking cookies.</p>
<h3>Hosting</h3><p>The site is served through Cloudflare. Like any web host, Cloudflare may process technical data such as your IP address and browser type for security and reliability, under its own privacy policy.</p>
<h3>Book page</h3><p>The book page for <i>Your Past Is a Lesson, Not a Life Sentence</i> saves your reading position and zoom level in your own browser. That data stays on your device. The purchase page loads fonts from Google Fonts, which may receive your IP address.</p>
<h3>Links to other sites</h3><p>This site links to magazines, retailers and other websites. We are not responsible for how those sites handle your information.</p>
<h3>Changes</h3><p>We may update this policy from time to time. The date below shows the latest version.</p><p class="up">Last updated: December 8, 2026</p>"""
TERMS="""<h3>Use of this site</h3><p>The content on this site is provided for general information about Manuel R. Aragon and his work. You may browse and share links to it for personal, non-commercial use.</p>
<h3>Not professional advice</h3><p>Nothing on this site is tax, legal or financial advice. For advice about your situation, contact a qualified professional.</p>
<h3>Content and trademarks</h3><p>Text and design on this site belong to Manuel R. Aragon unless stated otherwise. Magazine covers, award marks, logos and publication names belong to their respective owners and appear here to show recognition received.</p>
<h3>External links</h3><p>Links to other websites are provided for convenience. We do not control those sites and are not responsible for their content.</p>
<h3>No warranty</h3><p>We aim to keep information accurate and current, but the site is provided as is, without guarantees of any kind.</p>
<h3>Changes</h3><p>These terms may change from time to time. Continued use of the site means you accept the current version.</p><p class="up">Last updated: December 8, 2026</p>"""
FORM_TO="__CONTACT_EMAIL__"
offs=''.join(f'<div class="card off"><i>{PIN}</i><div><b>{e(t)}</b><span>{e(a)}</span></div></div>' for t,a in OFFS)+f'<div class="card off"><i>{CLK}</i><div><b>Hours</b><span>Monday to Sunday, 24/7</span></div></div>'
body=f"""<main class="inf"><div class="wrap">
<div class="ig"><div class="card"><h2>Send a message</h2><p class="sub">All fields are required.</p>
<form class="cf" id="cf" novalidate><input class="hp-f" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
<label>Name<input name="name" autocomplete="name" required></label><label>Email<input name="email" type="email" autocomplete="email" required></label>
<label class="full">Subject<input name="_subject" required></label><label class="full">Message<textarea name="message" required></textarea></label>
<div class="frow full"><button class="btn" type="submit">Send message{ARR}</button><span class="msg" role="status"></span></div></form></div>
<div class="iside">{offs}</div></div>
<div class="pols" id="policies"><details class="card acc" id="privacy"><summary>Privacy policy<i></i></summary><div class="pane">{PRIV}</div></details><details class="card acc" id="terms"><summary>Terms of use<i></i></summary><div class="pane">{TERMS}</div></details></div>
</div></main>
<script>(()=>{{const h=location.hash.slice(1);if(h==='privacy'||h==='terms'){{const d=document.getElementById(h);d.open=true;d.scrollIntoView()}}
const f=document.getElementById('cf'),m=f.querySelector('.msg'),btn=f.querySelector('button');
f.addEventListener('submit',async ev=>{{ev.preventDefault();if(!f.checkValidity()){{m.className='msg err';m.textContent='Please fill in every field with a valid email.';return}}
btn.disabled=true;m.className='msg';m.textContent='Sending…';const d=Object.fromEntries(new FormData(f));d._template='table';d._captcha='false';
try{{const r=await fetch('https://formsubmit.co/ajax/{FORM_TO}',{{method:'POST',headers:{{'Content-Type':'application/json',Accept:'application/json'}},body:JSON.stringify(d)}});const j=await r.json().catch(()=>({{}}));if(!r.ok||String(j.success)==='false')throw 0;f.reset();m.className='msg ok';m.textContent='Thank you. Your message has been sent.'}}catch(e){{m.className='msg err';m.textContent='Sorry, the message could not be sent. Please try again.'}}btn.disabled=false}})}})()</script>"""

_offs=''.join(f'<div><b>{e(t)}</b><span>{e(a)}</span></div>' for t,a in OFFS)
PAPER_HTML=f"""<div class="desk"><div class="sheet main"><div class="lh"><h2>Send a message</h2></div>
<form class="cf" id="cf" novalidate><input class="hp-f" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
<label>Name<input name="name" autocomplete="name" required></label><label>Email<input name="email" type="email" autocomplete="email" required></label>
<label class="full">Subject<input name="_subject" required></label><label class="full">Message<textarea name="message" required rows="4"></textarea></label>
<div class="frow full"><button class="btn" type="submit">Send message{ARR}</button><span class="msg" role="status"></span></div></form><img class="pen penm" src="/manuel-aragon/img/pen.webp" alt="" width="900" height="282" loading="lazy">
</div><div class="sheet slip"><div class="ofs">{_offs}<div><b>Hours</b><span>Monday to Sunday, 24/7</span></div></div>
<div class="pl"><button type="button" data-p="privacy">Privacy policy</button><button type="button" data-p="terms">Terms of use</button></div></div>
<img class="pen" src="/manuel-aragon/img/pen.webp" alt="" width="900" height="282" loading="lazy"></div>
<div class="polov" id="polov" hidden><div class="sheet ps"><button class="x" type="button" aria-label="Close"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg></button>
<div class="pc" data-p="privacy"><h2>Privacy policy</h2>{PRIV}</div><div class="pc" data-p="terms"><h2>Terms of use</h2>{TERMS}</div></div></div>"""
PAPER_CSS=r"""
@font-face{font-family:'EB Garamond';font-style:normal;font-weight:400;font-display:swap;src:url(/manuel-aragon/fonts/eb-garamond-latin-400-normal.woff2) format('woff2')}@font-face{font-family:'EB Garamond';font-style:italic;font-weight:400;font-display:swap;src:url(/manuel-aragon/fonts/eb-garamond-latin-400-italic.woff2) format('woff2')}@font-face{font-family:'EB Garamond';font-style:normal;font-weight:500;font-display:swap;src:url(/manuel-aragon/fonts/eb-garamond-latin-500-normal.woff2) format('woff2')}@font-face{font-family:'EB Garamond';font-style:normal;font-weight:600;font-display:swap;src:url(/manuel-aragon/fonts/eb-garamond-latin-600-normal.woff2) format('woff2')}@font-face{font-family:Caveat;font-weight:500;font-display:swap;src:url(/manuel-aragon/fonts/caveat-latin-500-normal.woff2) format('woff2')}
#info{background:radial-gradient(ellipse 70% 60% at 50% 38%,rgba(255,190,120,.10),transparent 60%),radial-gradient(ellipse 120% 100% at 50% 45%,transparent 45%,rgba(10,3,0,.55) 100%),#2A1206 url(/manuel-aragon/img/desk.webp) center/cover no-repeat;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;align-items:flex-start;padding:84px 0 0}
body[data-sec=info] .hint{opacity:0}
#info .desk{position:relative;width:min(620px,calc(100vw - 24px));margin:auto;padding:12px 0 32px}
.sheet{border:34px solid transparent;border-image:url(/manuel-aragon/img/paper.webp) 70 fill / 34px stretch;color:#2B2118;position:relative}
#info .sheet{padding:18px 30px 10px;filter:drop-shadow(0 2px 2px rgba(0,0,0,.35)) drop-shadow(0 24px 28px rgba(0,0,0,.45))}
#info .main{z-index:2;transform:rotate(-.6deg)}
#info .main::after,#info .slip::after{content:"";position:absolute;inset:-9px;pointer-events:none;background:linear-gradient(118deg,rgba(255,250,235,.22) 0%,transparent 38%,transparent 62%,rgba(70,35,5,.13) 100%);mix-blend-mode:soft-light}
#info .slip{z-index:1;width:92%;margin:-46px auto 0;padding:56px 26px 6px;transform:rotate(1.1deg) translateX(8px)}
#info .slip .ofs{position:relative}#info .slip .pl{position:relative}
#info .lh h2{margin:0}
.lh{text-align:center;padding:4px 0 18px;border-bottom:1px solid rgba(90,62,30,.22)}
.lh span{font:600 11px var(--sans);letter-spacing:.2em;text-transform:uppercase;color:#9A7A45}
.lh h2{margin:8px 0 0;font:700 30px/1.1 'Playfair Display',Georgia,serif;color:#1F1710;letter-spacing:-.01em}
#info .cf{display:grid;grid-template-columns:1fr 1fr;gap:18px 22px;margin-top:20px}
#info .cf label{display:grid;gap:2px;font:600 11px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:#8A7354}#info .cf .full{grid-column:1/-1}
#info .cf input,#info .cf textarea{width:100%;box-sizing:border-box;border:0;border-radius:0;background:transparent;padding:6px 0;box-shadow:inset 0 -1px 0 rgba(70,48,22,.45);font:italic 400 18px 'Playfair Display',Georgia,serif;color:#1F1710;outline:none;transition:box-shadow .2s}
#info .cf input:focus,#info .cf textarea:focus{box-shadow:inset 0 -2px 0 var(--navy)}
#info .cf textarea{resize:none;line-height:30px;padding:0;background:repeating-linear-gradient(transparent 0 29px,rgba(70,48,22,.3) 29px 30px);box-shadow:none;height:120px}
#info .cf .frow{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:4px}#info .cf button{border:0;cursor:pointer}
#info .cf .msg{font:500 14px var(--sans);color:#7A6A55}#info .cf .msg.ok{color:#1F7A4D}#info .cf .msg.err{color:#B42318}
.hp-f{position:absolute;left:-9999px}
.ofs{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;font:400 12.5px/1.45 var(--sans);color:#6B5A44}
.ofs b{display:block;font:700 13.5px 'Playfair Display',Georgia,serif;color:#2B2118;margin-bottom:2px}
.pl{display:flex;justify-content:center;gap:22px;margin-top:16px}
.pl button{border:0;background:none;padding:2px 0;cursor:pointer;font:500 12.5px var(--sans);color:#6B5A44;text-decoration:underline;text-underline-offset:3px;text-decoration-color:rgba(107,90,68,.4)}.pl button:hover{color:var(--navy)}
#info .main{container-type:inline-size;--pe:25px}#info .desk>.pen{display:none}
#info .main .penm{display:block;position:absolute;left:auto;top:auto;right:3%;width:58cqw;height:auto;bottom:calc(-1*var(--pe) - 58cqw*.157);transform:rotate(-21deg);transform-origin:50% 50%;mix-blend-mode:normal!important;filter:drop-shadow(2px 3px 1.5px rgba(0,0,0,.35)) drop-shadow(6px 12px 9px rgba(0,0,0,.3));pointer-events:none;z-index:3}
#info .pen{position:absolute;z-index:3;width:300px;height:auto;left:calc(100% - 40px);bottom:90px;transform:rotate(-62deg);transform-origin:0 50%;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.5));pointer-events:none}
.polov{position:fixed;inset:0;z-index:300;display:grid;place-items:center;padding:16px;background:rgba(20,8,2,.55);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}
.polov[hidden]{display:none}
.polov .ps{width:min(680px,100%);max-height:calc(100svh - 32px);overflow-y:auto;box-sizing:border-box;padding:10px 24px 6px;overscroll-behavior:contain}
.polov .pc{display:none;font:400 15px/1.7 var(--sans)}.polov .pc.on{display:block}
.polov h2{margin:0 0 14px;font:700 26px 'Playfair Display',Georgia,serif;color:#1F1710}
.polov h3{margin:20px 0 4px;font:700 16px 'Playfair Display',Georgia,serif;color:#1F1710}.polov p{margin:0 0 8px}.polov .up{font-size:13px;color:#7A6A55}
.polov .x{position:sticky;top:0;float:right;width:38px;height:38px;border:0;border-radius:var(--rad);background:rgba(43,33,24,.08);color:#2B2118;cursor:pointer;display:grid;place-items:center}.polov .x svg{width:18px;height:18px}
@media(max-width:1000px){#info .cf .msg{flex-basis:100%}}
@media(max-width:820px){#info .main{--pe:16px}#info .main .penm{width:68cqw;right:0;bottom:calc(-1*var(--pe) - 68cqw*.157)}#info{padding-top:78px}#info .sheet{padding:10px 8px 4px}#info .slip{padding:40px 10px 2px;width:94%;margin-top:-34px}#info .main{transform:rotate(-.4deg)}.sheet{border-width:22px;border-image-width:22px}#info .cf{grid-template-columns:1fr;gap:16px}.lh h2{font-size:25px}.ofs{grid-template-columns:1fr 1fr}.ofs>div:last-child{grid-column:1/-1}.polov .ps{padding:6px 10px 4px}}

:root{--ink2:#24180F;--pen:#1D2B57;--gar:'EB Garamond',Garamond,Georgia,serif}
#info .sheet,.polov .sheet{font-family:var(--gar);color:var(--ink2)}
#info .sheet *,.polov .sheet *{mix-blend-mode:multiply}
#info .sheet h2,#info .sheet label,#info .sheet b,#info .sheet span,#info .sheet button,.polov .sheet h2,.polov .sheet h3,.polov .sheet p{text-shadow:0 0 .6px rgba(36,24,15,.45)}
#info .lh h2{font:500 36px/1.1 var(--gar);letter-spacing:.005em;color:var(--ink2)}
#info .cf label{font:500 14px var(--gar);letter-spacing:.14em;color:#4E3B28}
#info .cf input,#info .cf textarea{font:500 27px/1 Caveat,cursive;color:var(--pen);padding:2px 0 4px;box-shadow:inset 0 -1px 0 rgba(55,36,18,.42)}
#info .cf textarea{font:500 25px/30px Caveat,cursive;padding:0;box-shadow:none;background:repeating-linear-gradient(transparent 0 29px,rgba(55,36,18,.36) 29px 30px)}
#info .cf input:focus,#info .cf textarea:focus{box-shadow:inset 0 -1px 0 rgba(55,36,18,.7)}#info .cf textarea:focus{box-shadow:none}
#info .cf .btn{background:transparent;color:var(--ink2);box-shadow:inset 0 0 0 1.5px var(--ink2);border-radius:3px;padding:9px 20px;font:600 17px var(--gar);letter-spacing:.04em;transition:background .2s,color .2s}
#info .cf .btn:hover{background:var(--ink2);color:#F3E7CF}#info .cf .btn svg{width:16px;height:16px}
#info .cf .msg{font:italic 400 16px var(--gar);color:#5C4630}
#info .ofs{font:400 14.5px/1.4 var(--gar);color:#3C2C1C}#info .ofs b{font:600 15.5px var(--gar);color:var(--ink2)}
#info .pl button{font:italic 400 15px var(--gar);color:#3C2C1C;text-decoration-color:rgba(60,44,28,.5)}
.polov .pc{font:400 17px/1.6 var(--gar);color:#2B1F14}.polov h2{font:500 32px var(--gar)}.polov h3{font:600 18px var(--gar)}.polov .up{font-style:italic}
@media(max-width:820px){#info .lh h2{font-size:30px}}
"""
PAPER_JS=f"""<script>(()=>{{const ov=document.getElementById('polov');document.body.appendChild(ov);
const show=k=>{{ov.querySelectorAll('.pc').forEach(c=>c.classList.toggle('on',c.dataset.p===k));ov.hidden=false;ov.querySelector('.ps').scrollTop=0}},hide=()=>{{ov.hidden=true}};
document.querySelectorAll('#info .pl button').forEach(b=>b.onclick=()=>show(b.dataset.p));
ov.addEventListener('click',e=>{{if(e.target===ov||e.target.closest('.x'))hide()}});addEventListener('keydown',e=>{{if(e.key==='Escape')hide()}});
['wheel','touchstart','touchmove','touchend'].forEach(t=>ov.addEventListener(t,e=>e.stopPropagation(),{{passive:true}}));
const h=location.hash.slice(1);if(h==='privacy'||h==='terms'){{window.__goInfo&&__goInfo();show(h)}}
const f=document.getElementById('cf'),m=f.querySelector('.msg'),btn=f.querySelector('button');
f.addEventListener('submit',async ev=>{{ev.preventDefault();if(!f.checkValidity()){{m.className='msg err';m.textContent='Please fill in every field with a valid email.';return}}
btn.disabled=true;m.className='msg';m.textContent='Sending…';const d=Object.fromEntries(new FormData(f));d._template='table';d._captcha='false';
try{{const r=await fetch('https://formsubmit.co/ajax/{FORM_TO}',{{method:'POST',headers:{{'Content-Type':'application/json',Accept:'application/json'}},body:JSON.stringify(d)}});const j=await r.json().catch(()=>({{}}));if(!r.ok||String(j.success)==='false')throw 0;f.reset();m.className='msg ok';m.textContent='Thank you. Your message has been sent.'}}catch(e){{m.className='msg err';m.textContent='Sorry, the message could not be sent. Please try again.'}}btn.disabled=false}})}})()</script>"""
_bi=body.index('<div class="ig">');_be=body.index('</div></main>');INFO_INNER=body[_bi:_be];INFO_SCRIPT=body[body.index('<script>'):]
_hp=f'{ROOT}/index.html';_h=open(_hp).read()
_sec='<section class="scr infscr" id="info"><style>'+PAPER_CSS+'</style>'+PAPER_HTML+'</section>'
INFO_SCRIPT=PAPER_JS
assert '<!--INFOSEC-->' in _h
_h=_h.replace('<!--INFOSEC-->',_sec).replace('</body>',INFO_SCRIPT+'</body>',1)
_h=_h.replace('<a class="ct" href="/manuel-aragon/info/"','<a class="ct" href="/manuel-aragon/info/" onclick="if(window.__goInfo){event.preventDefault();__goInfo()}"')
open(_hp,'w').write(_h)
os.makedirs(f'{ROOT}/contact',exist_ok=True)
open(f'{ROOT}/contact/index.html','w').write(f'<!doctype html><meta charset="utf-8"><title>Info · Manuel R. Aragon</title><meta http-equiv="refresh" content="0;url={B}/info/"><link rel="canonical" href="{B}/info/"><a href="{B}/info/">Info</a>')
_home=open(f'{ROOT}/index.html').read()
_T={'community':('Community','Reader communities for Manuel R. Aragon (Manuel Robert Aragon)’s books: Your Past Is a Lesson, Not a Life Sentence and The Tax Perspective.'),'books':('Books','Books by Manuel R. Aragon (Manuel Robert Aragon), including Your Past Is a Lesson, Not a Life Sentence and The Tax Perspective.'),'awards':('Awards','Awards and honours of Manuel R. Aragon (Manuel Robert Aragon), including #1 Global Tax Specialist 2026.'),'magazines':('Magazines','Magazine covers and features on Manuel R. Aragon (Manuel Robert Aragon), tax specialist and author.'),'info':('Info','Contact Manuel R. Aragon (Manuel Robert Aragon). Offices in Thornton, Colorado and Houston, Texas.')}
_t0='Manuel R. Aragon (Manuel Robert Aragon) · Tax Specialist &amp; Author';_d0='Official website of Manuel R. Aragon (Manuel Robert Aragon): tax specialist, author of Your Past Is a Lesson, Not a Life Sentence, and founder of Aragon Tax Return Services.'
for _sec in ['books','awards','magazines','community','info']:
    _tt=f'{_T[_sec][0]} · Manuel R. Aragon';_dd=_T[_sec][1]
    _x=_home.replace('https://manuelraragon.com/og.jpg',f'https://manuelraragon.com/og-{_sec}.jpg').replace(f'<title>{_t0}</title>',f'<title>{e(_tt)}</title>').replace(f'content="{_t0}">',f'content="{e(_tt)}">').replace(f'content="{_d0}">',f'content="{e(_dd)}">').replace('content="https://manuelraragon.com/">',f'content="https://manuelraragon.com/{_sec}/">').replace('<link rel="canonical" href="https://manuelraragon.com/">',f'<link rel="canonical" href="https://manuelraragon.com/{_sec}/">')
    _pre={'books':[('cabinet2-m.webp','(max-width:820px) and (orientation:portrait)'),('cabinet2.webp','(min-width:821px), (orientation:landscape)')],'awards':[('aw-iaotp.webp','')],'magazines':[('crate-back.webp',''),('crate-front.webp','')],'info':[('desk.webp',''),('paper.webp',''),('pen.webp','')],'community':[]}[_sec]
    _x=_x.replace('</title>','</title>'+''.join(f'<link rel="preload" as="image" href="{B}/img/{f}" fetchpriority="high"'+(f' media="{m}"' if m else '')+'>' for f,m in _pre),1)
    os.makedirs(f'{ROOT}/{_sec}',exist_ok=True);open(f'{ROOT}/{_sec}/index.html','w').write(_x)
for _slug,_sec in [('library','books'),('award-room','awards'),('cover-room','magazines')]:
    os.makedirs(f'{ROOT}/{_slug}',exist_ok=True)
    open(f'{ROOT}/{_slug}/index.html','w').write(f'<!doctype html><meta charset="utf-8"><title>Manuel R. Aragon</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={B}/{_sec}"><script>location.replace("{B}/{_sec}")</script><a href="{B}/{_sec}">Continue</a>')

# ---------------- private page: covers still missing a link ----------------
_ok='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
_cards=''.join(f'<div class="nc" data-t="{e(m["t"])}"><span class="ci"><img src="{B}/img/{m["img"]}" alt="{e(m["t"])} cover" loading="lazy" decoding="async"><span class="ok">{_ok}</span></span><b>{e(m["t"])}</b><small>{e(m["s"])}</small><input type="url" inputmode="url" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Paste the article link" aria-label="Link for {e(m["t"])}"><div class="er">Paste a full link starting with https://</div></div>' for m in NOLINK)
NL=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="color-scheme" content="only light"><meta name="robots" content="noindex, nofollow">
<title>Magazine links · Manuel R. Aragon</title><link rel="icon" href="/favicon.ico" sizes="any"><link rel="stylesheet" href="/fonts/fonts.css">
<style>
:root{{--navy:#0B2350;--mut:#6B7A93;--sans:Inter,system-ui,-apple-system,"Segoe UI",sans-serif}}
*{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:#F2F5FA;color:var(--navy);font:500 15px/1.5 var(--sans);-webkit-font-smoothing:antialiased}}
.nl{{max-width:1080px;margin:0 auto;padding:44px 20px 60px}}
.top{{display:flex;justify-content:space-between;align-items:flex-start;gap:16px}}
.k{{font:700 12px var(--sans);letter-spacing:.16em;text-transform:uppercase;color:#9A7531}}
h1{{margin:8px 0 0;font:800 clamp(26px,4vw,40px)/1.1 var(--sans);letter-spacing:-.025em}}
.lead{{margin:10px 0 0;color:var(--mut);max-width:560px}}
.st{{flex:none;display:inline-flex;align-items:center;gap:7px;height:34px;padding:0 13px;border-radius:10px;background:#fff;border:1px solid #E1E6EF;font:600 13px var(--sans);color:var(--mut);white-space:nowrap}}
.st i{{width:8px;height:8px;border-radius:50%;background:#B8C2D3}}.st.ok i{{background:#2E8B57}}.st.ok{{color:#1F6B43}}.st.busy i{{background:#D9B866;animation:pl 1s infinite}}
@keyframes pl{{50%{{opacity:.3}}}}
.bar{{margin-top:20px;display:flex;align-items:center;gap:12px;font:600 14px var(--sans)}}
.bar .tr{{flex:1;max-width:320px;height:8px;border-radius:4px;background:#E1E6EF;overflow:hidden}}.bar .tr i{{display:block;height:100%;width:0;background:linear-gradient(90deg,#D9B866,#B8862F);transition:width .4s}}
.ng{{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:30px 20px;margin-top:28px}}
.ci{{display:block;position:relative;aspect-ratio:3/4;border-radius:2px 4px 4px 2px;overflow:hidden;background:#E5E9F0;box-shadow:0 1px 2px rgba(11,35,80,.08),0 14px 28px -10px rgba(11,35,80,.3)}}
.ci img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 0}}
.ok{{position:absolute;top:8px;right:8px;width:28px;height:28px;border-radius:50%;background:#2E8B57;color:#fff;display:grid;place-items:center;opacity:0;transform:scale(.6);transition:all .3s cubic-bezier(.3,1.5,.5,1)}}
.ok svg{{width:16px;height:16px}}.nc.done .ok{{opacity:1;transform:none}}
.nc b{{display:block;margin-top:10px;font:700 15px/1.25 var(--sans)}}
.nc small{{display:block;font:500 12.5px var(--sans);color:var(--mut);margin-top:2px}}
.nc input{{display:block;width:100%;margin-top:10px;height:46px;padding:0 12px;border-radius:10px;border:1.5px solid #D5DBE5;background:#fff;font:500 16px var(--sans);color:var(--navy);outline:none;transition:border-color .2s,box-shadow .2s}}
.nc input:focus{{border-color:#B8862F;box-shadow:0 0 0 4px rgba(217,184,102,.25)}}
.nc.done input{{border-color:#2E8B57}}
.er{{display:none;font:500 12px var(--sans);color:#C2553A;margin-top:5px}}.nc.bad .er{{display:block}}.nc.bad input{{border-color:#C2553A}}
@media(max-width:640px){{.nl{{padding-top:28px}}.top{{flex-direction:column}}.ng{{grid-template-columns:1fr 1fr;gap:24px 12px}}.nc b{{font-size:14px}}.nc input{{height:44px;font-size:16px;padding:0 10px}}}}
</style></head><body>
<main class="nl"><div class="top"><div><div class="k">Magazine covers</div><h1>Add the link for each cover</h1><p class="lead">Paste the article link under each cover. Everything saves by itself, so you can leave and come back anytime.</p></div><span class="st" id="st"><i></i><span>Saved</span></span></div>
<div class="bar"><div class="tr"><i id="pr"></i></div><span id="pc">0 of {len(NOLINK)} added</span></div>
<div class="ng">{_cards}</div></main>
<script>(()=>{{const K='ma-cover-links',API='/api/cover-links',C=[...document.querySelectorAll('.nc')],N=C.length,st=document.getElementById('st');let S={{}};try{{S=JSON.parse(localStorage.getItem(K)||'{{}}')}}catch(e){{}}
const ok=v=>/^https?:\\/\\/[^\\s.]+\\.[^\\s]+$/i.test(v);
const show=(c,t)=>{{st.className='st '+c;st.lastChild.textContent=t}};
const upd=()=>{{let n=0;C.forEach(c=>{{const v=c.querySelector('input').value.trim();c.classList.toggle('done',ok(v));c.classList.toggle('bad',!!v&&!ok(v));if(ok(v))n++}});document.getElementById('pc').textContent=n+' of '+N+' added';document.getElementById('pr').style.width=(n/N*100)+'%'}};
const fill=()=>C.forEach(c=>{{const i=c.querySelector('input');if(document.activeElement!==i)i.value=S[c.dataset.t]||''}});
const local=()=>{{try{{localStorage.setItem(K,JSON.stringify(S))}}catch(e){{}}}};
let tm=null,q={{}};
const push=async()=>{{const body=q;q={{}};try{{const r=await fetch(API,{{method:'POST',headers:{{'content-type':'application/json'}},body:JSON.stringify(body)}});if(!r.ok)throw 0;show('ok','Saved')}}catch(e){{Object.assign(q,body);show('ok','Saved on this device')}}}};
C.forEach(c=>{{const i=c.querySelector('input'),t=c.dataset.t;
 const save=()=>{{const v=i.value.trim();if(v&&!ok(v)){{upd();return}}if((S[t]||'')===v)return;S[t]=v;local();q[t]=v;upd();show('busy','Saving…');clearTimeout(tm);tm=setTimeout(push,500)}};
 i.addEventListener('input',()=>{{upd();clearTimeout(i._t);i._t=setTimeout(save,700)}});i.addEventListener('change',save);i.addEventListener('blur',save);
 i.addEventListener('paste',()=>setTimeout(save,50))}});
addEventListener('pagehide',()=>{{if(Object.keys(q).length&&navigator.sendBeacon)navigator.sendBeacon(API,new Blob([JSON.stringify(q)],{{type:'application/json'}}))}});
fill();upd();
fetch(API,{{cache:'no-store'}}).then(r=>r.ok?r.json():null).then(d=>{{if(!d||!d.links)return;for(const t in d.links)if(d.links[t]&&!S[t])S[t]=d.links[t];local();fill();upd()}}).catch(()=>{{}});
}})()</script></body></html>"""
write(f'{ROOT}/magazine-links/index.html',NL)
open(f'{ROOT}/site.css','w').write(CSS)
print('built')

# --- standalone post-process: serve from domain root, no outside links ---
import shutil
OUT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
for d,_,fs in os.walk(ROOT):
    for f in fs:
        if not f.endswith(('.html','.css')):continue
        src=os.path.join(d,f);t=open(src,encoding='utf-8').read()
        t=t.replace('/manuel-aragon/','/').replace("'/manuel-aragon'","'/'").replace('"/manuel-aragon"','"/"')
        dst=os.path.join(OUT,os.path.relpath(src,ROOT));os.makedirs(os.path.dirname(dst),exist_ok=True);open(dst,'w',encoding='utf-8').write(t)
shutil.rmtree(ROOT,ignore_errors=True)
print('site written')
# cache-bust: give every CSS file a content hash so phones never keep an old style
import hashlib,glob,re
_v={n:hashlib.md5(open(os.path.join(OUT,n),'rb').read()).hexdigest()[:8] for n in ['site.css','fonts/fonts.css']}
for _f in glob.glob(os.path.join(OUT,'**','*.html'),recursive=True):
    if '/tools/' in _f or '/your-past-is-a-lesson/' in _f or '/buy/' in _f:continue
    _t=open(_f,encoding='utf-8').read();_n=_t
    for n,h in _v.items():_n=_n.replace(f'href="/{n}"',f'href="/{n}?v={h}"')
    def _hb(m):
        u=m.group(1);fp=os.path.join(OUT,u.lstrip('/'))
        if not os.path.isfile(fp):return m.group(0)
        return u+'?v='+hashlib.md5(open(fp,'rb').read()).hexdigest()[:8]
    _n=re.sub(r'(?<![\w.])(/(?:img/|og|favicon|apple-touch|icon-)[\w\-/.]*\.(?:webp|png|jpg|jpeg|svg|ico))(?![?\w])',_hb,_n)
    _n=re.sub(r'https://manuelraragon\.com/(og[\w\-]*\.jpg)(?!\?)',lambda m:m.group(0)+'?v='+hashlib.md5(open(os.path.join(OUT,m.group(1)),'rb').read()).hexdigest()[:8],_n)
    if _n!=_t:open(_f,'w',encoding='utf-8').write(_n)

# speed (no visual change): images of the sections that are not open wait until the page has loaded, then all load in the background as before
_PW='<script>addEventListener("load",()=>setTimeout(()=>document.querySelectorAll("img[data-lz]").forEach(i=>{i.loading="eager";i.removeAttribute("data-lz")}),300))</script>'
for _rel,_first in {'index.html':'me','books/index.html':'books','awards/index.html':'awards','magazines/index.html':'magazines','community/index.html':'community','info/index.html':'info'}.items():
    _f=os.path.join(OUT,_rel);_n=open(_f,encoding='utf-8').read()
    _parts=re.split(r'(<section class="scr[^"]*" id="[^"]+")',_n);_out=[_parts[0]]
    for _k in range(1,len(_parts),2):
        _cur=re.search(r'id="([^"]+)"',_parts[_k]).group(1);_body=_parts[_k+1]
        if _cur!=_first:_body=re.sub(r'<img(?![^>]*\bloading=)([^>]*)>',r'<img loading="lazy" data-lz\1>',_body)
        _out+=[_parts[_k],_body]
    _n=''.join(_out).replace('</body>',_PW+'</body>',1)
    open(_f,'w',encoding='utf-8').write(_n)

# SEO: robots.txt and sitemap
_today=__import__('datetime').date.today().isoformat()
open(os.path.join(OUT,'robots.txt'),'w').write("User-agent: *\nAllow: /\nDisallow: /magazine-links/\n\nSitemap: https://manuelraragon.com/sitemap.xml\n")
_urls=['/','/books/','/awards/','/magazines/','/info/','/your-past-is-a-lesson/','/community/','/community/the-tax-perspective/','/community/your-past-is-a-lesson/']
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://manuelraragon.com{u}</loc><lastmod>{_today}</lastmod><priority>{"1.0" if u=="/" else "0.8"}</priority></url>\n' for u in _urls)+'</urlset>\n')
print('seo files written')
