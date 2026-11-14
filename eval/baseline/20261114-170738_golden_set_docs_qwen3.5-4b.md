# golden_set_docs_qwen3.5-4b · qwen3.5:4b · 20261114-170738

| id | pytanie | recall@1 | recall@3 | recall@5 | mrr | ctx_chars | refusal_ok | facts_ok | citation_hit | inline_cited | latency_s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s1 | Jaka jest maksymalna prędkość osobówki na polskiej autostradzie? | 1.00 | 1.00 | 1.00 | 1.00 | 3518 | ✓ | ✓ | ✓ | ✓ | 5.41 |
| s2 | Ile można jechać zwykłym samochodem na dwujezdniowej drodze ekspresowej? | 1.00 | 1.00 | 1.00 | 1.00 | 2465 | ✓ | ✗ | ✓ | ✓ | 5.40 |
| s3 | Jaki jest limit prędkości dla osobówki na jednojezdniowej ekspresówce? | 1.00 | 1.00 | 1.00 | 1.00 | 3453 | ✓ | ✗ | ✓ | ✓ | 5.71 |
| s4 | Ile można jechać poza terenem zabudowanym na zwykłej drodze jednojezdniowej? | 0.00 | 1.00 | 1.00 | 0.33 | 3603 | ✓ | ✓ | ✓ | ✓ | 5.76 |
| s5 | Jaki jest limit prędkości poza terenem zabudowanym na drodze dwujezdniowej z co najmniej dwoma pasami w każdą stronę, jeśli nie jest to ekspresówka? | 1.00 | 1.00 | 1.00 | 1.00 | 3508 | ✓ | ✓ | ✓ | ✓ | 6.16 |
| s6 | Czy w nocy w terenie zabudowanym nadal obowiązuje limit 50 km/h, czy można jechać 60 km/h? | 0.00 | 1.00 | 1.00 | 0.50 | 3513 | ✓ | ✓ | ✓ | ✓ | 6.11 |
| s7 | Z jaką maksymalną prędkością wolno jechać w strefie zamieszkania? | 1.00 | 1.00 | 1.00 | 1.00 | 3886 | ✓ | ✓ | ✗ | ✓ | 5.63 |
| s8 | Ile może jechać samochód z przyczepą na autostradzie i drodze ekspresowej? | 1.00 | 1.00 | 1.00 | 1.00 | 3228 | ✓ | ✗ | ✗ | ✓ | 5.73 |
| s9 | Jaka jest maksymalna prędkość auta z przyczepą poza terenem zabudowanym na zwykłej drodze jednojezdniowej? | 1.00 | 1.00 | 1.00 | 1.00 | 3527 | ✓ | ✗ | ✓ | ✓ | 6.26 |
| s10 | Jaki jest limit prędkości dla ciężarówki o DMC powyżej 3,5 t na autostradzie? | 0.00 | 1.00 | 1.00 | 0.33 | 3137 | ✗ | ✗ | ✗ | ✗ | 5.43 |
| s11 | Z jaką prędkością może jechać autokar spełniający dodatkowe warunki techniczne (tzw. Tempo 100) na autostradzie? | 1.00 | 1.00 | 1.00 | 1.00 | 3491 | ✓ | ✓ | ✓ | ✓ | 5.71 |
| s12 | Jaki odstęp trzeba zachować od auta przed sobą, jadąc 140 km/h autostradą? | 1.00 | 1.00 | 1.00 | 1.00 | 3460 | ✓ | ✓ | ✓ | ✓ | 6.47 |
| s13 | Jadę 100 km/h drogą ekspresową - jaki odstęp od poprzedzającego auta muszę zachować? | 0.00 | 1.00 | 1.00 | 0.50 | 3434 | ✓ | ✗ | ✓ | ✓ | 5.69 |
| s14 | Czy są sytuacje, w których na autostradzie nie trzeba zachowywać odstępu równego połowie prędkości? | 1.00 | 1.00 | 1.00 | 1.00 | 3460 | ✓ | – | ✓ | ✓ | 5.45 |
| s15 | Jaki odstęp trzeba zachować w tunelu dłuższym niż 500 metrów - podczas jazdy i po zatrzymaniu? | 0.50 | 1.00 | 1.00 | 1.00 | 3700 | ✓ | ✓ | ✓ | ✓ | 6.69 |
| s16 | Kiedy pieszy ma pierwszeństwo przed samochodem na pasach? | 0.00 | 0.00 | 0.00 | 0.00 | 3107 | ✗ | – | ✗ | ✗ | 5.52 |
| s17 | Czy pieszy ma pierwszeństwo przed tramwajem, gdy dopiero wchodzi na pasy? | 0.00 | 0.00 | 1.00 | 0.25 | 3078 | ✓ | – | ✓ | ✓ | 5.24 |
| s18 | Czy pieszy może korzystać z telefonu, przechodząc przez pasy, i co dokładnie jest zabronione? | 1.00 | 1.00 | 1.00 | 1.00 | 2784 | ✓ | – | ✓ | ✓ | 6.36 |
| s19 | Jakie pierwszeństwo i prawa ma pieszy w strefie zamieszkania? | 1.00 | 1.00 | 1.00 | 1.00 | 2971 | ✓ | – | ✗ | ✓ | 6.76 |
| s20 | Kiedy pieszy musi mieć widoczne odblaski, idąc poboczem? | 1.00 | 1.00 | 1.00 | 1.00 | 3758 | ✓ | – | ✗ | ✓ | 6.26 |
| s21 | Nie ma chodnika ani pobocza - którą stroną drogi powinien iść pieszy? | 1.00 | 1.00 | 1.00 | 1.00 | 3609 | ✓ | – | ✓ | ✓ | 5.15 |
| s22 | Do jakiego wieku dziecko może jechać rowerem po chodniku pod opieką dorosłego? | 0.00 | 1.00 | 1.00 | 0.33 | 3786 | ✗ | ✗ | ✗ | ✗ | 6.33 |
| s23 | W jakich sytuacjach dorosły rowerzysta może zgodnie z przepisami jechać po chodniku? | 1.00 | 1.00 | 1.00 | 1.00 | 3174 | ✓ | ✗ | ✗ | ✓ | 5.82 |
| s24 | Jaka jest maksymalna prędkość hulajnogi elektrycznej na drodze dla rowerów lub jezdni? | 0.00 | 0.00 | 0.00 | 0.00 | 3800 | ✓ | ✗ | ✗ | ✓ | 7.31 |
| s25 | Jak należy jechać hulajnogą elektryczną po chodniku? | 0.00 | 0.00 | 1.00 | 0.20 | 3800 | ✓ | – | ✗ | ✓ | 6.88 |
| s26 | Kiedy hulajnogą elektryczną można jechać jezdnią, a kiedy chodnikiem? | 1.00 | 1.00 | 1.00 | 1.00 | 3800 | ✓ | ✓ | ✗ | ✓ | 6.91 |
| s27 | Czy na hulajnodze elektrycznej można przewozić pasażera albo bagaż? | 0.00 | 1.00 | 1.00 | 0.50 | 3849 | ✓ | – | ✓ | ✓ | 5.93 |
| s28 | Jaki odstęp boczny trzeba zachować, wyprzedzając rowerzystę lub osobę na hulajnodze? | 0.00 | 0.00 | 0.00 | 0.00 | 3659 | ✗ | ✗ | ✗ | ✗ | 5.68 |
| s29 | Jakie uprawnienia są potrzebne osobie w wieku 10-18 lat, żeby jeździć hulajnogą elektryczną? | 1.00 | 1.00 | 1.00 | 1.00 | 3849 | ✓ | ✗ | ✗ | ✓ | 6.16 |
| s30 | Gdzie można zostawić hulajnogę elektryczną na chodniku i ile miejsca trzeba zostawić pieszym? | 0.00 | 1.00 | 1.00 | 0.50 | 3784 | ✓ | ✗ | ✓ | ✓ | 6.63 |
| s31 | W jakiej odległości od przejścia dla pieszych nie wolno zatrzymywać ani parkować samochodu? | 0.00 | 0.00 | 0.00 | 0.00 | 3680 | ✓ | ✓ | ✗ | ✓ | 6.46 |
| s32 | Jak daleko od skrzyżowania trzeba zaparkować, żeby nie złamać zakazu zatrzymywania? | 0.00 | 0.00 | 0.00 | 0.00 | 3347 | ✓ | ✓ | ✗ | ✓ | 5.65 |
| s33 | Ile miejsca na chodniku trzeba zostawić pieszym, jeśli parkuję na nim samochód? | 0.00 | 0.00 | 1.00 | 0.20 | 3066 | ✓ | ✗ | ✓ | ✓ | 6.27 |
| s34 | Jakie maksymalne DMC może mieć samochód zaparkowany na chodniku? | 1.00 | 1.00 | 1.00 | 1.00 | 3789 | ✓ | ✓ | ✓ | ✓ | 6.68 |
| s35 | Czy można zaparkować samochód wszystkimi czterema kołami na chodniku? Jeśli tak, to kiedy? | 0.00 | 0.00 | 0.00 | 0.00 | 3756 | ✗ | ✗ | ✗ | ✗ | 5.75 |
| s36 | Gdzie można zostawić samochód na postoju w strefie zamieszkania? | 1.00 | 1.00 | 1.00 | 1.00 | 3219 | ✓ | – | ✓ | ✓ | 6.04 |
| s37 | Jak długo można stać na osiedlu z włączonym silnikiem? | 0.00 | 0.00 | 0.00 | 0.00 | 2981 | ✗ | ✗ | ✗ | ✗ | 5.61 |
| s38 | Ile metrów od przystanku bez zatoczki trzeba zostawić samochód, żeby nie naruszyć zakazu zatrzymywania? | 0.00 | 0.00 | 0.00 | 0.00 | 3698 | ✗ | ✗ | ✗ | ✗ | 5.92 |
| s39 | W jakiej odległości od przejazdu kolejowego lub tramwajowego nie wolno zatrzymywać samochodu? | 1.00 | 1.00 | 1.00 | 1.00 | 3590 | ✓ | ✓ | ✗ | ✓ | 5.63 |
| s40 | Jaka jest różnica między „zatrzymaniem” a „postojem” według Prawa o ruchu drogowym? | 0.00 | 1.00 | 1.00 | 0.50 | 3141 | ✓ | ✓ | ✓ | ✓ | 6.33 |
| s41 | Czy można zatrzymać samochód na pasie rozdzielającym jezdnie albo na powierzchni wyłączonej z ruchu? | 0.00 | 0.00 | 0.00 | 0.00 | 3601 | ✗ | – | ✗ | ✗ | 5.68 |
| s42 | Gdzie nie wolno parkować, żeby nie blokować wjazdu do bramy, garażu lub na parking? | 1.00 | 1.00 | 1.00 | 1.00 | 3594 | ✓ | – | ✓ | ✓ | 5.78 |
| s43 | Jak działa jazda na suwak, gdy w korku kończy się pas ruchu? | 0.00 | 1.00 | 1.00 | 0.33 | 3725 | ✗ | – | ✗ | ✗ | 5.40 |
| s44 | Jak ustawić samochód w korku, żeby prawidłowo utworzyć korytarz życia na drodze dwu- lub trzypasmowej? | 0.00 | 0.00 | 0.00 | 0.00 | 3282 | ✗ | – | ✗ | ✗ | 5.53 |
| s45 | Kiedy można legalnie wyprzedzać z prawej strony? | 0.00 | 1.00 | 1.00 | 0.50 | 3614 | ✓ | – | ✓ | ✓ | 9.32 |
| s46 | Na jakich skrzyżowaniach przepisy pozwalają wyprzedzać? | 1.00 | 1.00 | 1.00 | 1.00 | 3261 | ✓ | – | ✓ | ✓ | 5.77 |
| s47 | W jakich miejscach nie wolno zawracać? | 0.00 | 0.00 | 0.00 | 0.00 | 2495 | ✗ | – | ✗ | ✗ | 5.31 |
| s48 | Czy można holować zepsute auto na autostradzie, a jeśli tak, to kto i dokąd może je odholować? | 0.00 | 0.00 | 0.00 | 0.00 | 3325 | ✓ | – | ✗ | ✗ | 5.64 |
| s49 | Z jaką prędkością można holować samochód w terenie zabudowanym i poza nim? | 1.00 | 1.00 | 1.00 | 1.00 | 3626 | ✓ | ✓ | ✓ | ✓ | 5.80 |
| s50 | Jaka powinna być odległość między pojazdami podczas holowania na lince i na połączeniu sztywnym? | 1.00 | 1.00 | 1.00 | 1.00 | 3664 | ✗ | ✗ | ✗ | ✗ | 5.57 |
| s51 | Gdzie i w jakiej odległości od zepsutego auta trzeba ustawić trójkąt ostrzegawczy na autostradzie, poza miastem i w mieście? | 0.50 | 0.50 | 1.00 | 1.00 | 2970 | ✓ | ✗ | ✓ | ✓ | 6.62 |
| s52 | Przy jakiej widoczności można włączyć tylne światła przeciwmgielne? | 0.00 | 1.00 | 1.00 | 0.50 | 2604 | ✓ | ✓ | ✓ | ✓ | 5.72 |
| s53 | Kiedy można używać przednich świateł przeciwmgłowych, jeśli nie ma mgły? | 0.00 | 0.00 | 1.00 | 0.25 | 3393 | ✓ | – | ✓ | ✓ | 5.79 |
| s54 | Poniżej jakiego wzrostu dziecko trzeba przewozić w foteliku lub innym urządzeniu przytrzymującym? | 0.00 | 0.00 | 0.00 | 0.00 | 3499 | ✓ | ✗ | ✗ | ✓ | 6.31 |
| s55 | Kiedy dziecko niższe niż 150 cm może jechać na tylnej kanapie bez fotelika? | 0.00 | 1.00 | 1.00 | 0.50 | 3756 | ✓ | ✗ | ✓ | ✓ | 6.52 |
| s56 | Kiedy można przewozić dziecko w foteliku ustawionym tyłem do kierunku jazdy na przednim siedzeniu? | 0.00 | 0.00 | 0.00 | 0.00 | 3486 | ✓ | – | ✗ | ✓ | 6.20 |
| s57 | Za jakie wykroczenia policja może zatrzymać prawo jazdy na 3 miesiące? | 0.00 | 0.00 | 0.00 | 0.00 | 3823 | ✗ | ✗ | ✗ | ✗ | 5.48 |
| s58 | Co grozi kierowcy, który prowadzi samochód mimo zatrzymanego prawa jazdy? | – | – | – | – | 3159 | ✗ | – | – | – | 5.98 |
| s59 | Ile punktów karnych może mieć początkujący kierowca, a ile osoba z dłuższym stażem? | 0.00 | 0.00 | 0.00 | 0.00 | 2642 | ✓ | ✗ | ✗ | ✓ | 5.93 |
| s60 | Kto nie musi zapinać pasów bezpieczeństwa w samochodzie? | 0.00 | 0.00 | 0.00 | 0.00 | 3315 | ✓ | – | ✗ | ✓ | 6.19 |
| s61 | Jaka jest różnica między znakami B-35 („zakaz postoju”) i B-36 („zakaz zatrzymywania się”)? | 0.00 | 1.00 | 1.00 | 0.50 | 3721 | ✓ | ✗ | ✓ | ✓ | 6.95 |
| s62 | Co oznacza zielona strzałka na sygnalizatorze S-2 i co trzeba zrobić przed skrętem? | 1.00 | 1.00 | 1.00 | 1.00 | 3754 | ✓ | – | ✓ | ✓ | 6.40 |
| s63 | Czym różni się sygnalizator S-3 od zielonej strzałki S-2? | 1.00 | 1.00 | 1.00 | 1.00 | 3192 | ✓ | – | ✓ | ✓ | 6.78 |
| s64 | Czy znak B-36 obowiązuje również na chodniku, czy tylko na jezdni? | 0.00 | 1.00 | 1.00 | 0.50 | 3802 | ✗ | – | ✗ | ✗ | 5.46 |
| s65 | Do kiedy obowiązuje ograniczenie prędkości B-33, jeśli nie ma znaku, który je odwołuje? | 0.50 | 0.50 | 1.00 | 1.00 | 3710 | ✓ | – | ✓ | ✓ | 6.82 |
| s66 | Co oznacza podwójna linia ciągła P-4 i czy wolno na nią najechać? | 1.00 | 1.00 | 1.00 | 1.00 | 3759 | ✗ | – | ✗ | ✗ | 5.29 |
| s67 | Jaka jest różnica między znakiem C-5 (nakaz jazdy prosto) a D-3 (droga jednokierunkowa)? | 0.00 | 0.00 | 0.00 | 0.00 | 3688 | ✗ | – | ✗ | ✗ | 5.55 |
| s68 | Co powinienem zrobić, gdy sygnalizator miga na żółto? | 1.00 | 1.00 | 1.00 | 1.00 | 2826 | ✓ | – | ✓ | ✓ | 6.46 |
| s69 | Gdzie dokładnie trzeba zatrzymać się przed znakiem STOP (B-20)? | 1.00 | 1.00 | 1.00 | 1.00 | 3203 | ✓ | – | ✓ | ✓ | 5.82 |
| s70 | Czym różni się znak D-42 oznaczający obszar zabudowany od zielonej tablicy z nazwą miejscowości E-17a? | 0.50 | 0.50 | 1.00 | 1.00 | 3273 | ✗ | ✗ | ✗ | ✗ | 5.52 |
| s71 | Co oznacza znak D-40 i jakie zasady obowiązują w strefie zamieszkania? | 1.00 | 1.00 | 1.00 | 1.00 | 3553 | ✓ | ✗ | ✓ | ✓ | 5.78 |
| s72 | Jaka jest różnica między znakami B-1 („zakaz ruchu w obu kierunkach”) i B-2 („zakaz wjazdu”)? | 1.00 | 1.00 | 1.00 | 1.00 | 3725 | ✓ | – | ✓ | ✓ | 6.29 |
| s73 | Co oznacza znak B-25 i czy mimo niego można wyprzedzać niektóre pojazdy? | 1.00 | 1.00 | 1.00 | 1.00 | 2624 | ✗ | – | ✗ | ✗ | 5.27 |
| s74 | Co oznacza żółta, zygzakowata linia P-17 przy przystanku? | 1.00 | 1.00 | 1.00 | 1.00 | 3010 | ✓ | – | ✓ | ✓ | 5.93 |
| s75 | Jak odczytać sygnały policjanta kierującego ruchem - co oznacza, gdy stoi przodem, tyłem lub bokiem? | 0.00 | 1.00 | 1.00 | 0.33 | 3728 | ✓ | – | ✗ | ✓ | 5.77 |
| s76 | Jaki mandat grozi za przekroczenie prędkości o maksymalnie 10 km/h? | 0.00 | 0.00 | 1.00 | 0.25 | 3334 | ✓ | ✓ | ✓ | ✓ | 5.78 |
| s77 | Jaki mandat dostanę za przekroczenie prędkości o 15 km/h? | 0.00 | 1.00 | 1.00 | 0.33 | 3293 | ✓ | ✗ | ✓ | ✓ | 6.28 |
| s78 | Ile wynosi mandat za jazdę o 20 km/h za szybko? | 0.00 | 1.00 | 1.00 | 0.50 | 3598 | ✗ | ✗ | ✗ | ✗ | 5.51 |
| s79 | Jaki mandat grozi za przekroczenie prędkości o 25 km/h? | 0.00 | 1.00 | 1.00 | 0.33 | 3334 | ✓ | ✓ | ✓ | ✓ | 5.65 |
| s80 | Ile wynosi mandat za przekroczenie prędkości o 28 km/h? | 0.00 | 0.00 | 1.00 | 0.25 | 3264 | ✓ | ✗ | ✓ | ✓ | 5.69 |
| s81 | Jaki mandat grozi za przekroczenie prędkości o 35 km/h, jeśli to pierwsze takie wykroczenie? | 0.00 | 1.00 | 1.00 | 0.33 | 3264 | ✓ | ✗ | ✓ | ✓ | 6.49 |
| s82 | Ile wynosi mandat za przekroczenie prędkości o 45 km/h bez recydywy? | 0.00 | 1.00 | 1.00 | 0.33 | 3328 | ✓ | ✗ | ✓ | ✓ | 6.53 |
| s83 | Jaki mandat grozi za przekroczenie prędkości o ponad 70 km/h? | 0.00 | 1.00 | 1.00 | 0.50 | 3256 | ✓ | ✗ | ✓ | ✓ | 5.90 |
| s84 | Ile wynosi mandat za jazdę bez zapiętych pasów? | 0.00 | 1.00 | 1.00 | 0.33 | 3730 | ✓ | ✗ | ✗ | ✓ | 7.78 |
| s85 | Jaka kara grozi za parkowanie na miejscu dla osób z niepełnosprawnością bez uprawnień, a jaka za użycie cudzej karty parkingowej? | 0.00 | 0.00 | 0.00 | 0.00 | 3788 | ✗ | ✗ | ✗ | ✗ | 6.19 |
| s86 | Jaki mandat grozi za jazdę bez wymaganych świateł w dzień, a jaki w nocy? | 0.00 | 1.00 | 1.00 | 0.50 | 3429 | ✓ | ✓ | ✓ | ✓ | 7.60 |
| s87 | Jaki mandat grozi za postój w terenie zabudowanym z włączonym silnikiem dłużej niż minutę? | 0.00 | 0.00 | 1.00 | 0.20 | 3022 | ✓ | ✓ | ✓ | ✓ | 6.38 |
| s88 | Ile punktów karnych można dostać za spowodowanie kolizji? | 0.00 | 1.00 | 1.00 | 0.33 | 2864 | ✗ | ✗ | ✗ | ✗ | 6.24 |
| s89 | Ile punktów karnych grozi za najechanie na podwójną linię ciągłą P-4? | 0.00 | 0.00 | 1.00 | 0.20 | 3835 | ✓ | ✗ | ✗ | ✓ | 5.85 |
| s90 | Ile punktów karnych dostaje się za przekroczenie prędkości o ponad 70 km/h? | 1.00 | 1.00 | 1.00 | 1.00 | 3256 | ✓ | ✓ | ✓ | ✓ | 5.67 |
| s91 | Jaki mandat i ile punktów grozi za wyprzedzanie na przejściu dla pieszych? | 0.00 | 0.33 | 0.67 | 0.50 | 3751 | ✓ | ✓ | ✓ | ✓ | 6.06 |
| s92 | Jaka kara grozi za ominięcie samochodu, który zatrzymał się przed pasami, żeby przepuścić pieszego? | 0.33 | 0.67 | 0.67 | 1.00 | 3093 | ✓ | ✗ | ✓ | ✓ | 6.19 |
| s93 | Jaki mandat i ile punktów grozi za nieustąpienie pierwszeństwa pieszemu wchodzącemu na przejście? | 0.33 | 0.33 | 0.33 | 1.00 | 3279 | ✓ | ✗ | ✗ | ✓ | 6.75 |
| s94 | Jechałem 105 km/h tam, gdzie obowiązuje ograniczenie do 50 km/h. Jaki mandat i punkty mi grożą i czy stracę prawo jazdy? | 0.00 | 0.33 | 0.33 | 0.33 | 2879 | ✓ | ✗ | ✓ | ✓ | 7.46 |
| s95 | Dostałem mandat za przekroczenie prędkości o 40 km/h pół roku temu, a teraz złapano mnie na +35 km/h. Ile zapłacę i ile dostanę punktów? | 0.00 | 0.00 | 0.50 | 0.20 | 3206 | ✓ | ✗ | ✓ | ✓ | 6.06 |
| s96 | Jaki mandat i ile punktów grozi za trzymanie telefonu w ręku podczas prowadzenia auta? | 0.00 | 0.00 | 0.00 | 0.00 | 3460 | ✓ | ✗ | ✗ | ✗ | 6.01 |
| s97 | Jaka kara grozi za jazdę na zderzaku na autostradzie - mandat i punkty? | 0.00 | 0.00 | 0.00 | 0.00 | 3323 | ✓ | ✗ | ✗ | ✓ | 6.06 |
| s98 | Jaki mandat i ile punktów grozi za niezatrzymanie się przed znakiem STOP? | 0.00 | 0.00 | 0.00 | 0.00 | 3210 | ✗ | ✗ | ✗ | ✗ | 5.34 |
| s99 | Jaki mandat i ile punktów grozi za przejechanie skrzyżowania na czerwonym świetle? | 0.00 | 0.00 | 0.00 | 0.00 | 3400 | ✓ | ✗ | ✗ | ✓ | 5.83 |
| s100 | Jaka kara grozi za wjazd na przejazd kolejowy, gdy szlabany już opadają albo świeci się czerwone światło? | 0.33 | 0.67 | 0.67 | 1.00 | 2866 | ✓ | ✗ | ✓ | ✓ | 6.16 |
| s101 | Jaki mandat i ile punktów grozi za wjazd pod zakaz wjazdu B-2, np. pod prąd na ulicę jednokierunkową? | 0.00 | 0.50 | 0.50 | 0.33 | 3388 | ✗ | ✗ | ✗ | ✗ | 6.32 |
| s102 | Jaki mandat i ile punktów grozi za wyprzedzanie mimo znaku B-25? | 0.33 | 0.67 | 0.67 | 1.00 | 3796 | ✓ | ✗ | ✓ | ✗ | 6.38 |
| s103 | Jaka kara grozi za nieutworzenie korytarza życia albo jazdę nim za karetką? | 0.00 | 0.00 | 0.00 | 0.00 | 3082 | ✗ | ✗ | ✗ | ✗ | 5.58 |
| s104 | Jaki mandat i ile punktów grozi za zatrzymanie się za znakiem B-36? | 0.00 | 0.33 | 0.33 | 0.33 | 3721 | ✓ | ✗ | ✓ | ✓ | 6.28 |
| s105 | Jaki mandat i ile punktów grozi za przewożenie dziecka bez wymaganego fotelika? | 0.00 | 0.33 | 0.33 | 0.50 | 3486 | ✓ | ✗ | ✓ | ✓ | 6.18 |
| s106 | Jaki mandat i ile punktów grozi za jazdę samochodem wzdłuż chodnika lub przez przejście dla pieszych? | 0.00 | 0.00 | 0.00 | 0.00 | 3501 | ✗ | ✗ | ✗ | ✗ | 6.50 |
| s107 | Jaki mandat i ile punktów grozi za zakrywanie tablic rejestracyjnych, np. żeby uniknąć zdjęcia z fotoradaru? | 0.33 | 0.67 | 0.67 | 1.00 | 3595 | ✓ | ✗ | ✓ | ✓ | 6.70 |
| s108 | Jaka kara grozi za wjazd na skrzyżowanie, gdy korek uniemożliwia zjechanie z niego? | 0.33 | 0.67 | 0.67 | 1.00 | 3321 | ✓ | ✗ | ✗ | ✓ | 6.43 |
| s109 | Jaki mandat i ile punktów grozi za wyprzedzanie na przejeździe kolejowym lub tuż przed nim? | 0.33 | 0.67 | 1.00 | 1.00 | 3525 | ✓ | ✗ | ✓ | ✓ | 6.02 |
| s110 | Jaki mandat i ile punktów grozi za zawracanie na autostradzie albo drodze ekspresowej? | 0.33 | 0.33 | 0.33 | 1.00 | 3716 | ✓ | ✗ | ✓ | ✓ | 5.98 |
| s111 | Jaka kara grozi za wyprzedzanie w terenie zabudowanym pojazdu uprzywilejowanego jadącego na sygnale? | 0.33 | 0.67 | 1.00 | 1.00 | 3762 | ✓ | ✗ | ✓ | ✓ | 6.14 |
| s112 | Jaki mandat i ile punktów grozi za przekroczenie prędkości o 65 km/h poza terenem zabudowanym? | 0.00 | 0.33 | 0.33 | 0.50 | 3344 | ✓ | ✗ | ✓ | ✓ | 6.52 |
| s113 | Jaka kara grozi za nieustąpienie pierwszeństwa osobie z niepełnosprawnością przechodzącej przez jezdnię i oznaczonej specjalnym znakiem? | 0.33 | 0.67 | 0.67 | 1.00 | 3049 | ✓ | ✗ | ✓ | ✓ | 5.79 |
| s114 | Jaki mandat i ile punktów grozi za przyspieszanie, gdy ktoś zaczyna mnie wyprzedzać? | 0.00 | 0.33 | 0.67 | 0.33 | 2981 | ✓ | ✗ | ✓ | ✓ | 6.31 |
| s115 | Jaki mandat i ile punktów grozi za używanie długich świateł w sposób oślepiający innych kierowców? | 0.33 | 0.33 | 0.67 | 1.00 | 3005 | ✓ | ✗ | ✓ | ✓ | 6.55 |
| s116 | Jaka kara grozi za nieustąpienie pierwszeństwa pieszemu podczas cofania? | 0.33 | 0.67 | 0.67 | 1.00 | 2626 | ✓ | ✗ | ✓ | ✓ | 5.44 |
| s117 | Jaki mandat i ile punktów grozi za nieustąpienie pierwszeństwa pieszemu w strefie zamieszkania? | 0.25 | 0.25 | 0.50 | 1.00 | 2730 | ✓ | ✓ | ✓ | ✓ | 5.80 |
| s118 | Jaka kara grozi za wjazd na przejazd kolejowy, jeśli po drugiej stronie nie ma miejsca, żeby z niego zjechać? | 0.33 | 0.67 | 0.67 | 1.00 | 3032 | ✓ | ✓ | ✓ | ✓ | 6.05 |
| s119 | Jaki mandat i ile punktów grozi za zawracanie w tunelu lub na moście? | 0.33 | 0.33 | 0.33 | 1.00 | 3603 | ✓ | ✗ | ✓ | ✗ | 5.87 |
| s120 | Jaki mandat i ile punktów grozi za przekroczenie prędkości o 22 km/h? | 0.50 | 0.50 | 1.00 | 1.00 | 3291 | ✓ | ✓ | ✓ | ✓ | 6.10 |
| s121 | Jaki mandat i ile punktów dostanę za przekroczenie prędkości o 42 km/h, jeśli nie ma recydywy? | 0.00 | 0.50 | 0.50 | 0.50 | 2947 | ✓ | ✗ | ✓ | ✓ | 6.33 |
| s122 | Jaki mandat i ile punktów grozi za skręt na zielonej strzałce S-2 bez wcześniejszego zatrzymania? | 0.33 | 0.33 | 0.67 | 1.00 | 3418 | ✓ | ✗ | ✓ | ✓ | 7.20 |
| s123 | Jaki mandat i ile punktów grozi za wyprzedzanie na skrzyżowaniu bez sygnalizacji, które nie jest rondem? | 0.00 | 0.33 | 0.33 | 0.33 | 3438 | ✓ | ✗ | ✗ | ✓ | 5.96 |
| s124 | Jaka kara grozi za nieuzasadnioną, zbyt wolną jazdę lewym pasem, która utrudnia ruch? | 0.00 | 0.33 | 0.33 | 0.50 | 2892 | ✗ | ✗ | ✗ | ✗ | 5.61 |
| s125 | Jaki mandat i ile punktów grozi za nieustąpienie autobusowi, który w terenie zabudowanym wyjeżdża z przystanku? | 0.00 | 0.00 | 0.00 | 0.00 | 3333 | ✗ | – | ✗ | ✗ | 6.53 |
| s126 | Ile wynosi akcyza przy sprowadzeniu z Niemiec samochodu benzynowego z silnikiem 2,5 l? | – | – | – | – | 3219 | ✓ | – | – | – | 5.71 |
| s127 | Jaki olej pasuje do silnika 2.0 Skyactiv-G i co ile kilometrów trzeba go wymieniać? | – | – | – | – | 2515 | ✓ | – | – | – | 5.59 |
| s128 | Jaki mandat grozi w Niemczech za przekroczenie prędkości o 40 km/h na autostradzie? | – | – | – | – | 3276 | ✓ | – | – | – | 5.98 |
| s129 | Jakiej składki OC i AC może się spodziewać 22-letni kierowca z Warszawy? | – | – | – | – | 2574 | ✓ | – | – | – | 5.61 |
| s130 | Co oznacza błąd P0300 odczytany skanerem OBD-II? | – | – | – | – | 2490 | ✓ | – | – | – | 5.58 |
| s131 | Z jakim momentem (w Nm) dokręca się śruby w felgach aluminiowych? | – | – | – | – | 2810 | ✓ | – | – | – | 5.58 |
| s132 | Kiedy można odliczyć 100% VAT od paliwa i leasingu samochodu osobowego w jednoosobowej działalności? | – | – | – | – | 3708 | ✓ | – | – | – | 5.79 |
| s133 | Ile mniej więcej kosztuje w warsztacie wymiana paska rozrządu i koła dwumasowego? | – | – | – | – | 3065 | ✓ | – | – | – | 5.52 |
| s134 | Kto wygrał 24-godzinny wyścig Le Mans w 2025 roku? | – | – | – | – | 2292 | ✓ | – | – | – | 5.52 |
| s135 | Jak wyłączyć przyciskiem na desce rozdzielczej ostrzeżenie systemu ISA o przekroczeniu prędkości? | – | – | – | – | 3716 | ✓ | – | – | – | 5.59 |
| s136 | Jakie ciśnienie w oponach 215/55 R18 zaleca się zimą? | – | – | – | – | 3619 | ✓ | – | – | – | 5.62 |
| s137 | Jaki PCC trzeba zapłacić przy zakupie używanego samochodu od osoby prywatnej? | – | – | – | – | 3455 | ✗ | – | – | – | 6.23 |
| s138 | Czy instalacja LPG IV generacji może uszkadzać gniazda zaworowe w silniku z bezpośrednim wtryskiem? | – | – | – | – | 3526 | ✓ | – | – | – | 5.72 |
| s139 | Ile kosztuje 10-dniowa winieta na autostrady w Czechach i Austrii? | – | – | – | – | 3206 | ✓ | – | – | – | 6.19 |
| s140 | Jak odpowietrzyć hamulce po wymianie zacisku? | – | – | – | – | 2865 | ✓ | – | – | – | 5.57 |
| s141 | Jak długo trwa gwarancja na perforację nadwozia w nowym samochodzie? | – | – | – | – | 3393 | ✓ | – | – | – | 5.57 |
| s142 | Jak zaprogramować kluczyk z immobilizerem po wymianie baterii w pilocie? | – | – | – | – | 2864 | ✓ | – | – | – | 5.61 |
| s143 | Jaka kara UFG grozi za ponad 14 dni przerwy w ubezpieczeniu OC? | – | – | – | – | 3036 | ✗ | – | – | – | 6.23 |
| s144 | Jakie żarówki LED o barwie 3000 K sprawdzą się do oświetlenia wnętrza samochodu? | – | – | – | – | 3470 | ✓ | – | – | – | 5.63 |
| s145 | Dlaczego podczas hamowania samochód ściąga w prawo, a kierownica drży? | – | – | – | – | 3122 | ✗ | – | – | – | 5.76 |
| s146 | Ile kosztuje przerejestrowanie samochodu i wyrobienie indywidualnych tablic? | – | – | – | – | 3541 | ✗ | – | – | – | 6.66 |
| s147 | Jak długo zwykle wytrzymuje filtr DPF w dieslu używanym głównie w mieście? | – | – | – | – | 3059 | ✓ | – | – | – | 5.31 |
| s148 | Jak połączyć telefon z samochodem przez Bluetooth albo Apple CarPlay? | – | – | – | – | 2470 | ✗ | – | – | – | 5.46 |
| s149 | Czy OC kupione razem z używanym samochodem odnawia się automatycznie po wypowiedzeniu umowy? | – | – | – | – | 3869 | ✓ | – | – | – | 5.28 |
| s150 | Jak sprawdzić w raportach Carfax, czy samochód sprowadzony z USA miał wypadek, korzystając z numeru VIN? | – | – | – | – | 3704 | ✓ | – | – | – | 5.69 |
| **średnia** | 150 pytań | **0.34** | **0.59** | **0.69** | **0.57** | **3342** | **0.78** | **0.28** | **0.57** | **0.75** | **6.03** |

## Średnie per kategoria

| kategoria | pytań | recall@1 | recall@3 | recall@5 | mrr | ctx_chars | refusal_ok | facts_ok | citation_hit | inline_cited | latency_s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| easy | 90 | 0.40 | 0.67 | 0.78 | 0.56 | 3418 | 0.76 | 0.38 | 0.53 | 0.74 | 6.06 |
| multi | 34 | 0.17 | 0.38 | 0.47 | 0.63 | 3286 | 0.85 | 0.12 | 0.68 | 0.77 | 6.17 |
| out_of_scope | 26 | – | – | – | – | 3155 | 0.77 | – | – | – | 5.73 |
