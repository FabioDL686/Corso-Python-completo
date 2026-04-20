# pylint: disable=line-too-long, invalid-name, trailing-whitespace

"""Questo foglio spiega come raggruppare dati dei dataframe in pandas."""

import pandas as pd

df = pd.read_csv("corsopandas/pokemon.csv")

# raggruppare per una colonna
types = df.groupby("Type 1") # criamo noi
print(types.groups)
# li stampa come un dict
# {'Bug': [13, 14, 15, 16, 17, 18, 19, 51, 52, 53, 54, 132, 136, 137, 179, 180, 181, 182, 208, 219, 220, 228, 229, 230, 231, 232, 288, 289, 290, 291, 292, 307, 308, 314, 315, 316, 342, 343, 446, 447, 457, 458, 459, 460, 461, 462, 463, 520, 600, 601, 602, 603, 604, 605, 618, 619, 649, 650, 656, 657, 677, 678, 693, 697, 698, 717, 732, 733, 734], 'Dark': [212, 213, 233, 246, 247, 248, 284, 285, 326, 327, 392, 393, 478, 512, 549, 568, 569, 620, 621, 631, 632, 685, 686, 690, 691, 694, 695, 696, 756, 757, 793], 'Dragon': [159, 160, 161, 365, 366, 406, 407, 408, 409, 417, 418, 419, 420, 425, 426, 491, 492, 493, 494, 671, 672, 673, 682, 706, 707, 710, 711, 712, 774, 775, 776, 794], 'Electric': [30, 31, 88, 89, 108, 109, 134, 146, 157, 186, 193, 194, 195, 196, 258, 262, 337, 338, 339, 340, 341, 448, 449, 450, 464, 513, 517, 531, 532, 533, 534, 535, 536, 581, 582, 648, 663, 664, 665, 704, 705, 764, 765, 772], 'Fairy': [40, 41, 187, 189, 190, 225, 226, 519, 737, 738, 739, 752, 753, 754, 755, 770, 792], 'Fighting': [61, 62, 72, 73, 74, 114, 115, 255, 256, 320, 321, 334, 335, 336, 496, 497, 498, 592, 593, 594, 598, 599, 680, 681, 742, 743, 771], 'Fire': [4, 5, 6, 7, 8, 42, 43, 63, 64, 83, 84, 135, 147, 158, 169, 170, 171, 236, 237, 259, 263, 270, 276, 277, 278, 279, 352, 353, 354, 355, 435, 436, 437, 518, 542, 557, 558, 559, 572, 573, 614, 615, 616, 692, 721, 722, 723, 730, 731, 735, 736, 799], 'Flying': [702, 703, 790, 791], 'Ghost': [99, 100, 101, 102, 215, 385, 386, 387, 388, 389, 472, 473, 477, 490, 529, 544, 545, 623, 624, 668, 669, 670, 778, 779, 780, 781, 782, 783, 784, 785, 786, 787], 'Grass': [0, 1, 2, 3, 48, 49, 50, 75, 76, 77, 110, 111, 122, 166, 167, 168, 197, 202, 203, 204, 206, 207, 272, 273, 274, 275, 296, 297, 298, 309, 310, 344, 362, 363, 390, 432, 433, 434, 451, 452, 467, 468, 505, 509, 510, 511, 516, 521, 550, 551, 554, 555, 556, 570, 571, 606, 607, 608, 609, 617, 651, 652, 658, 659, 701, 718, 719, 720, 740, 741], 'Ground': [32, 33, 55, 56, 112, 113, 119, 120, 222, 250, 251, 359, 360, 361, 375, 376, 423, 424, 499, 500, 515, 523, 588, 589, 611, 612, 613, 679, 683, 684, 708, 709], 'Ice': [133, 156, 238, 239, 243, 257, 395, 396, 397, 398, 399, 400, 415, 522, 524, 530, 643, 644, 645, 674, 675, 676, 788, 789], 'Normal': [20, 21, 22, 23, 24, 25, 26, 27, 44, 45, 57, 58, 90, 91, 92, 116, 121, 123, 124, 138, 143, 144, 148, 155, 175, 176, 177, 178, 188, 205, 218, 221, 234, 235, 252, 253, 254, 260, 261, 286, 287, 299, 300, 311, 312, 313, 317, 318, 319, 322, 324, 325, 358, 364, 367, 383, 384, 441, 442, 443, 444, 445, 471, 474, 475, 476, 479, 480, 488, 489, 495, 514, 525, 543, 552, 563, 564, 565, 566, 567, 578, 579, 580, 590, 591, 633, 634, 646, 647, 687, 688, 689, 715, 716, 727, 728, 729, 744], 'Poison': [28, 29, 34, 35, 36, 37, 38, 39, 46, 47, 95, 96, 117, 118, 183, 345, 346, 368, 482, 483, 501, 502, 503, 504, 629, 630, 760, 761], 'Psychic': [68, 69, 70, 71, 104, 105, 131, 162, 163, 164, 165, 191, 192, 211, 216, 217, 269, 271, 303, 304, 305, 306, 356, 357, 391, 394, 428, 429, 430, 431, 481, 487, 526, 527, 537, 538, 539, 546, 553, 576, 577, 586, 587, 622, 635, 636, 637, 638, 639, 640, 666, 667, 745, 746, 747, 797, 798], 'Rock': [80, 81, 82, 103, 149, 150, 151, 152, 153, 154, 200, 265, 266, 267, 268, 323, 369, 370, 377, 378, 379, 380, 414, 453, 454, 455, 456, 486, 528, 583, 584, 585, 627, 628, 700, 758, 759, 766, 767, 768, 769, 773, 795, 796], 'Steel': [223, 224, 245, 328, 329, 330, 331, 332, 333, 410, 411, 412, 413, 416, 427, 484, 485, 540, 660, 661, 662, 699, 748, 749, 750, 751, 777], 'Water': [9, 10, 11, 12, 59, 60, 65, 66, 67, 78, 79, 85, 86, 87, 93, 94, 97, 98, 106, 107, 125, 126, 127, 128, 129, 130, 139, 140, 141, 142, 145, 172, 173, 174, 184, 185, 198, 199, 201, 209, 210, 214, 227, 240, 241, 242, 244, 249, 264, 280, 281, 282, 283, 293, 294, 295, 301, 302, 347, 348, 349, 350, 351, 371, 372, 373, 374, 381, 382, 401, 402, 403, 404, 405, 421, 422, 438, 439, 440, 465, 466, 469, 470, 506, 507, 508, 541, 547, 548, 560, 561, 562, 574, 575, 595, 596, 597, 610, 625, 626, ...]}

# ora li cicliamo con un ciclo for
for name,group in types:
    print(name)
    print(group)

# Bug
#       ID        Name Type 1  Type 2  ...  Sp. Def  Speed  Generation  Legendary
# 13    10    Caterpie    Bug     NaN  ...       20     45           1      False
# 14    11     Metapod    Bug     NaN  ...       25     30           1      False
# 15    12  Butterfree    Bug  Flying  ...       80     70           1      False
# 16    13      Weedle    Bug  Poison  ...       20     50           1      False
# 17    14      Kakuna    Bug  Poison  ...       25     35           1      False
# ..   ...         ...    ...     ...  ...      ...    ...         ...        ...
# 698  637   Volcarona    Bug    Fire  ...      105    100           5      False
# 717  649    Genesect    Bug   Steel  ...       95     99           5      False
# 732  664  Scatterbug    Bug     NaN  ...       25     35           6      False
# 733  665      Spewpa    Bug     NaN  ...       30     29           6      False
# 734  666    Vivillon    Bug  Flying  ...       50     89           6      False

# [69 rows x 13 columns]
# Dark
#       ID                   Name Type 1  ... Speed  Generation  Legendary
# 212  197                Umbreon   Dark  ...    65           2      False
# 213  198                Murkrow   Dark  ...    91           2      False
# 233  215                Sneasel   Dark  ...   115           2      False
# 246  228               Houndour   Dark  ...    65           2      False
# 247  229               Houndoom   Dark  ...    95           2      False
# 248  229  HoundoomMega Houndoom   Dark  ...   115           2      False
# 284  261              Poochyena   Dark  ...    35           3      False
# 285  262              Mightyena   Dark  ...    70           3      False
# 326  302                Sableye   Dark  ...    50           3      False  
# 327  302    SableyeMega Sableye   Dark  ...    20           3      False
# 392  359                  Absol   Dark  ...    75           3      False
# 393  359        AbsolMega Absol   Dark  ...   115           3      False 
# 478  430              Honchkrow   Dark  ...    71           4      False 
# 512  461                Weavile   Dark  ...   125           4      False    
# 549  491                Darkrai   Dark  ...   125           4       True    
# 568  509               Purrloin   Dark  ...    66           5      False    
# 569  510                Liepard   Dark  ...   106           5      False    
# 620  559                Scraggy   Dark  ...    48           5      False    
# 621  560                Scrafty   Dark  ...    58           5      False    
# 631  570                  Zorua   Dark  ...    65           5      False    
# 632  571                Zoroark   Dark  ...   105           5      False    
# 685  624               Pawniard   Dark  ...    60           5      False    
# 686  625                Bisharp   Dark  ...    70           5      False    
# 690  629                Vullaby   Dark  ...    60           5      False    
# 691  630              Mandibuzz   Dark  ...    80           5      False    
# 694  633                  Deino   Dark  ...    38           5      False    
# 695  634               Zweilous   Dark  ...    58           5      False    
# 696  635              Hydreigon   Dark  ...    98           5      False    
# 756  686                  Inkay   Dark  ...    45           6      False    
# 757  687                Malamar   Dark  ...    73           6      False    
# 793  717                Yveltal   Dark  ...    99           6       True    

# ...

# raggruppare per multiple colonne
types2 = df.groupby(["Type 1", "Type 2"]) # criamo noi
print(types2.groups)

for name,group in types2:
    print(name)
    print(group)

# sum mean count, min, max, aggiungere colonna count
# MEAN (MEDIA)
types = df.groupby(["Type 1"]).mean(numeric_only=True)
print(types)

# se vogliamo fare la media e vedere solo alcune colonne:
types = df.groupby(["Type 1"]).mean(numeric_only=True)[["HP", "Attack", "Sp. Atk", "Defense", "Sp. Def", "Speed"]]
print(types)

# se vogliamo vederli dal valore più grande al più piccolo (o viceversa omettendo ascending e usando sort_values)
print(types.sort_values(by="Defense", ascending=False))

# SUM (SOMMA)
types = df.groupby(["Type 1"]).sum(numeric_only=True)[["HP", "Attack", "Sp. Atk", "Defense", "Sp. Def", "Speed"]]
print(types)

# MIN (MINIMO)
types = df.groupby(["Type 1"]).min(numeric_only=True)[["HP", "Attack", "Sp. Atk", "Defense", "Sp. Def", "Speed"]]
print(types)

# MAX (MASSIMO)
types = df.groupby(["Type 1"]).max(numeric_only=True)[["HP", "Attack", "Sp. Atk", "Defense", "Sp. Def", "Speed"]]
print(types)

# COUNT (CONTEGGIO)
types = df.groupby(["Type 1"]).count()
print(types)

# creiamo una colonna count per vederla più chiaramente
# con una colonna
df["Count"] = 1
types = df.groupby(["Type 1"]).count()["Count"]
print(types)

# con due colonne
types = df.groupby(["Type 1", "Type 2"]).count()["Count"]
print(types)
