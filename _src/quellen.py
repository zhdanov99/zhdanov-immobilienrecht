# -*- coding: utf-8 -*-
"""Bewertungen und Artikel von anwalt.de, Kennzahlen von Google. Stand: STAND.
Bewertungen: Wortlaut, Initialen und Datum genau wie auf anwalt.de, nichts kürzen oder ändern.
Nur Bewertungen mit 5 Sternen aufnehmen (Wunsch der Kanzlei); der Hinweis st_note in texte.py nennt sie deshalb eine Auswahl.
Google-Rezensionen stehen hier absichtlich nicht im Wortlaut: Google verlangt dafür die Einwilligung der Verfasser
(partnermarketinghub.withgoogle.com/brands/google/use-cases/customer-reviews/). Erlaubt sind Note, Anzahl mit Stand und Link."""
from urllib.parse import quote

STAND = '2026-12-22'
GOOGLE = dict(note='5,0', zahl=8, link='https://www.google.com/maps/place/Zhdanov+Kanzlei/@52.4987274,13.2985326,17z/data=!4m8!3m7!1s0x47a8515440c66fd3:0x24c2f9e82281684f!8m2!3d52.4987274!4d13.2985326!9m1!1b1!16s%2Fg%2F11nvmggnz8')
ANWALT = dict(note='5,0', zahl=17, link='https://www.anwalt.de/michael-zhdanov/bewertungen')
ARTIKEL_ALLE = 'https://www.anwalt.de/michael-zhdanov/rechtstipps'

G = {'miet': dict(de='Mietrecht &amp; Wohnungseigentumsrecht', en='Tenancy and condominium law', ru='Арендное право и собственность на квартиры', pt='Direito do arrendamento e condomínio'),
     'immo': dict(de='Grundstücksrecht &amp; Immobilienrecht', en='Land and real estate law', ru='Земельные участки и недвижимость', pt='Direito fundiário e imobiliário'),
     'zv': dict(de='Zwangsvollstreckungsrecht', en='Enforcement law', ru='Принудительное исполнение', pt='Direito da execução'),
     'allg': dict(de='Allgemeine Rechtsberatung', en='General legal advice', ru='Общая юридическая консультация', pt='Aconselhamento jurídico geral'),
     'gesell': dict(de='Handelsrecht &amp; Gesellschaftsrecht', en='Commercial and corporate law', ru='Торговое и корпоративное право', pt='Direito comercial e societário'),
     'makler': dict(de='Maklerrecht', en='Estate agency law', ru='Право посреднических услуг', pt='Direito da mediação imobiliária'),
     'steuer': dict(de='Steuerrecht', en='Tax law', ru='Налоговое право', pt='Direito fiscal')}

# Initialen, Datum, Gebiet, Seite auf anwalt.de, Text (de = Original, en/ru/pt = unsere Übersetzung)
BEWERTUNGEN = [
    ('L. A.', '2026-08-04', 'miet', 1, dict(
        de='Herr Zhdanov ist ein sehr kompetenter und engagierter Rechtsanwalt. Er arbeitet schnell, zuverlässig und erklärt alles verständlich. Ich habe mich jederzeit gut beraten und bestens vertreten gefühlt. Klare Empfehlung.',
        en='Mr Zhdanov is a very competent and committed lawyer. He works quickly and reliably and explains everything clearly. I felt well advised and very well represented at all times. A clear recommendation.',
        ru='Господин Жданов очень компетентный и увлечённый адвокат. Он работает быстро и надёжно, всё понятно объясняет. Меня всегда хорошо консультировали и отлично представляли. Однозначно рекомендую.',
        pt='O Sr. Zhdanov é um advogado muito competente e dedicado. Trabalha de forma rápida e fiável e explica tudo claramente. Tive sempre bom aconselhamento e excelente representação. Recomendo sem reservas.')),
    ('K. W.', '2026-07-24', 'immo', 1, dict(
        de='kann ich nur weiter empfehlen, befasst sich auch mit absorten Fällen intensiv und günstig',
        en='I can only recommend him, he deals intensively and affordably even with absurd cases',
        ru='могу только порекомендовать, даже абсурдными делами занимается основательно и недорого',
        pt='só posso recomendar, dedica-se a fundo e a bom preço mesmo a casos absurdos')),
    ('M. G.', '2026-07-15', 'immo', 1, dict(
        de='Ich war mit der Beratung sehr zufrieden. Die Kommunikation war klar, die Erklärungen verständlich und mein Anliegen wurde professionell und zügig bearbeitet. Ich fühlte mich jederzeit gut vertreten und kann die Kanzlei uneingeschränkt weiterempfehlen.',
        en='I was very satisfied with the advice. Communication was clear, the explanations were easy to understand and my matter was handled professionally and swiftly. I felt well represented at all times and can recommend the firm without reservation.',
        ru='Консультация мне очень понравилась. Общение было ясным, объяснения понятными, а моим вопросом занимались профессионально и быстро. Меня всё время хорошо представляли, и я без оговорок рекомендую это бюро.',
        pt='O aconselhamento agradou-me muito. A comunicação foi clara, as explicações compreensíveis e o meu assunto foi tratado com profissionalismo e rapidez. Tive sempre boa representação e recomendo o escritório sem reservas.')),
    ('A. R.', '2026-07-02', 'allg', 1, dict(
        de='Klare Aussagen, auch für mich als Laien verständlich',
        en='Clear statements, understandable even for me as a layperson',
        ru='Чёткие ответы, понятные даже мне, человеку без юридического образования',
        pt='Afirmações claras, compreensíveis mesmo para mim, que não sou da área')),
    ('M. E.', '2026-06-27', 'immo', 1, dict(
        de='Herr Zhdanov hat mir sehr professionell mit der Prüfung meines Grundstückskaufvertrages geholfen. Vielen Dank!',
        en='Mr Zhdanov helped me very professionally with the review of my land purchase contract. Many thanks!',
        ru='Господин Жданов очень профессионально помог мне с проверкой договора купли-продажи участка. Большое спасибо!',
        pt='O Sr. Zhdanov ajudou-me de forma muito profissional na revisão do meu contrato de compra de terreno. Muito obrigado!')),
    ('B. K.', '2026-06-19', 'immo', 1, dict(
        de='Herr Rechtsanwalt Zhdanov hat meine Garage zurückgeholt. Ich vermutete immer, dass mir eine Garage gehört, die jahrelang von meinem Nachbarn benutzt wurde. Mit viel Geduld und Professionalität konnte er sie herausfinden und wieder meinem Grundstück zuordnen. Vielen lieben Dank!',
        en='Mr Zhdanov got my garage back. I always suspected that a garage my neighbour had been using for years belonged to me. With a great deal of patience and professionalism he was able to identify it and have it assigned to my property again. Thank you so much!',
        ru='Адвокат Жданов вернул мне гараж. Мне всегда казалось, что гараж, которым годами пользовался сосед, принадлежит мне. С большим терпением и профессионализмом он сумел это выяснить и снова закрепить гараж за моим участком. Огромное спасибо!',
        pt='O Dr. Zhdanov recuperou a minha garagem. Sempre suspeitei que me pertencia uma garagem usada durante anos pelo meu vizinho. Com muita paciência e profissionalismo, conseguiu identificá-la e atribuí-la de novo ao meu terreno. Muito obrigado!')),
    ('P. B.', '2026-06-12', 'zv', 1, dict(
        de='Herr Zhdanov hat mich fachkundig beraten und meine Interessen im Rahmen einer Zwangsvollstreckungsmaßnahme erfolgreich durchgesetzt. Vielen herzlichen Dank für die hervorragende Unterstützung!',
        en='Mr Zhdanov gave me expert advice and successfully asserted my interests in an enforcement matter. Thank you very much for the excellent support!',
        ru='Господин Жданов квалифицированно проконсультировал меня и успешно отстоял мои интересы в деле о принудительном исполнении. Сердечное спасибо за отличную поддержку!',
        pt='O Sr. Zhdanov aconselhou-me com competência e defendeu com êxito os meus interesses num processo de execução. Muito obrigado pelo excelente apoio!')),
    ('S. G.', '2026-06-10', 'miet', 1, dict(
        de='Sehr geduldig, sehr kulant und fachlich sehr stark.',
        en='Very patient, very accommodating and professionally very strong.',
        ru='Очень терпеливый, очень отзывчивый и очень сильный специалист.',
        pt='Muito paciente, muito compreensivo e tecnicamente muito forte.')),
    ('R. M.', '2026-03-15', 'gesell', 2, dict(
        de='Herr RA Zhdanov hat unsere Firmengründung begleitet und berät uns seitdem regelmäßig bei gesellschaftsrechtlichen Fragen. Wir sind sehr zufrieden mit seiner professionellen Herangehensweise sowie seiner stets schnellen und fundierten Unterstützung. Eine klare Weiterempfehlung.',
        en='Mr Zhdanov supported us in founding our company and has advised us regularly on corporate law matters ever since. We are very satisfied with his professional approach and his consistently fast and well-founded support. A clear recommendation.',
        ru='Адвокат Жданов сопровождал создание нашей фирмы и с тех пор регулярно консультирует нас по вопросам корпоративного права. Мы очень довольны его профессиональным подходом и неизменно быстрой и основательной поддержкой. Однозначно рекомендуем.',
        pt='O Dr. Zhdanov acompanhou a constituição da nossa empresa e desde então aconselha-nos regularmente em questões de direito societário. Estamos muito satisfeitos com a sua abordagem profissional e com o seu apoio sempre rápido e fundamentado. Recomendamos sem hesitar.')),
    ('L. P.', '2026-02-26', 'immo', 2, dict(
        de='Herr Zhdanov ist ein kompetenter und zuverlässiger Rechtsanwalt. Die Beratung war verständlich und professionell, mein Anliegen wurde schnell und sorgfältig bearbeitet. Klare Empfehlung.',
        en='Mr Zhdanov is a competent and reliable lawyer. The advice was clear and professional, and my matter was handled quickly and carefully. A clear recommendation.',
        ru='Господин Жданов компетентный и надёжный адвокат. Консультация была понятной и профессиональной, моим вопросом занимались быстро и тщательно. Однозначно рекомендую.',
        pt='O Sr. Zhdanov é um advogado competente e fiável. O aconselhamento foi claro e profissional, e o meu assunto foi tratado com rapidez e cuidado. Recomendo sem reservas.')),
    ('N. K.', '2026-02-26', 'immo', 2, dict(
        de='Herr Zhdanov hat mir sehr schnell und professionell bei meinem Anliegen geholfen. Die Kommunikation verlief reibungslos.',
        en='Mr Zhdanov helped me with my matter very quickly and professionally. Communication went smoothly.',
        ru='Господин Жданов очень быстро и профессионально помог мне с моим вопросом. Общение прошло гладко.',
        pt='O Sr. Zhdanov ajudou-me no meu assunto de forma muito rápida e profissional. A comunicação decorreu sem problemas.')),
    ('S. Q.', '2026-02-25', 'allg', 2, dict(
        de='Super sympathischer und kompetenter Rechtsanwalt. Er ist sehr zuverlässig und hat uns sehr gut beraten. Gerne wieder!',
        en='A really likeable and competent lawyer. He is very reliable and advised us very well. Happy to come back!',
        ru='Очень приятный и компетентный адвокат. Он очень надёжен и отлично нас проконсультировал. С удовольствием обратимся снова!',
        pt='Um advogado muito simpático e competente. É muito fiável e aconselhou-nos muito bem. Voltaremos com gosto!')),
]


def original(wer, datum, seite):
    """Springt auf anwalt.de zur Bewertung. Rückt sie dort auf eine andere Seite, öffnet sich die Liste."""
    j, m, t = datum.split('-')
    return ANWALT['link'] + f'?p={seite}#:~:text=' + quote(f'von {wer} am {t}.{m}.{j}')


# Rechtstipps von Rechtsanwalt Michael Zhdanov: Datum der Veröffentlichung, Titel, Gebiet, Adresse
ARTIKEL = [
    ('2026-08-04', 'Beschlussmängel im Wohnungseigentumsrecht (WEG)', 'miet', 'beschlussmaengel-im-wohnungseigentumsrecht-weg-278380'),
    ('2026-08-03', 'Steuerliche Einordnung einer Treuhand', 'steuer', 'steuerliche-einordnung-einer-treuhand-278277'),
    ('2026-07-16', 'Kann ein Maklervertrag über eine Wohnung per E-Mail zustande kommen?', 'makler', 'kann-ein-maklervertrag-ueber-eine-wohnung-per-e-mail-zustande-kommen-276380'),
    ('2026-07-09', 'Immobiliengesellschaften sollten ihre Maklerverträge überprüfen lassen: BGH Urteil vom 21. Mai 2026', 'makler', 'immobiliengesellschaften-sollten-ihre-maklervertraege-ueberpruefen-lassen-bgh-urteil-vom-21-mai-2026-275622'),
    ('2026-07-04', 'Wer zahlt die Maklergebühr beim Immobilienkauf?', 'makler', 'wer-zahlt-die-maklergebuehr-beim-immobilienkauf-274985'),
    ('2026-06-26', 'Unwirksame Mietbefristung und unwirksame Mietverlängerungsklauseln bei Wohnraummietverträgen', 'miet', 'unwirksame-mietbefristung-und-unwirksame-mietverlaengerungsklauseln-bei-wohnraummietvertraegen-274279'),
    ('2026-06-24', 'Grundschuld löschen lassen - das Wichtigste im Überblick', 'immo', 'grundschuld-loeschen-lassen-das-wichtigste-im-ueberblick-273994'),
    ('2026-06-21', 'Schwarzgeldabrede beim Grundstückskauf - aktuelle BGH Rechtsprechung und ein Blick in die Zukunft', 'immo', 'schwarzgeldabrede-beim-grundstueckskauf-273608'),
    ('2026-06-20', 'Schadensersatz wegen verspäteter Wohnungsübergabe – entgangene Mieteinnahmen', 'immo', 'schadensersatz-wegen-verspaeteter-wohnungsuebergabe-entgangene-mieteinnahmen-273573'),
    ('2026-06-18', 'Aufklärungspflichten beim Immobilienverkauf: Was Verkäufer nach dem BGH-Urteil vom 15.09.2023 beachten müssen', 'immo', 'aufklaerungspflichten-beim-immobilienverkauf-was-verkaeufer-nach-dem-bgh-urteil-vom-15-09-2023-beachten-muessen-273393'),
    ('2026-06-17', 'Erbbaurecht beim Grundstückskauf: Chancen, Risiken und wichtige Vertragsklauseln', 'immo', 'erbbaurecht-beim-grundstueckskauf-chancen-risiken-und-wichtige-vertragsklauseln-273335'),
    ('2026-06-15', 'Doppelte Grunderwerbsteuer? BFH verschärft die Anforderungen bei Immobilien-Share-Deals', 'steuer', 'doppelte-grunderwerbsteuer-bfh-verschaerft-die-anforderungen-bei-immobilien-share-deals-273110'),
    ('2026-06-14', 'Was muss beim Wohnungskauf beachtet werden?', 'immo', 'was-muss-beim-wohnungskauf-beachtet-werden-272994'),
    ('2026-04-26', 'Arresthypothek – Vollziehung eines Arrests in der Praxis', 'zv', 'arresthypothek-vollziehung-eines-arrests-in-der-praxis-269103'),
    ('2026-03-13', 'Der Maklervertrag im Immobilienrecht – wann kommt er zustande und was gilt rechtlich?', 'makler', 'der-maklervertrag-im-immobilienrecht-wann-kommt-er-zustande-und-was-gilt-rechtlich-265969'),
]

MONATE = dict(
    en='January February March April May June July August September October November December'.split(),
    ru='января февраля марта апреля мая июня июля августа сентября октября ноября декабря'.split(),
    pt='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split())


def datum(l, d):
    j, m, t = d.split('-')
    if l == 'de':
        return f'{t}.{m}.{j}'
    mon = MONATE[l][int(m) - 1]
    return f'{int(t)} de {mon} de {j}' if l == 'pt' else f'{int(t)} {mon} {j}'
