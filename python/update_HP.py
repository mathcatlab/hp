# %%
from CV_utils import write_csv_from_bib

# from python.archived.clean_bib import save_cleaned_bib
from translate import define_translate_dict
from update_publications import write_publications_html
from update_funding import write_funding_html

translate_dict = define_translate_dict("translate_dict.csv")

write_csv_from_bib("../achievements/Publications.bib")
# save_cleaned_bib()
for LANG in ["", "_JP"]:
    write_publications_html(LANG, translate_dict)
    # write_presentations_html(LANG, translate_dict)
    # check hyphens in page numbers are OK if there is a cp932 error
    # write_awards_html(LANG)
    write_funding_html(LANG, translate_dict)
    # update funding, add hyphen japanese

#%% Stamp today's date only on pages whose content changed since the last commit.
# The footer then means "this page last changed", so an unedited page (e.g. members)
# keeps its old date when another page (e.g. publications) is regenerated.
import glob
import os
import re
import subprocess

from update_date import update_date

FOOTER_DATE = re.compile(r"\(Last Update: [\d/]+\)")

for path in glob.glob("../*.html"):
    with open(path, encoding="utf-8") as f:
        html = f.read()
    committed = subprocess.run(
        ["git", "show", f"HEAD:{os.path.basename(path)}"],
        capture_output=True, encoding="utf-8", cwd="..",
    ).stdout  # empty for a page not yet committed, so a new page gets stamped
    if FOOTER_DATE.sub("", html) != FOOTER_DATE.sub("", committed):
        with open(path, "w", encoding="utf-8") as f:
            f.write(update_date(html))
        print(f"Date updated: {os.path.basename(path)}")
