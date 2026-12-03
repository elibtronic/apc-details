### Fill in the values below to localize

#The sheet of publisher information that has been shared to CSV
PUB_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vR__J0XxJd73Z1lwmH-ZPTTZZK2HTFtjz2E9FgMajKgu5dFvpP6y3yHQcGfajSTmq3ks_Ycs-32HF2H/pub?gid=502886766&single=true&output=csv"

#The sheet of journal information that has been shared to CSV
JOURNAL_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vR__J0XxJd73Z1lwmH-ZPTTZZK2HTFtjz2E9FgMajKgu5dFvpP6y3yHQcGfajSTmq3ks_Ycs-32HF2H/pub?gid=0&single=true&output=csv"

#The form that is collecting the 'logged' ISSN and Publisher look-ups. Please check docs for more info
L_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfmSEF0SV3pxKsmcmWAwKAWgV-k14yPZl5g7AYa3CI9TJJ4yQ/formResponse"
ISSN_ENTRY = "entry.2103022844"
PUBLISHER_ENTRY = "entry.1966062254"


### You can use Markdown in the following to localize to your place
PREAMBLE = """
# Article Processing Charge Agreements
Below are details about what Article Processing Charge (APC) discounts and waivers are available to members of the Carleton community. More details can be found on the library site [:link:](https://library.carleton.ca/services/scholarly-communications/open-access-oa-overview). Title lists are built using  ULRICHs data [:link:](https://ulrichsweb.serialssolutions.com/login). Every effort has been made to ensure data is correct.

 :spiral_calendar: **Information Last Updated - December 1, 2026.**


"""


STATUS_DESCRIPTION = """

|Status|APC Discount/Waiver?|
|--|--|
|⛔| None available|
|❓| Please check|
|✅| Confirmed|


"""

PUBLISHER_LEADIN = """

#### Agreements by Publisher


"""


APC_LINK  = """

Interested in learning more about APCs❓

Cantrell MH, Caldwell R, Mezick JA, Estill M, Collister LB (2026) “The system is obviously bonkers”: The APC Trap and the bind of scholarly publishing across four research intensive institutions in the U.S.. _PLOS ONE_ 21(7): e0351430. [https://doi.org/10.1371/journal.pone.0351430](https://doi.org/10.1371/journal.pone.0351430)


"""

MISSING_TITLE_HELP = """

Good question! 

It probably means we do not have a discount for that title. We are keeping track of titles we have agreements for, if we don't specifically know the status of a title, discount or not, we won't list it here. 

Please contact Alisdair [:mailbox:](https://library.carleton.ca/contact/staff-directory/alisdair-macrae) to discuss this more.

"""


HELP_MESSAGE = """


_Need more help:question: Contact Alisdair [:mailbox:](https://library.carleton.ca/contact/staff-directory/alisdair-macrae)._

"""

### Other Configs
LOGGING = False #Switch to true to log lookups of publisher and issn to Google Sheet defined in L_URL
IMAGE_PATH = "images/carleton-logo.png" #Put your logo in the images folder, renamed to logo.png, defaults to 200 px wide
