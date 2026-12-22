"""EDIT THIS FILE to change what the analysis uses. Everything else reads from here."""
import os
DATA = os.environ.get('TEAMLAB_DATA','data/teamlab_answers.csv')   # answers only: no ID, name, email or timestamp. A .sav works too
OUT = 'out'                      # all generated json goes here

# --- 1. variables -------------------------------------------------------
X2 = ['Q1_Visited','Gender']                                   # category X with 2 groups  -> t-test (03)
X3 = ['Education','Field_group','GroupSize','ExhibitsYear','TimeAtExhibit','Rank_Photos','Rank_Family','Rank_Learning','Rank_Topics']  # 3+ groups -> one-way (04)
XA = X2 + X3                                                   # every category variable -> crosstab (01) and two-way (05)
EXH = [f'E{i:02d}' for i in range(1,18)]                       # 17 exhibit ratings, 1-5
TIME = 'Q18_sec'                                               # time on the form, seconds

# --- 2. the five variable groups (taste scores = mean of their items) -----
GROUPS = {'Drawing':['E07','E10','E11','E12'],
          'Exploratory':['E14','E15','E16','E17'],
          'Abstract':['E01','E04','E05','E06','E08'],
          'Immersive':['E09','E13'],
          'Biological':['E02','E03']}
APPEAL = EXH                                                   # Appeal = mean of all 17
TASTES = list(GROUPS)

# --- 3. value labels used on the pages ----------------------------------
LABELS = {'Q1_Visited':{'1':'Yes','0':'No'},'Gender':{'1':'Male','2':'Female'},
 'Education':{'1':'Senior High School','2':'Undergraduate (College/University)','3':"Graduate School (Master's/PhD)"},
 'Field_group':{'1':'Design & Arts','2':'Engineering & Computing','3':'Business & Finance','4':'Social Sciences & Humanities','5':'Health & Natural Sciences'},
 'GroupSize':{'1':'Alone','2':'2 people','3':'3 people','4':'4 people','5':'5 & above'},
 'ExhibitsYear':{'1':'1','2':'2','3':'3','4':'4','5':'5 & above'},
 'TimeAtExhibit':{'1':'Less than 1 hr','2':'1-2 hrs','3':'2-3 hrs','4':'3 hrs & above'},
 'Rank_Photos':{'1':'1 Most important','2':'2','3':'3','4':'4 Least important'},
 'Rank_Family':{'1':'1 Most important','2':'2','3':'3','4':'4 Least important'},
 'Rank_Learning':{'1':'1 Most important','2':'2','3':'3','4':'4 Least important'},
 'Rank_Topics':{'1':'1 Most important','2':'2','3':'3','4':'4 Least important'}}

# --- 4. final-project choices -------------------------------------------
# Amos / SEM: which latent groups, which paths. 
SEM_GROUPS = ['Drawing','Immersive','Exploratory']             # latents in the SEM
SEM_PATHS  = [('Q1_Visited','Drawing'),('Q1_Visited','Immersive'),('Drawing','Exploratory'),('Immersive','Exploratory')]  # (from, to); a non-latent name (Q1_Visited) is an observed predictor
SEM_BOOT = 2000                                                # bootstrap draws, bias-corrected interval (Amos setting)
KMEANS_VARS = ['Drawing','Exploratory']                          # TA rule: 2 of the 5 groups
KMEANS_K = 4                                                   # the k shown first on the page
CROSSTAB_DEFAULT = ('Q1_Visited','ExhibitsYear')                    # pair highlighted on the journey page

# --- 5. which variables the PRESENT page (journey.html) highlights --------
HIGHLIGHT = dict(
  crosstab=('Q1_Visited','ExhibitsYear'),   # (row var with 2 levels, column var)                     -> 01
  ttest=('Q1_Visited','Appeal'),             # (2-group X, Y)                                          -> 03
  anova=('Education','Exploratory'),         # (3+ group X, Y)                                         -> 04
  twoway=('Q1_Visited','Gender','Drawing'),  # (X1, X2, Y), both X with 2 levels                       -> 05
  scatter=('Drawing','Exploratory'),         # (X, Y)                                                  -> 06
  regress_y='Exploratory',                   # Y of the multiple regression (the other 4 tastes are X) -> 07
  dummy=('Education','Exploratory',2),       # (X, Y, reference level)                                  -> 08
  dummy_level=3,                             # the level compared with the reference, for the sentence
  curve=('Q18_sec','Appeal'),                # (X, Y)                                                  -> 09
)

# short names for slide sentences (anything not listed falls back to the variable name / LABELS)
NICE  = {'Q1_Visited':'Visited','ExhibitsYear':'Exhibitions per year','Field_group':'Field','Q18_sec':'Time on form (s)'}
SHORT = {'ExhibitsYear':{'1':'1 a year','2':'2 a year','3':'3 a year','4':'4 a year','5':'5 or more a year'},'Education':{'1':'senior high','2':'undergraduate','3':'graduate'},
         'Gender':{'1':'men','2':'women'},'Q1_Visited':{'1':'people who visited before','0':'people who had not'}}
