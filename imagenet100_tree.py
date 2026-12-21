## ImageNet-100 dataset (HypStructure / WordNet)

IMAGENET100_CLASS_COLS = ['stingray',
 'ostrich',
 'jay',
 'water ouzel',
 'spotted salamander',
 'alligator lizard',
 'Komodo dragon',
 'wolf spider',
 'African grey',
 'jacamar',
 'red-breasted merganser',
 'tusker',
 'jellyfish',
 'brain coral',
 'snail',
 'white stork',
 'dowitcher',
 'albatross',
 'beagle',
 'otterhound',
 'Lakeland terrier',
 'giant schnauzer',
 'cocker spaniel',
 'kelpie',
 'miniature pinscher',
 'Samoyed',
 'Cardigan',
 'standard poodle',
 'Egyptian cat',
 'snow leopard',
 'jaguar',
 'ice bear',
 'cockroach',
 'hare',
 'orangutan',
 'gibbon',
 'guenon',
 'colobus',
 'spider monkey',
 'bath towel',
 'bell cote',
 'birdhouse',
 'bookshop',
 'carton',
 'chain saw',
 'chiffonier',
 'cornet',
 'cradle',
 'crate',
 'Crock Pot',
 'desktop computer',
 'dial telephone',
 'dogsled',
 'electric locomotive',
 'flagpole',
 'four-poster',
 'French horn',
 'frying pan',
 'fur coat',
 'gas pump',
 'gong',
 'greenhouse',
 'jeep',
 'ladle',
 'lighter',
 'maillot',
 'marimba',
 'ocarina',
 'overskirt',
 'palace',
 'paper towel',
 'passenger car',
 'pencil sharpener',
 'pickelhaube',
 'pier',
 'piggy bank',
 'pool table',
 'power drill',
 'racer',
 'radio',
 'rifle',
 'sarong',
 'schooner',
 'sewing machine',
 'sliding door',
 'sunglasses',
 'swimming trunks',
 'syringe',
 'theater curtain',
 'tow truck',
 'trimaran',
 'wardrobe',
 'water tower',
 'wreck',
 'crossword puzzle',
 'ice cream',
 'head cabbage',
 'promontory',
 'ballplayer',
 'hen-of-the-woods']

IMAGENET100_TREE = {'root': {'physical entity [n00001930]': {'object [n00002684]': {'whole [n00003553]': {'living thing [n00004258]': {'organism [n00004475]': {'animal [n00015388]': {'chordate [n01466257]': {'vertebrate [n01471682]': {'aquatic vertebrate [n01473806]': {'fish [n02512053]': {'cartilaginous fish [n01480516]': {'elasmobranch [n01482071]': {'ray [n01495701]': ['stingray '
                                                                                                                                                                                                                                                                                                                                                                    '[n01498041]']}}}},
                                                                                                                                                                                                                        'bird [n01503061]': {'ratite [n01517565]': ['ostrich '
                                                                                                                                                                                                                                                                    '[n01518878]'],
                                                                                                                                                                                                                                             'passerine [n01524359]': {'oscine [n01525720]': {'corvine bird [n01578575]': ['jay '
                                                                                                                                                                                                                                                                                                                           '[n01580077]'],
                                                                                                                                                                                                                                                                                              'water ouzel [n01601694]': []}},
                                                                                                                                                                                                                                             'parrot [n01816887]': ['African '
                                                                                                                                                                                                                                                                    'grey '
                                                                                                                                                                                                                                                                    '[n01817953]'],
                                                                                                                                                                                                                                             'piciform bird [n01838038]': ['jacamar '
                                                                                                                                                                                                                                                                           '[n01843065]'],
                                                                                                                                                                                                                                             'aquatic bird [n01844917]': {'waterfowl [n01845132]': {'anseriform bird [n01845477]': {'duck [n01846331]': {'sea duck [n01852861]': {'merganser [n01854415]': ['red-breasted '
                                                                                                                                                                                                                                                                                                                                                                                                            'merganser '
                                                                                                                                                                                                                                                                                                                                                                                                            '[n01855032]']}}}},
                                                                                                                                                                                                                                                                          'wading bird [n02000954]': {'stork [n02002075]': ['white '
                                                                                                                                                                                                                                                                                                                            'stork '
                                                                                                                                                                                                                                                                                                                            '[n02002556]'],
                                                                                                                                                                                                                                                                                                      'shorebird [n02022684]': {'snipe [n02031934]': ['dowitcher '
                                                                                                                                                                                                                                                                                                                                                      '[n02033041]']}},
                                                                                                                                                                                                                                                                          'seabird [n02021795]': {'pelagic bird [n02057731]': ['albatross '
                                                                                                                                                                                                                                                                                                                               '[n02058221]']}}},
                                                                                                                                                                                                                        'amphibian [n01627424]': {'salamander [n01629276]': {'ambystomid [n01632047]': ['spotted '
                                                                                                                                                                                                                                                                                                        'salamander '
                                                                                                                                                                                                                                                                                                        '[n01632458]']}},
                                                                                                                                                                                                                        'reptile [n01661091]': {'diapsid [n01661818]': {'saurian [n01674216]': {'lizard [n01674464]': {'anguid lizard [n01689411]': ['alligator '
                                                                                                                                                                                                                                                                                                                                                     'lizard '
                                                                                                                                                                                                                                                                                                                                                     '[n01689811]'],
                                                                                                                                                                                                                                                                                                                       'monitor [n01694709]': ['Komodo '
                                                                                                                                                                                                                                                                                                                                               'dragon '
                                                                                                                                                                                                                                                                                                                                               '[n01695060]']}}}},
                                                                                                                                                                                                                        'mammal [n01861778]': {'tusker [n01871265]': [],
                                                                                                                                                                                                                                               'placental [n01886756]': {'carnivore [n02075296]': {'feline [n02120997]': {'big cat [n02127808]': ['snow '
                                                                                                                                                                                                                                                                                                                                                  'leopard '
                                                                                                                                                                                                                                                                                                                                                  '[n02128757]',
                                                                                                                                                                                                                                                                                                                                                  'jaguar '
                                                                                                                                                                                                                                                                                                                                                  '[n02128925]']},
                                                                                                                                                                                                                                                                                                   'bear [n02131653]': ['ice '
                                                                                                                                                                                                                                                                                                                        'bear '
                                                                                                                                                                                                                                                                                                                        '[n02134084]']},
                                                                                                                                                                                                                                                                         'lagomorph [n02323449]': {'leporid [n02323902]': ['hare '
                                                                                                                                                                                                                                                                                                                           '[n02326432]']},
                                                                                                                                                                                                                                                                         'primate [n02469914]': {'ape [n02470325]': {'anthropoid ape [n02470899]': {'great ape [n02480153]': ['orangutan '
                                                                                                                                                                                                                                                                                                                                                                              '[n02480495]'],
                                                                                                                                                                                                                                                                                                                                                    'lesser ape [n02483092]': ['gibbon '
                                                                                                                                                                                                                                                                                                                                                                               '[n02483362]']}},
                                                                                                                                                                                                                                                                                                 'monkey [n02484322]': {'Old World monkey [n02484473]': ['guenon '
                                                                                                                                                                                                                                                                                                                                                         '[n02484975]',
                                                                                                                                                                                                                                                                                                                                                         'colobus '
                                                                                                                                                                                                                                                                                                                                                         '[n02488702]'],
                                                                                                                                                                                                                                                                                                                        'New World monkey [n02489589]': ['spider '
                                                                                                                                                                                                                                                                                                                                                         'monkey '
                                                                                                                                                                                                                                                                                                                                                         '[n02493793]']}}}}}},
                                                                                                                                                                    'invertebrate [n01905661]': {'arthropod [n01767661]': {'arachnid [n01769347]': {'spider [n01772222]': ['wolf '
                                                                                                                                                                                                                                                                           'spider '
                                                                                                                                                                                                                                                                           '[n01775062]']},
                                                                                                                                                                                                                           'insect [n02159955]': {'dictyopterous insect [n02232951]': ['cockroach '
                                                                                                                                                                                                                                                                                       '[n02233338]']}},
                                                                                                                                                                                                 'coelenterate [n01909422]': {'jellyfish [n01910747]': [],
                                                                                                                                                                                                                              'anthozoan [n01914163]': {'coral [n01915811]': {'stony coral [n01916925]': ['brain '
                                                                                                                                                                                                                                                                                                          'coral '
                                                                                                                                                                                                                                                                                                          '[n01917289]']}}},
                                                                                                                                                                                                 'mollusk [n01940736]': {'gastropod [n01942177]': ['snail '
                                                                                                                                                                                                                                                   '[n01944390]']}},
                                                                                                                                                                    'domestic animal [n01317541]': {'dog [n02084071]': {'hunting dog [n02087122]': {'hound [n02087551]': ['beagle '
                                                                                                                                                                                                                                                                          '[n02088364]',
                                                                                                                                                                                                                                                                          'otterhound '
                                                                                                                                                                                                                                                                          '[n02091635]'],
                                                                                                                                                                                                                                                    'terrier [n02092468]': {'wirehair [n02095412]': ['Lakeland '
                                                                                                                                                                                                                                                                                                     'terrier '
                                                                                                                                                                                                                                                                                                     '[n02095570]'],
                                                                                                                                                                                                                                                                            'schnauzer [n02096756]': ['giant '
                                                                                                                                                                                                                                                                                                      'schnauzer '
                                                                                                                                                                                                                                                                                                      '[n02097130]']},
                                                                                                                                                                                                                                                    'sporting dog [n02098550]': {'spaniel [n02101108]': ['cocker '
                                                                                                                                                                                                                                                                                                         'spaniel '
                                                                                                                                                                                                                                                                                                         '[n02102318]']}},
                                                                                                                                                                                                                        'working dog [n02103406]': {'shepherd dog [n02104523]': ['kelpie '
                                                                                                                                                                                                                                                                                 '[n02105412]'],
                                                                                                                                                                                                                                                    'watchdog [n02103841]': {'pinscher [n02106966]': ['miniature '
                                                                                                                                                                                                                                                                                                      'pinscher '
                                                                                                                                                                                                                                                                                                      '[n02107312]']}},
                                                                                                                                                                                                                        'spitz [n02111626]': ['Samoyed '
                                                                                                                                                                                                                                              '[n02111889]'],
                                                                                                                                                                                                                        'corgi [n02112826]': ['Cardigan '
                                                                                                                                                                                                                                              '[n02113186]'],
                                                                                                                                                                                                                        'poodle [n02113335]': ['standard '
                                                                                                                                                                                                                                               'poodle '
                                                                                                                                                                                                                                               '[n02113799]']},
                                                                                                                                                                                                    'domestic cat [n02121808]': ['Egyptian '
                                                                                                                                                                                                                                 'cat '
                                                                                                                                                                                                                                 '[n02124075]']}},
                                                                                                                                             'fungus [n12992868]': ['hen-of-the-woods '
                                                                                                                                                                    '[n13052670]']}},
                                                                                       'artifact [n00021939]': {'covering [n03122748]': {'protective covering [n04014297]': {'shelter [n04191943]': ['bell '
                                                                                                                                                                                                     'cote '
                                                                                                                                                                                                     '[n02825657]',
                                                                                                                                                                                                     'birdhouse '
                                                                                                                                                                                                     '[n02843684]'],
                                                                                                                                                                             'shield [n04192858]': {'plate [n03959701]': {'armor plate [n02740764]': {'helmet [n03513376]': ['pickelhaube '
                                                                                                                                                                                                                                                                             '[n03929855]']}}}},
                                                                                                                                         'clothing [n03051540]': {'garment [n03419014]': {'overgarment [n03863923]': {'coat [n03057021]': ['fur '
                                                                                                                                                                                                                                           'coat '
                                                                                                                                                                                                                                           '[n03404251]']},
                                                                                                                                                                                          'swimsuit [n04371563]': ['maillot '
                                                                                                                                                                                                                   '[n03710721]',
                                                                                                                                                                                                                   'swimming '
                                                                                                                                                                                                                   'trunks '
                                                                                                                                                                                                                   '[n04371430]'],
                                                                                                                                                                                          'skirt [n04230808]': ['overskirt '
                                                                                                                                                                                                                '[n03866082]',
                                                                                                                                                                                                                'sarong '
                                                                                                                                                                                                                '[n04136333]']}}},
                                                                                                                'structure [n04341686]': {'establishment [n03297735]': {'place of business [n03953020]': {'mercantile establishment [n03748162]': {'shop [n04202417]': ['bookshop '
                                                                                                                                                                                                                                                                        '[n02871525]']}}},
                                                                                                                                          'building [n02913152]': {'greenhouse [n03457902]': [],
                                                                                                                                                                   'house [n03544360]': {'residence [n04079244]': ['palace '
                                                                                                                                                                                                                   '[n03877845]']}},
                                                                                                                                          'obstruction [n03839993]': {'barrier [n02796623]': {'movable barrier [n03795580]': {'door [n03221720]': ['sliding '
                                                                                                                                                                                                                                                   'door '
                                                                                                                                                                                                                                                   '[n04239074]']}}}},
                                                                                                                'instrumentality [n03575240]': {'container [n03094503]': {'box [n02883344]': ['carton '
                                                                                                                                                                                              '[n02971356]',
                                                                                                                                                                                              'crate '
                                                                                                                                                                                              '[n03127925]'],
                                                                                                                                                                          'wheeled vehicle [n04576211]': {'self-propelled vehicle [n04170037]': {'locomotive [n03684823]': ['electric '
                                                                                                                                                                                                                                                                            'locomotive '
                                                                                                                                                                                                                                                                            '[n03272562]'],
                                                                                                                                                                                                                                                 'motor vehicle [n03791235]': {'car [n02958343]': ['jeep '
                                                                                                                                                                                                                                                                                                   '[n03594945]',
                                                                                                                                                                                                                                                                                                   'racer '
                                                                                                                                                                                                                                                                                                   '[n04037443]'],
                                                                                                                                                                                                                                                                               'truck [n04490091]': ['tow '
                                                                                                                                                                                                                                                                                                     'truck '
                                                                                                                                                                                                                                                                                                     '[n04461696]']}},
                                                                                                                                                                                                          'car [n02959942]': ['passenger '
                                                                                                                                                                                                                              'car '
                                                                                                                                                                                                                              '[n03895866]']},
                                                                                                                                                                          'vessel [n04531098]': {'ladle [n03633091]': [],
                                                                                                                                                                                                 'tank [n04388743]': {'reservoir [n04078574]': ['water '
                                                                                                                                                                                                                                                'tower '
                                                                                                                                                                                                                                                '[n04562935]']}},
                                                                                                                                                                          'savings bank [n04139859]': ['piggy '
                                                                                                                                                                                                       'bank '
                                                                                                                                                                                                       '[n03935335]']},
                                                                                                                                                'device [n03183080]': {'machine [n03699975]': {'power tool [n03997484]': {'power saw [n03996145]': ['chain '
                                                                                                                                                                                                                                                    'saw '
                                                                                                                                                                                                                                                    '[n03000684]'],
                                                                                                                                                                                                                          'power drill [n03995372]': []},
                                                                                                                                                                                               'computer [n03082979]': {'digital computer [n03196324]': {'personal computer [n03918480]': ['desktop '
                                                                                                                                                                                                                                                                                           'computer '
                                                                                                                                                                                                                                                                                           '[n03180011]']}},
                                                                                                                                                                                               'textile machine [n04417180]': ['sewing '
                                                                                                                                                                                                                               'machine '
                                                                                                                                                                                                                               '[n04179913]']},
                                                                                                                                                                       'musical instrument [n03800933]': {'wind instrument [n04586932]': {'brass [n02891788]': ['cornet '
                                                                                                                                                                                                                                                                '[n03110669]',
                                                                                                                                                                                                                                                                'French '
                                                                                                                                                                                                                                                                'horn '
                                                                                                                                                                                                                                                                '[n03394916]'],
                                                                                                                                                                                                                                          'ocarina [n03840681]': []},
                                                                                                                                                                                                          'percussion instrument [n03915437]': ['gong '
                                                                                                                                                                                                                                                '[n03447721]',
                                                                                                                                                                                                                                                'marimba '
                                                                                                                                                                                                                                                '[n03721384]']},
                                                                                                                                                                       'mechanism [n03738472]': {'mechanical device [n03736970]': {'pump [n04021798]': ['gas '
                                                                                                                                                                                                                                                        'pump '
                                                                                                                                                                                                                                                        '[n03425413]']}},
                                                                                                                                                                       'lighter [n03666591]': [],
                                                                                                                                                                       'support [n04359589]': ['pier '
                                                                                                                                                                                               '[n03933933]'],
                                                                                                                                                                       'instrument [n03574816]': {'weapon [n04565375]': {'gun [n03467984]': {'firearm [n03343853]': ['rifle '
                                                                                                                                                                                                                                                                     '[n04090263]']}},
                                                                                                                                                                                                  'optical instrument [n03852280]': {'spectacles [n04272054]': ['sunglasses '
                                                                                                                                                                                                                                                                '[n04356056]']},
                                                                                                                                                                                                  'medical instrument [n03739693]': ['syringe '
                                                                                                                                                                                                                                     '[n04376876]']}},
                                                                                                                                                'furnishing [n03405265]': {'furniture [n03405725]': {'chest of drawers [n03015254]': ['chiffonier '
                                                                                                                                                                                                                                      '[n03016953]'],
                                                                                                                                                                                                     'baby bed [n02766320]': ['cradle '
                                                                                                                                                                                                                              '[n03125729]'],
                                                                                                                                                                                                     'bedroom furniture [n02821943]': {'bed [n02818832]': ['four-poster '
                                                                                                                                                                                                                                                           '[n03388549]']},
                                                                                                                                                                                                     'wardrobe [n04550184]': []},
                                                                                                                                                                           'curtain [n03151077]': ['theater '
                                                                                                                                                                                                   'curtain '
                                                                                                                                                                                                   '[n04418357]']},
                                                                                                                                                'implement [n03563967]': {'utensil [n04516672]': {'kitchen utensil [n03621049]': {'cooking utensil [n03101986]': {'cooker [n03101156]': ['Crock '
                                                                                                                                                                                                                                                                                         'Pot '
                                                                                                                                                                                                                                                                                         '[n03133878]'],
                                                                                                                                                                                                                                                                  'pan [n03880531]': ['frying '
                                                                                                                                                                                                                                                                                      'pan '
                                                                                                                                                                                                                                                                                      '[n03400231]']}}},
                                                                                                                                                                          'stick [n04317420]': {'staff [n04296261]': ['flagpole '
                                                                                                                                                                                                                      '[n03355925]']},
                                                                                                                                                                          'sharpener [n04185071]': ['pencil '
                                                                                                                                                                                                    'sharpener '
                                                                                                                                                                                                    '[n03908714]']},
                                                                                                                                                'equipment [n03294048]': {'electronic equipment [n03278248]': {'telephone [n04401088]': ['dial '
                                                                                                                                                                                                                                         'telephone '
                                                                                                                                                                                                                                         '[n03187595]']},
                                                                                                                                                                          'game equipment [n03414162]': {'pool table [n03982430]': [],
                                                                                                                                                                                                         'game [n03413828]': {'puzzle [n04028315]': ['crossword '
                                                                                                                                                                                                                                                     'puzzle '
                                                                                                                                                                                                                                                     '[n06785654]']}}},
                                                                                                                                                'conveyance [n03100490]': {'vehicle [n04524313]': {'sled [n04235291]': ['dogsled '
                                                                                                                                                                                                                        '[n03218198]'],
                                                                                                                                                                                                   'craft [n03125870]': {'vessel [n04530566]': {'sailing vessel [n04128837]': {'schooner [n04147183]': [],
                                                                                                                                                                                                                                                                               'sailboat [n04128499]': ['trimaran '
                                                                                                                                                                                                                                                                                                        '[n04483307]']},
                                                                                                                                                                                                                                                'ship [n04194289]': ['wreck '
                                                                                                                                                                                                                                                                     '[n04606251]']}}}},
                                                                                                                                                'system [n04377057]': {'communication system [n03078287]': ['radio '
                                                                                                                                                                                                            '[n04041544]']}}}},
                                                                 'part [n03892891]': {'piece [n03932203]': {'piece of cloth [n03932670]': {'towel [n04459362]': ['bath '
                                                                                                                                                                 'towel '
                                                                                                                                                                 '[n02808304]',
                                                                                                                                                                 'paper '
                                                                                                                                                                 'towel '
                                                                                                                                                                 '[n03887697]']}}},
                                                                 'geological formation [n09287968]': {'natural elevation [n09366317]': ['promontory '
                                                                                                                                        '[n09399592]']}},
                                          'matter [n00020827]': {'substance [n00020090]': {'food [n00021265]': {'nutriment [n07570720]': {'course [n07556970]': {'dessert [n07609840]': {'frozen dessert [n07611358]': ['ice '
                                                                                                                                                                                                                        'cream '
                                                                                                                                                                                                                        '[n07614500]']}}}}},
                                                                 'solid [n15046900]': {'food [n07555863]': {'produce [n07705711]': {'vegetable [n07707451]': {'cruciferous vegetable [n07713395]': {'cabbage [n07713895]': ['head '
                                                                                                                                                                                                                            'cabbage '
                                                                                                                                                                                                                            '[n07714571]']}}}}}},
                                          'causal agent [n00007347]': {'person [n00007846]': {'contestant [n09613191]': {'athlete [n09820263]': ['ballplayer '
                                                                                                                                                 '[n09835506]']}}}}}}

IMAGENET100_NODES = ['stingray [n01498041]',
 'ostrich [n01518878]',
 'jay [n01580077]',
 'water ouzel [n01601694]',
 'spotted salamander [n01632458]',
 'alligator lizard [n01689811]',
 'Komodo dragon [n01695060]',
 'wolf spider [n01775062]',
 'African grey [n01817953]',
 'jacamar [n01843065]',
 'red-breasted merganser [n01855032]',
 'tusker [n01871265]',
 'jellyfish [n01910747]',
 'brain coral [n01917289]',
 'snail [n01944390]',
 'white stork [n02002556]',
 'dowitcher [n02033041]',
 'albatross [n02058221]',
 'beagle [n02088364]',
 'otterhound [n02091635]',
 'Lakeland terrier [n02095570]',
 'giant schnauzer [n02097130]',
 'cocker spaniel [n02102318]',
 'kelpie [n02105412]',
 'miniature pinscher [n02107312]',
 'Samoyed [n02111889]',
 'Cardigan [n02113186]',
 'standard poodle [n02113799]',
 'Egyptian cat [n02124075]',
 'snow leopard [n02128757]',
 'jaguar [n02128925]',
 'ice bear [n02134084]',
 'cockroach [n02233338]',
 'hare [n02326432]',
 'orangutan [n02480495]',
 'gibbon [n02483362]',
 'guenon [n02484975]',
 'colobus [n02488702]',
 'spider monkey [n02493793]',
 'bath towel [n02808304]',
 'bell cote [n02825657]',
 'birdhouse [n02843684]',
 'bookshop [n02871525]',
 'carton [n02971356]',
 'chain saw [n03000684]',
 'chiffonier [n03016953]',
 'cornet [n03110669]',
 'cradle [n03125729]',
 'crate [n03127925]',
 'Crock Pot [n03133878]',
 'desktop computer [n03180011]',
 'dial telephone [n03187595]',
 'dogsled [n03218198]',
 'electric locomotive [n03272562]',
 'flagpole [n03355925]',
 'four-poster [n03388549]',
 'French horn [n03394916]',
 'frying pan [n03400231]',
 'fur coat [n03404251]',
 'gas pump [n03425413]',
 'gong [n03447721]',
 'greenhouse [n03457902]',
 'jeep [n03594945]',
 'ladle [n03633091]',
 'lighter [n03666591]',
 'maillot [n03710721]',
 'marimba [n03721384]',
 'ocarina [n03840681]',
 'overskirt [n03866082]',
 'palace [n03877845]',
 'paper towel [n03887697]',
 'passenger car [n03895866]',
 'pencil sharpener [n03908714]',
 'pickelhaube [n03929855]',
 'pier [n03933933]',
 'piggy bank [n03935335]',
 'pool table [n03982430]',
 'power drill [n03995372]',
 'racer [n04037443]',
 'radio [n04041544]',
 'rifle [n04090263]',
 'sarong [n04136333]',
 'schooner [n04147183]',
 'sewing machine [n04179913]',
 'sliding door [n04239074]',
 'sunglasses [n04356056]',
 'swimming trunks [n04371430]',
 'syringe [n04376876]',
 'theater curtain [n04418357]',
 'tow truck [n04461696]',
 'trimaran [n04483307]',
 'wardrobe [n04550184]',
 'water tower [n04562935]',
 'wreck [n04606251]',
 'crossword puzzle [n06785654]',
 'ice cream [n07614500]',
 'head cabbage [n07714571]',
 'promontory [n09399592]',
 'ballplayer [n09835506]',
 'hen-of-the-woods [n13052670]',
 'physical entity [n00001930]',
 'object [n00002684]',
 'whole [n00003553]',
 'living thing [n00004258]',
 'organism [n00004475]',
 'animal [n00015388]',
 'chordate [n01466257]',
 'vertebrate [n01471682]',
 'aquatic vertebrate [n01473806]',
 'fish [n02512053]',
 'cartilaginous fish [n01480516]',
 'elasmobranch [n01482071]',
 'ray [n01495701]',
 'bird [n01503061]',
 'ratite [n01517565]',
 'passerine [n01524359]',
 'oscine [n01525720]',
 'corvine bird [n01578575]',
 'parrot [n01816887]',
 'piciform bird [n01838038]',
 'aquatic bird [n01844917]',
 'waterfowl [n01845132]',
 'anseriform bird [n01845477]',
 'duck [n01846331]',
 'sea duck [n01852861]',
 'merganser [n01854415]',
 'wading bird [n02000954]',
 'stork [n02002075]',
 'shorebird [n02022684]',
 'snipe [n02031934]',
 'seabird [n02021795]',
 'pelagic bird [n02057731]',
 'amphibian [n01627424]',
 'salamander [n01629276]',
 'ambystomid [n01632047]',
 'reptile [n01661091]',
 'diapsid [n01661818]',
 'saurian [n01674216]',
 'lizard [n01674464]',
 'anguid lizard [n01689411]',
 'monitor [n01694709]',
 'mammal [n01861778]',
 'placental [n01886756]',
 'carnivore [n02075296]',
 'feline [n02120997]',
 'big cat [n02127808]',
 'bear [n02131653]',
 'lagomorph [n02323449]',
 'leporid [n02323902]',
 'primate [n02469914]',
 'ape [n02470325]',
 'anthropoid ape [n02470899]',
 'great ape [n02480153]',
 'lesser ape [n02483092]',
 'monkey [n02484322]',
 'Old World monkey [n02484473]',
 'New World monkey [n02489589]',
 'invertebrate [n01905661]',
 'arthropod [n01767661]',
 'arachnid [n01769347]',
 'spider [n01772222]',
 'insect [n02159955]',
 'dictyopterous insect [n02232951]',
 'coelenterate [n01909422]',
 'anthozoan [n01914163]',
 'coral [n01915811]',
 'stony coral [n01916925]',
 'mollusk [n01940736]',
 'gastropod [n01942177]',
 'domestic animal [n01317541]',
 'dog [n02084071]',
 'hunting dog [n02087122]',
 'hound [n02087551]',
 'terrier [n02092468]',
 'wirehair [n02095412]',
 'schnauzer [n02096756]',
 'sporting dog [n02098550]',
 'spaniel [n02101108]',
 'working dog [n02103406]',
 'shepherd dog [n02104523]',
 'watchdog [n02103841]',
 'pinscher [n02106966]',
 'spitz [n02111626]',
 'corgi [n02112826]',
 'poodle [n02113335]',
 'domestic cat [n02121808]',
 'fungus [n12992868]',
 'artifact [n00021939]',
 'covering [n03122748]',
 'protective covering [n04014297]',
 'shelter [n04191943]',
 'shield [n04192858]',
 'plate [n03959701]',
 'armor plate [n02740764]',
 'helmet [n03513376]',
 'clothing [n03051540]',
 'garment [n03419014]',
 'overgarment [n03863923]',
 'coat [n03057021]',
 'swimsuit [n04371563]',
 'skirt [n04230808]',
 'structure [n04341686]',
 'establishment [n03297735]',
 'place of business [n03953020]',
 'mercantile establishment [n03748162]',
 'shop [n04202417]',
 'building [n02913152]',
 'house [n03544360]',
 'residence [n04079244]',
 'obstruction [n03839993]',
 'barrier [n02796623]',
 'movable barrier [n03795580]',
 'door [n03221720]',
 'instrumentality [n03575240]',
 'container [n03094503]',
 'box [n02883344]',
 'wheeled vehicle [n04576211]',
 'self-propelled vehicle [n04170037]',
 'locomotive [n03684823]',
 'motor vehicle [n03791235]',
 'car [n02958343]',
 'truck [n04490091]',
 'car [n02959942]',
 'vessel [n04531098]',
 'tank [n04388743]',
 'reservoir [n04078574]',
 'savings bank [n04139859]',
 'device [n03183080]',
 'machine [n03699975]',
 'power tool [n03997484]',
 'power saw [n03996145]',
 'computer [n03082979]',
 'digital computer [n03196324]',
 'personal computer [n03918480]',
 'textile machine [n04417180]',
 'musical instrument [n03800933]',
 'wind instrument [n04586932]',
 'brass [n02891788]',
 'percussion instrument [n03915437]',
 'mechanism [n03738472]',
 'mechanical device [n03736970]',
 'pump [n04021798]',
 'support [n04359589]',
 'instrument [n03574816]',
 'weapon [n04565375]',
 'gun [n03467984]',
 'firearm [n03343853]',
 'optical instrument [n03852280]',
 'spectacles [n04272054]',
 'medical instrument [n03739693]',
 'furnishing [n03405265]',
 'furniture [n03405725]',
 'chest of drawers [n03015254]',
 'baby bed [n02766320]',
 'bedroom furniture [n02821943]',
 'bed [n02818832]',
 'curtain [n03151077]',
 'implement [n03563967]',
 'utensil [n04516672]',
 'kitchen utensil [n03621049]',
 'cooking utensil [n03101986]',
 'cooker [n03101156]',
 'pan [n03880531]',
 'stick [n04317420]',
 'staff [n04296261]',
 'sharpener [n04185071]',
 'equipment [n03294048]',
 'electronic equipment [n03278248]',
 'telephone [n04401088]',
 'game equipment [n03414162]',
 'game [n03413828]',
 'puzzle [n04028315]',
 'conveyance [n03100490]',
 'vehicle [n04524313]',
 'sled [n04235291]',
 'craft [n03125870]',
 'vessel [n04530566]',
 'sailing vessel [n04128837]',
 'sailboat [n04128499]',
 'ship [n04194289]',
 'system [n04377057]',
 'communication system [n03078287]',
 'part [n03892891]',
 'piece [n03932203]',
 'piece of cloth [n03932670]',
 'towel [n04459362]',
 'geological formation [n09287968]',
 'natural elevation [n09366317]',
 'matter [n00020827]',
 'substance [n00020090]',
 'food [n00021265]',
 'nutriment [n07570720]',
 'course [n07556970]',
 'dessert [n07609840]',
 'frozen dessert [n07611358]',
 'solid [n15046900]',
 'food [n07555863]',
 'produce [n07705711]',
 'vegetable [n07707451]',
 'cruciferous vegetable [n07713395]',
 'cabbage [n07713895]',
 'causal agent [n00007347]',
 'person [n00007846]',
 'contestant [n09613191]',
 'athlete [n09820263]',
 'root']
