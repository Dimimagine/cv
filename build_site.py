# -*- coding: utf-8 -*-
"""
Static bilingual GitHub Pages generator for Dimitrios Chatzitheodosiou (Dec 2026).
Builds:
  - index.html              (English Full Academic CV & Record of Publications/Art)
  - el/index.html           (Greek Full Academic CV & Record of Publications/Art)
  - publications/index.html (English Standalone Record of Publications & Artistic Work)
  - publications/el/index.html (Greek Standalone Record of Publications & Artistic Work)
  - short/index.html        (English 2-Page Visual CV)
  - short/el/index.html     (Greek 2-Page Visual CV)
"""

import html as html_mod
import importlib.util
import os
import re

from data_en import get_en_cv_data
from data_short import get_short_cv_data

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_SCRIPT = os.path.abspath(
    os.path.join(BASE_DIR, "..", "Ανανεωμένο_Βιογραφικό_Δεκ2026", "build_cv_dec2026.py")
)
PORTFOLIO_URL = "https://sites.google.com/view/dimitrioschatzitheodosiou/main"
PORTFOLIO_CV_URL = "https://sites.google.com/view/dimitrioschatzitheodosiou/main/cv"
CONTACT_URL = "https://sites.google.com/view/dimitrioschatzitheodosiou/main/contact"


def load_greek_cv_data():
    """Import master Dec 2026 v2 Greek data and sanitize private fields for public web."""
    spec = importlib.util.spec_from_file_location("build_cv_dec2026", MASTER_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    data = mod.build_cv_data()

    # Sanitize private fields (remove phone, personal gmail, exact DOB, declaration, signature).
    data["hero"] = {
        "kicker": "ΒΙΟΓΡΑΦΙΚΟ ΣΗΜΕΙΩΜΑ",
        "name": "ΔΗΜΗΤΡΙΟΣ ΧΑΤΖΗΘΕΟΔΟΣΙΟΥ",
        "subtitle": "Ακαδημαϊκό Βιογραφικό & Κατάλογος Επιστημονικών Δημοσιευμάτων και Καλλιτεχνικού Έργου",
        "role_line": "Σκηνοθέτης · Δραματουργός · Υποψήφιος Διδάκτορας Τμήματος Κινηματογράφου ΑΠΘ · Δεκέμβριος 2026",
    }
    data["personal"] = [
        "**Ονοματεπώνυμο:** Δημήτριος Χατζηθεοδοσίου",
        "**Έδρα:** Θεσσαλονίκη, Ελλάδα",
        "**Ακαδημαϊκό Email:** [dchatziaa@film.auth.gr](mailto:dchatziaa@film.auth.gr)",
        f"**Φόρμα Επικοινωνίας:** [Σελίδα Επικοινωνίας Portfolio]({CONTACT_URL})",
        "**Ιθαγένεια:** Ελληνική",
        "**Artistic Portfolio:** [sites.google.com/view/dimitrioschatzitheodosiou/main](https://sites.google.com/view/dimitrioschatzitheodosiou/main)",
        "**LinkedIn:** [linkedin.com/in/dimitrisxtheodosiou](https://www.linkedin.com/in/dimitrisxtheodosiou)",
        "**GitHub:** [github.com/Dimimagine](https://github.com/Dimimagine) *(αποθετήρια ανοιχτού κώδικα και διαδραστικές 3D εφαρμογές: [ekkdemos-open-civic-core](https://github.com/Dimimagine/ekkdemos-open-civic-core), [saek-stage-lab](https://github.com/Dimimagine/saek-stage-lab))*",
    ]
    data.pop("declaration", None)

    # Disambiguate repeated bare inline labels for WCAG link-name clarity.
    data["visual_summary"][0] = (
        data["visual_summary"][0]
        .replace("9–30 Οκτωβρίου 2026, [YouTube](https://youtu.be/zgg2xcN2obA)", "9–30 Οκτωβρίου 2026, [YouTube: ΝΕΚΥΙΑ](https://youtu.be/zgg2xcN2obA)")
        .replace("βίντεο με ΤΝ [YouTube](https://youtu.be/s2KvhpGjRQk?is=DO5Vc91Gp5iI8PG0)", "βίντεο με ΤΝ [YouTube: Eden-lam](https://youtu.be/s2KvhpGjRQk?is=DO5Vc91Gp5iI8PG0)")
        .replace("Πελοποννήσου](https://greece.chs.harvard.edu/news/playing-bacchae-winners), [YouTube](https://www.youtube.com/watch?v=F1wZgD2FGYs)", "Πελοποννήσου](https://greece.chs.harvard.edu/news/playing-bacchae-winners), [YouTube: Bacchae Revolutions](https://www.youtube.com/watch?v=F1wZgD2FGYs)")
        .replace("*Μπραντ* [YouTube](https://www.youtube.com/watch?v=xchNyKnsYvk)", "*Μπραντ* [YouTube: τρέιλερ Μπραντ](https://www.youtube.com/watch?v=xchNyKnsYvk)")
        .replace("*Μακμπέττ* [YouTube](https://www.youtube.com/watch?v=SDVyRRJWFwI)", "*Μακμπέττ* [YouTube: τρέιλερ Μακμπέττ](https://www.youtube.com/watch?v=SDVyRRJWFwI)")
        .replace("*(Μ)Παρωδύσσεια* [YouTube](https://www.youtube.com/watch?v=j39hIx-ZpRk)", "*(Μ)Παρωδύσσεια* [YouTube: τρέιλερ (Μ)Παρωδύσσεια](https://www.youtube.com/watch?v=j39hIx-ZpRk)")
    )
    data["part_b"]["translations"][0] = (
        data["part_b"]["translations"][0]
        .replace("[GitHub](https://github.com/Dimimagine/saek-stage-lab)", "[GitHub: saek-stage-lab](https://github.com/Dimimagine/saek-stage-lab)")
        .replace("[Εφαρμογή](https://dimimagine.github.io/saek-stage-lab/)", "[Εφαρμογή SAEK Stage Lab](https://dimimagine.github.io/saek-stage-lab/)")
    )
    disambig_kult = []
    for item in data["part_b"]["essays"]["kulturosupa"]:
        m_title = re.search(r"«([^»]+)»", item)
        short_t = (m_title.group(1)[:34] + "…") if m_title and len(m_title.group(1)) > 34 else (m_title.group(1) if m_title else "άρθρο")
        disambig_kult.append(item.replace("[kulturosupa.gr](", f"[kulturosupa.gr: {short_t}](", 1))
    data["part_b"]["essays"]["kulturosupa"] = disambig_kult
    return data


def rich_to_html(markup):
    s = html_mod.escape(markup, quote=False)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s


def cls_url(text, base=""):
    has = ("http" in text or "mailto:" in text)
    if base and has:
        return f' class="{base} has-url"'
    if base:
        return f' class="{base}"'
    if has:
        return ' class="has-url"'
    return ""


def sub_h(pair):
    return f'<h4><span class="sub-title">{html_mod.escape(pair[0])}</span><span class="sub-date">{html_mod.escape(pair[1])}</span></h4>'


def bullets(items):
    return f'<ul>{"".join(f"<li{cls_url(x)}>{rich_to_html(x)}</li>" for x in items)}</ul>'


def bibs(items):
    return "".join(f'<p{cls_url(x, "bib")}>{rich_to_html(x)}</p>' for x in items)


def get_scholarly_labels(lang):
    return {
        "el": {
            "title": "Ακαδημαϊκό Βιογραφικό & Κατάλογος Έργου – Δημήτριος Χατζηθεοδοσίου (Δεκέμβριος 2026)",
            "pubs_title": "Κατάλογος Επιστημονικών Δημοσιευμάτων & Καλλιτεχνικού Έργου – Δημήτριος Χατζηθεοδοσίου (Δεκέμβριος 2026)",
            "pubs_kicker": "ΚΑΤΑΛΟΓΟΣ ΕΡΓΟΥ",
            "pubs_sub": "Αυτοτελής Κατάλογος Επιστημονικών Δημοσιευμάτων, Έρευνας & Καλλιτεχνικής Δημιουργίας",
            "part_a_k": "ΜΕΡΟΣ Α΄",
            "part_a_t": "ΑΚΑΔΗΜΑΪΚΟ ΒΙΟΓΡΑΦΙΚΟ",
            "part_b_k": "ΜΕΡΟΣ Β΄",
            "part_b_t": "ΚΑΤΑΛΟΓΟΣ ΕΠΙΣΤΗΜΟΝΙΚΩΝ ΔΗΜΟΣΙΕΥΜΑΤΩΝ ΚΑΙ ΚΑΛΛΙΤΕΧΝΙΚΟΥ ΕΡΓΟΥ",
            "part_b_s": "Δημήτριος Χατζηθεοδοσίου · Δεκέμβριος 2026",
            "s1": "1. Προσωπικά Στοιχεία",
            "photo_alt": "Δημήτριος Χατζηθεοδοσίου",
            "s2": "2. Ακαδημαϊκά Προφίλ, Αναγνωριστικά και Εκδοτικές Πλατφόρμες",
            "s3": "3. Ακαδημαϊκή Εκπαίδευση",
            "s4": "4. Κατάρτιση",
            "s5": "5. Ερευνητική Εμπειρία",
            "s6": "6. Επιχορηγούμενα Έργα και Ψηφιακές Δράσεις",
            "s7": "7. Δημοσιεύσεις (επιλογή)",
            "s8": "8. Συνέδρια",
            "s9": "9. Εικαστικό, Σκηνογραφικό, Φωτιστικό και Οπτικοακουστικό Έργο (σύνοψη)",
            "s10": "10. Τιμητικές Διακρίσεις και Υποτροφίες",
            "s11": "11. Γλωσσικές Δεξιότητες",
            "s12": "12. Τεχνικές Δεξιότητες",
            "s13": "13. Άλλες Δεξιότητες",
            "s14": "14. Διδακτική Εμπειρία",
            "s14_1": ("14.1 Πανεπιστημιακή Διδακτική Εμπειρία (ΑΠΘ)", "2025–2026"),
            "s14_2": ("14.2 Μεταλυκειακή Επαγγελματική Κατάρτιση (ΣΑΕΚ)", "2026–2027"),
            "s14_3": ("14.3 Σεμινάρια και Επιμορφωτικές Δράσεις", "2026"),
            "s14_4": ("14.4 Διδάσκαλος Υποκριτικής και Θεάτρου / Θεατρολόγος", "2017 έως σήμερα"),
            "s14_5": ("14.5 Διδάσκαλος Λατινοαμερικανικών, Ευρωπαϊκών, Ελληνικών και Μοντέρνων Χορών", "2006 έως σήμερα"),
            "s14_6": ("14.6 Διδασκαλία Πολεμικών Τεχνών", "2020–2021"),
            "s15": "15. Καλλιτεχνική και Επαγγελματική Εμπειρία",
            "s15_1": ("15.1 Παραγωγή Θεατρικών και άλλων Παραστάσεων", "2016 έως σήμερα"),
            "s15_2": ("15.2 Σκηνοθεσία Θεατρικών Παραστάσεων και Εκδηλώσεων", "2010 έως σήμερα"),
            "s15_3": ("15.3 Ολοκληρωμένες Σκηνοθετικές Μελέτες (μη πραγματοποιηθείσες παραγωγές)", "2026"),
            "unprod_note": "Οι παραπάνω παραγωγές ολοκλήρωσαν το στάδιο της σκηνοθετικής προετοιμασίας, αλλά ματαιώθηκαν πριν από τη δημόσια παρουσίασή τους.",
            "s15_4": ("15.4 Ηθοποιός", "2010 έως σήμερα"),
            "s15_5": ("15.5 Χορογράφος και Κινησιολόγος", "2007 έως σήμερα"),
            "s15_6": ("15.6 Διοικητική, Οικονομική, Συμβουλευτική και Λοιπή Επαγγελματική Εμπειρία", "2006–2024"),
            "s16": "16. Θητεία σε Διαχειριστικά Όργανα και Εκδοτική Δραστηριότητα",
            "b1": "1. Ερευνητικό και Καλλιτεχνικό Προφίλ",
            "b2": "2. Επιστημονικές Δημοσιεύσεις / Έργα προς Έκδοση",
            "b3": "3. Συνεδριακές Ανακοινώσεις 2026",
            "b4": "4. Ψηφιακές Ερευνητικές Εκδόσεις, Λογισμικό Ανοιχτού Κώδικα και Τεκμηρίωση",
            "b5": "5. Δοκιμιακή Αρθρογραφία, Πολιτιστικός Τύπος και Ανοιχτές Ψηφιακές Εκδόσεις",
            "b5_1": ("5.1 Common Intelligence (Προσωπική δίγλωσση δοκιμιακή έκδοση)", "2026 έως σήμερα"),
            "b5_2": ("5.2 Deuskouros Pheonix Hub (Διεθνές πολιτιστικό περιοδικό · Συγγραφή και αρχισυντακτική επιμέλεια)", "2026 έως σήμερα"),
            "b5_3": ("5.3 Πολιτιστική Αρθρογραφία – Στήλη «Κῆρυξ Ἐπιφυλλίδι» (kulturosupa.gr)", "2017–2018"),
            "b6": "6. Σημαντικές Αδημοσίευτες Μελέτες / Εργασίες Αναφοράς",
            "b7": "7. ΚΑΛΛΙΤΕΧΝΙΚΟ ΕΡΓΟ",
            "b7_1": "7.1 Σκηνοθετικό Έργο (σύνοψη και παραπομπή)",
            "b7_2": "7.2 Παραστάσεις – Performances και Διαδραστικές Δράσεις",
            "b7_3": "7.3 Εικαστικό, Σκηνογραφικό, Φωτιστικό, Οπτικοακουστικό και Γραφιστικό Έργο",
            "b7_3a": "α) Εικαστικές Εκθέσεις, Βιντεοεγκαταστάσεις και Εικαστικό / Επιτελεστικό Βίντεο",
            "b7_3b": "β) Ψηφιακή Σκηνογραφία, 3D Περιβάλλοντα και Διαδραστικός Σχεδιασμός",
            "b7_3c": "γ) Σκηνογραφία, Ενδυματολογία και Γλυπτικά Σκηνικά Αντικείμενα",
            "b7_3c_note": "Ολοκληρωμένες Σκηνογραφικές Μελέτες, Concept Art και Πρωτότυπα (μη υλοποιηθείσες παραγωγές, 2025–2026):",
            "b7_3d": "δ) Σχεδιασμός Φωτισμών (Lighting Design)",
            "b7_3e": "ε) Εικαστικές Παρεμβάσεις στον Χώρο και Τοιχογραφία",
            "b7_3f": "στ) Εικονογράφηση, Γραφιστικός Σχεδιασμός και Οπτική Ταυτότητα",
            "b7_4": "7.4 Ολοκληρωμένα Θεατρικά Έργα",
            "b7_5": "7.5 Μεταφράσεις",
            "b7_6": "7.6 Ποίηση",
            "b7_7": "7.7 Μανιφέστα",
            "directing_ref_link": "Αναλυτικός χρονολογικός κατάλογος παραστάσεων και σκηνοθετικών μελετών: [Ακαδημαϊκό Βιογραφικό (Ενότητες 15.2–15.3)]({href})",
            "footer_line": "Δημόσια έκδοση χωρίς υπογραφή · Τελευταία ενημέρωση: Δεκέμβριος 2026",
            "back_port": "Επιστροφή στο Artistic Portfolio",
        },
        "en": {
            "title": "Academic CV & Catalogue of Publications and Artistic Work – Dimitrios Chatzitheodosiou (December 2026)",
            "pubs_title": "Record of Scientific Publications & Artistic Work – Dimitrios Chatzitheodosiou (December 2026)",
            "pubs_kicker": "RECORD OF WORK",
            "pubs_sub": "Standalone Record of Scientific Publications, Research & Artistic Creation",
            "part_a_k": "PART A",
            "part_a_t": "ACADEMIC CURRICULUM VITAE",
            "part_b_k": "PART B",
            "part_b_t": "CATALOGUE OF SCIENTIFIC PUBLICATIONS AND ARTISTIC WORK",
            "part_b_s": "Dimitrios Chatzitheodosiou · December 2026",
            "s1": "1. Personal Details & Online Profiles",
            "photo_alt": "Dimitrios Chatzitheodosiou",
            "s2": "2. Academic Identifiers & Editorial Platforms",
            "s3": "3. Academic Education",
            "s4": "4. Training & Certifications",
            "s5": "5. Research Experience",
            "s6": "6. Funded Projects & Digital Initiatives",
            "s7": "7. Selected Publications",
            "s8": "8. Conference Presentations",
            "s9": "9. Visual, Scenographic, Lighting & Audiovisual Work (Summary)",
            "s10": "10. Honours, Awards & Scholarships",
            "s11": "11. Languages",
            "s12": "12. Technical Skills",
            "s13": "13. Additional Skills",
            "s14": "14. Teaching Experience",
            "s14_1": ("14.1 University Teaching Experience (AUTH)", "2025–2026"),
            "s14_2": ("14.2 Post-Secondary Vocational Training (SAEK)", "2026–2027"),
            "s14_3": ("14.3 Seminars & Educational Workshops", "2026"),
            "s14_4": ("14.4 Acting & Theatre Instructor / Theatrologist", "2017–present"),
            "s14_5": ("14.5 Dance Instructor (Latin, Ballroom, Modern & Greek Folk)", "2006–present"),
            "s14_6": ("14.6 Martial Arts Instruction", "2020–2021"),
            "s15": "15. Artistic & Professional Experience",
            "s15_1": ("15.1 Theatrical & Live Production Management", "2016–present"),
            "s15_2": ("15.2 Theatre & Event Directing", "2010–present"),
            "s15_3": ("15.3 Completed Directing Studies (Unproduced Stage Works)", "2026"),
            "unprod_note": "The productions above completed directorial pre-production but were cancelled prior to public staging.",
            "s15_4": ("15.4 Acting & Performance", "2010–present"),
            "s15_5": ("15.5 Choreography & Stage Movement", "2007–present"),
            "s15_6": ("15.6 Administration, Consulting & Multidisciplinary Experience", "2006–2024"),
            "s16": "16. Governance, Executive Boards & Editorial Leadership",
            "b1": "1. Research & Artistic Profile",
            "b2": "2. Scientific Publications / Works Forthcoming",
            "b3": "3. Conference Addresses 2026",
            "b4": "4. Digital Research Editions, Open-Source Software & Documentation",
            "b5": "5. Essays, Cultural Journalism & Open Digital Editions",
            "b5_1": ("5.1 Common Intelligence (Independent Bilingual Essay Publication)", "2026–present"),
            "b5_2": ("5.2 Deuskouros Pheonix Hub (International Cultural Journal · Writing & Chief Editing)", "2026–present"),
            "b5_3": ("5.3 Cultural Journalism – Column “Kiryx Epifyllidi” (kulturosupa.gr)", "2017–2018"),
            "b6": "6. Selected Unpublished Monographs & Research Papers",
            "b7": "7. ARTISTIC WORK",
            "b7_1": "7.1 Stage Directing (Summary & Cross-Reference)",
            "b7_2": "7.2 Productions, Performances & Interactive Actions",
            "b7_3": "7.3 Visual Art, Scenography, Lighting, Audiovisual & Graphic Design",
            "b7_3a": "a) Visual Exhibitions, Video Installations & Performative Film",
            "b7_3b": "b) Digital Scenography, 3D Environments & Interactive Design",
            "b7_3c": "c) Stage Design, Costume Design & Sculptural Objects",
            "b7_3c_note": "Completed Scenographic Studies, Concept Art & Prototypes (unrealized productions, 2025–2026):",
            "b7_3d": "d) Lighting Design",
            "b7_3e": "e) Spatial Visual Interventions & Wall Mural",
            "b7_3f": "f) Illustration, Graphic Design & Visual Identity",
            "b7_4": "7.4 Complete Original Plays",
            "b7_5": "7.5 Translations & Stage Adaptations",
            "b7_6": "7.6 Poetry Collections",
            "b7_7": "7.7 Manifestos",
            "directing_ref_link": "Complete chronological record of stage productions and directing studies: [Academic CV (Sections 15.2–15.3)]({href})",
            "footer_line": "Unsigned public web edition · Last updated: December 2026",
            "back_port": "Back to Artistic Portfolio",
        },
    }[lang]


def render_navbar(cfg):
    is_el = cfg["lang"] == "el"
    skip_label = "Μετάβαση στο περιεχόμενο" if is_el else "Skip to main content"
    nav_label = "Κύρια" if is_el else "Primary"
    menu_label = "Μενού" if is_el else "Menu"
    home_text = "Δ. Χατζηθεοδοσίου" if is_el else "D. Chatzitheodosiou"
    acad_label = "Ακαδημαϊκό Βιογραφικό" if is_el else "Academic CV"
    pubs_label = "Δημοσιεύσεις & Έργο" if is_el else "Publications & Art"
    short_label = "Δισέλιδο Βιογραφικό" if is_el else "2-Page Visual CV"
    pdf_label = "Λήψη PDF" if is_el else "Download PDF"
    print_label = "Εκτύπωση" if is_el else "Print"
    other_lang_label = "English" if is_el else "Ελληνικά"
    other_lang_code = "en" if is_el else "el"

    cur_acad = ' aria-current="page"' if cfg["active"] == "academic" else ""
    cur_pubs = ' aria-current="page"' if cfg["active"] == "publications" else ""
    cur_short = ' aria-current="page"' if cfg["active"] == "short" else ""

    return f"""<a href="#main-content" class="skip-link visually-hidden">{skip_label}</a>
<header class="site-header">
  <div class="header-inner">
    <a class="site-logo" href="{PORTFOLIO_CV_URL}">{home_text}</a>
    <nav class="site-nav" aria-label="{nav_label}">
      <button class="menu-button" type="button" popovertarget="site-menu" popovertargetaction="toggle" aria-controls="site-menu">
        <svg aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" fill="currentColor">
          <rect x="1" y="2.5" width="14" height="1.8" rx="0.9"/>
          <rect x="1" y="7.1" width="14" height="1.8" rx="0.9"/>
          <rect x="1" y="11.7" width="14" height="1.8" rx="0.9"/>
        </svg>
        <span>{menu_label}</span>
      </button>
      <ul id="site-menu" class="site-menu" popover="auto">
        <li><a href="{cfg['acad_href']}"{cur_acad}>{acad_label}</a></li>
        <li><a href="{cfg['pubs_href']}"{cur_pubs}>{pubs_label}</a></li>
        <li><a href="{cfg['short_href']}"{cur_short}>{short_label}</a></li>
        <li><a class="nav-pill" href="{cfg['lang_href']}" lang="{other_lang_code}">{other_lang_label}</a></li>
        <li><a class="nav-pill" href="{cfg['pdf_href']}" download>{pdf_label}</a></li>
        <li><button type="button" class="nav-btn nav-pill" data-print-btn>{print_label}</button></li>
      </ul>
    </nav>
  </div>
</header>"""


def render_part_b_sections(pb, lbl, directing_href=None):
    va = pb["visual_art_full"]
    directing_ref = ""
    if directing_href:
        directing_ref = f'<p>{rich_to_html(lbl["directing_ref_link"].format(href=directing_href))}</p>'

    return f"""    <h3>{lbl['b1']}</h3>
    <p>{rich_to_html(pb['profile'])}</p>

    <h3>{lbl['b2']}</h3>
    {bibs(pb['sci_pubs'])}

    <h3>{lbl['b3']}</h3>
    {bibs(pb['talks_2026'])}

    <h3>{lbl['b4']}</h3>
    {bibs(pb['digital_pubs'])}

    <h3>{lbl['b5']}</h3>
    {sub_h(lbl['b5_1'])}{bibs(pb['essays']['common_intelligence'])}
    {sub_h(lbl['b5_2'])}{bibs(pb['essays']['hub'])}
    {sub_h(lbl['b5_3'])}{bibs(pb['essays']['kulturosupa'])}

    <h3>{lbl['b6']}</h3>
    {bibs(pb['unpublished_studies'])}

    <h3>{lbl['b7']}</h3>
    <h4>{lbl['b7_1']}</h4>
    <p>{rich_to_html(pb['directing_note'])}</p>
    {directing_ref}

    <h4>{lbl['b7_2']}</h4>
    {bibs(pb['performances'])}

    <h4>{lbl['b7_3']}</h4>
    <h5>{lbl['b7_3a']}</h5>
    {bullets(va['exhibitions_video'])}
    <h5>{lbl['b7_3b']}</h5>
    {bullets(va['digital_scenography'])}
    <h5>{lbl['b7_3c']}</h5>
    {bullets(va['scenography_realized'])}
    <p class="indent"><em>{lbl['b7_3c_note']}</em></p>
    {bullets(va['scenography_unproduced'])}
    <h5>{lbl['b7_3d']}</h5>
    {bullets(va['lighting'])}
    <h5>{lbl['b7_3e']}</h5>
    {bullets(va['spatial_mural'])}
    <h5>{lbl['b7_3f']}</h5>
    {bullets(va['graphic_illustration'])}

    <h4>{lbl['b7_4']}</h4>
    {bibs(pb['plays'])}

    <h4>{lbl['b7_5']}</h4>
    {bibs(pb['translations'])}

    <h4>{lbl['b7_6']}</h4>
    {bibs(pb['poetry'])}

    <h4>{lbl['b7_7']}</h4>
    {bibs(pb['manifestos'])}"""


def render_academic_page(lang, data):
    is_el = (lang == "el")
    prefix = "../" if is_el else ""
    nav_cfg = {
        "lang": lang,
        "active": "academic",
        "acad_href": "./index.html",
        "pubs_href": f"{prefix}publications/{'el/' if is_el else ''}index.html",
        "short_href": f"{prefix}short/{'el/' if is_el else ''}index.html",
        "lang_href": f"{'../index.html' if is_el else 'el/index.html'}",
        "pdf_href": f"{prefix}pdf/dimitrios-chatzitheodosiou-academic-cv-{'el' if is_el else 'en'}.pdf",
    }
    navbar_html = render_navbar(nav_cfg)
    lbl = get_scholarly_labels(lang)

    hero = data["hero"]
    t = data["teaching"]
    p = data["prof_exp"]
    pb = data["part_b"]

    edu_html = "".join(
        f'<p class="item-title">{rich_to_html("**" + e["title"] + "**")}</p>'
        + "".join(f'<p{cls_url(d, "indent")}>{rich_to_html(d)}</p>' for d in e["details"])
        for e in data["education"]
    )
    res_html = "".join(
        f'<p class="item-title">{rich_to_html("**" + r["title"] + "**")}</p>'
        f'<p class="meta">{html_mod.escape(r["date"])}</p>'
        f'<p{cls_url(r["desc"], "indent")}>{rich_to_html(r["desc"])}</p>'
        for r in data["research_exp"]
    )
    fp_html = "".join(
        f'<p class="item-title">{rich_to_html("**" + fp["title"] + "**")}</p>'
        f'<p class="meta">{html_mod.escape(fp["date"])}</p>'
        + "".join(f'<p{cls_url(ln, "indent")}>{rich_to_html(ln)}</p>' for ln in fp["desc"].splitlines())
        for fp in data["funded_projects"]
    )

    s15_2_h = f'<h4 id="directing-record"><span class="sub-title">{html_mod.escape(lbl["s15_2"][0])}</span><span class="sub-date">{html_mod.escape(lbl["s15_2"][1])}</span></h4>'

    body_html = f"""<div class="sheet-wrap">
  <main class="cv-sheet">
    <div class="doc-hero">
      <p class="kicker">{html_mod.escape(hero['kicker'])}</p>
      <h1 id="main-content" tabindex="-1">{html_mod.escape(hero['name'])}</h1>
      <p class="doc-sub">{html_mod.escape(hero['subtitle'])}</p>
      <p class="doc-role">{html_mod.escape(hero['role_line'])}</p>
    </div>

    <div id="cv" class="part-banner">
      <div class="pk">{lbl['part_a_k']}</div>
      <h2>{lbl['part_a_t']}</h2>
    </div>

    <h3>{lbl['s1']}</h3>
    <div class="personal-grid">
      <div class="personal-list">
        {"".join(f'<p{cls_url(x)}>{rich_to_html(x)}</p>' for x in data['personal'])}
      </div>
      <div class="photo-box">
        <img src="{prefix}assets/portrait-academic.jpg" alt="{lbl['photo_alt']}" width="486" height="418">
      </div>
    </div>

    <h3>{lbl['s2']}</h3>
    {"".join(f'<p{cls_url(x)}>{rich_to_html(x)}</p>' for x in data['profiles'])}

    <h3>{lbl['s3']}</h3>
    {edu_html}

    <h3>{lbl['s4']}</h3>
    {bullets(data['training'])}

    <h3>{lbl['s5']}</h3>
    {res_html}

    <h3>{lbl['s6']}</h3>
    {fp_html}

    <h3>{lbl['s7']}</h3>
    {bibs(data['selected_pubs'])}
    <div class="callout">{rich_to_html(data['selected_pubs_note'])}</div>

    <h3>{lbl['s8']}</h3>
    {bibs(data['conferences'])}

    <h3>{lbl['s9']}</h3>
    {bullets(data['visual_summary'])}

    <h3>{lbl['s10']}</h3>
    {bullets(data['honours'])}

    <h3>{lbl['s11']}</h3>
    {bullets(data['languages'])}

    <h3>{lbl['s12']}</h3>
    {bullets(data['tech_skills'])}

    <h3>{lbl['s13']}</h3>
    {bullets(data['other_skills'])}

    <h3>{lbl['s14']}</h3>
    {sub_h(lbl['s14_1'])}{bullets(t['university'])}
    {sub_h(lbl['s14_2'])}{bullets(t['postsecondary'])}
    {sub_h(lbl['s14_3'])}{bullets(t['seminars'])}
    {sub_h(lbl['s14_4'])}{bullets(t['drama_school'])}
    {sub_h(lbl['s14_5'])}{bullets(t['dance_teaching'])}
    {sub_h(lbl['s14_6'])}{bullets(t['martial_arts'])}

    <h3>{lbl['s15']}</h3>
    {sub_h(lbl['s15_1'])}{bullets(p['production'])}
    {s15_2_h}{bullets(p['directing'])}
    {sub_h(lbl['s15_3'])}{bullets(p['unproduced_studies'])}
    <p><em>{lbl['unprod_note']}</em></p>
    {sub_h(lbl['s15_4'])}{bullets(p['acting'])}
    {sub_h(lbl['s15_5'])}{bullets(p['choreography'])}
    {sub_h(lbl['s15_6'])}{bullets(p['admin_other'])}

    <h3>{lbl['s16']}</h3>
    {bullets(data['governance'])}

    <div id="publications" class="part-banner part-break">
      <div class="pk">{lbl['part_b_k']}</div>
      <h2>{lbl['part_b_t']}</h2>
      <div class="ps">{lbl['part_b_s']}</div>
    </div>

{render_part_b_sections(pb, lbl)}
  </main>
</div>
<footer class="web-footer web-only">
  <p>{lbl['footer_line']} · <a href="{PORTFOLIO_URL}">{lbl['back_port']}</a></p>
</footer>"""

    el_print_override = ""
    if is_el:
        el_print_override = (
            '\n<style>@media print { @page { '
            '@top-right { content: "Δημήτριος Χατζηθεοδοσίου · Ακαδημαϊκό Βιογραφικό & Κατάλογος Έργου · Δεκέμβριος 2026"; } '
            '@bottom-right { content: "Σελίδα " counter(page); } '
            "} }</style>"
        )

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html_mod.escape(lbl['title'])}</title>
<link rel="stylesheet" href="{prefix}assets/styles-academic.css">{el_print_override}
<script src="{prefix}assets/nav.js" defer></script>
</head>
<body>
{navbar_html}
{body_html}
</body>
</html>"""


def render_publications_page(lang, data):
    is_el = (lang == "el")
    prefix = "../../" if is_el else "../"
    acad_href = "../../el/index.html" if is_el else "../index.html"
    directing_href = f"{acad_href}#directing-record"
    nav_cfg = {
        "lang": lang,
        "active": "publications",
        "acad_href": acad_href,
        "pubs_href": "./index.html",
        "short_href": f"{prefix}short/{'el/' if is_el else ''}index.html",
        "lang_href": f"{'../index.html' if is_el else 'el/index.html'}",
        "pdf_href": f"{prefix}pdf/dimitrios-chatzitheodosiou-publications-{'el' if is_el else 'en'}.pdf",
    }
    navbar_html = render_navbar(nav_cfg)
    lbl = get_scholarly_labels(lang)
    hero = data["hero"]
    pb = data["part_b"]

    id_bar_title = "Ακαδημαϊκή Ταυτότητα & Αποθετήρια" if is_el else "Scholarly Identifiers & Archives"
    cv_link_label = "Πλήρες Ακαδημαϊκό Βιογραφικό" if is_el else "Full Academic Curriculum Vitae"

    id_lines = [
        f"**{id_bar_title}:** [dchatziaa@film.auth.gr](mailto:dchatziaa@film.auth.gr) · "
        f"[ORCID: 0009-0007-1527-1662](https://orcid.org/0009-0007-1527-1662) · "
        f"[Google Scholar](https://scholar.google.com/citations?user=aqbhV4oAAAAJ) · "
        f"[ResearchGate](https://www.researchgate.net/profile/Dimitrios-Chatzitheodosiou?ev=hdr_xprf) · "
        f"[Academia.edu](https://auth.academia.edu/DimitriosChatzitheodosiou)",
        f"**{'Εκδοτικές & Ανοιχτές Πλατφόρμες' if is_el else 'Editorial & Open-Source Platforms'}:** "
        f"[GitHub: Dimimagine](https://github.com/Dimimagine) · "
        f"[Deuskouros Pheonix Hub](https://hub.deuskouros.org/) · "
        f"[Common Intelligence](https://commonintelligence.substack.com/) · "
        f"[{cv_link_label}]({acad_href})",
    ]

    if is_el:
        print_override = (
            '\n<style>@media print { @page { '
            '@top-right { content: "Δημήτριος Χατζηθεοδοσίου · Κατάλογος Δημοσιευμάτων & Έργου · Δεκέμβριος 2026"; } '
            '@bottom-right { content: "Σελίδα " counter(page); } '
            "} }</style>"
        )
    else:
        print_override = (
            '\n<style>@media print { @page { '
            '@top-right { content: "Dimitrios Chatzitheodosiou · Record of Publications & Artistic Work · December 2026"; } '
            '@bottom-right { content: "Page " counter(page); } '
            "} }</style>"
        )

    body_html = f"""<div class="sheet-wrap">
  <main class="cv-sheet">
    <div class="doc-hero">
      <p class="kicker">{html_mod.escape(lbl['pubs_kicker'])}</p>
      <h1 id="main-content" tabindex="-1">{html_mod.escape(hero['name'])}</h1>
      <p class="doc-sub">{html_mod.escape(lbl['pubs_sub'])}</p>
      <p class="doc-role">{html_mod.escape(hero['role_line'])}</p>
    </div>

    <div class="pub-id-bar">
      <h2 class="visually-hidden">{id_bar_title}</h2>
      {"".join(f"<p>{rich_to_html(ln)}</p>" for ln in id_lines)}
    </div>

    <div id="publications" class="part-banner">
      <div class="pk">{lbl['part_b_k']}</div>
      <h2>{lbl['part_b_t']}</h2>
      <div class="ps">{lbl['part_b_s']}</div>
    </div>

{render_part_b_sections(pb, lbl, directing_href=directing_href)}
  </main>
</div>
<footer class="web-footer web-only">
  <p>{lbl['footer_line']} · <a href="{PORTFOLIO_CV_URL}">{lbl['back_port']}</a></p>
</footer>"""

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html_mod.escape(lbl['pubs_title'])}</title>
<link rel="stylesheet" href="{prefix}assets/styles-academic.css">{print_override}
<script src="{prefix}assets/nav.js" defer></script>
</head>
<body>
{navbar_html}
{body_html}
</body>
</html>"""


def render_skill_list(items):
    rows = []
    for name, level, pct in items:
        rows.append(
            f'<li class="skill-row">'
            f'<div class="skill-meta"><span>{html_mod.escape(name)}</span>'
            f'<span class="skill-level">{html_mod.escape(level)}</span></div>'
            f'<div class="skill-track" aria-hidden="true"><span class="skill-fill" style="inline-size: {pct}%;"></span></div>'
            f'</li>'
        )
    return f'<ul class="skill-list">{"".join(rows)}</ul>'


def render_timeline(items):
    rows = []
    for item in items:
        if len(item) == 3 and isinstance(item[2], list):
            date, title, buls = item
            inner = (
                f'<p class="tl-title">{html_mod.escape(title)}</p>'
                f'<ul class="tl-bullets">{"".join(f"<li>{html_mod.escape(b)}</li>" for b in buls)}</ul>'
            )
        else:
            date, title, sub = item
            inner = f'<p class="tl-title">{html_mod.escape(title)}</p><p class="tl-sub">{html_mod.escape(sub)}</p>'
        rows.append(f'<div class="tl-row"><div class="tl-date">{html_mod.escape(date)}</div><div class="tl-body">{inner}</div></div>')
    return f'<div class="edu-list">{"".join(rows)}</div>'


def render_short_page(lang, d):
    is_el = (lang == "el")
    prefix = "../../" if is_el else "../"
    nav_cfg = {
        "lang": lang,
        "active": "short",
        "acad_href": f"{prefix}{'el/' if is_el else ''}index.html",
        "pubs_href": f"{prefix}publications/{'el/' if is_el else ''}index.html",
        "short_href": "./index.html",
        "lang_href": f"{'../index.html' if is_el else 'el/index.html'}",
        "pdf_href": f"{prefix}pdf/dimitrios-chatzitheodosiou-short-cv-{'el' if is_el else 'en'}.pdf",
    }
    navbar_html = render_navbar(nav_cfg)
    portrait_alt = "Δημήτριος Χατζηθεοδοσίου, Σκηνοθέτης και Ερευνητής ΤΝ" if is_el else "Dimitrios Chatzitheodosiou, Theatre Director and AI Researcher"
    logo_alt = "Προσωπικό λογότυπο Δημητρίου Χατζηθεοδοσίου: σκηνοθετική καρέκλα με έμβλημα κυκλωμάτων ΤΝ" if is_el else "Personal emblem of Dimitrios Chatzitheodosiou: director's chair with AI circuit motif"
    back_port = "Επιστροφή στο Artistic Portfolio" if is_el else "Back to Artistic Portfolio"
    colophon = (
        "Πλήρες Βιογραφικό &amp; Δημοσιεύσεις: dimimagine.github.io/cv/el/ · Δημόσια έκδοση · Δεκέμβριος 2026"
        if is_el
        else "Complete CV &amp; Publications: dimimagine.github.io/cv/ · Unsigned public edition · Dec 2026"
    )

    contact_rows = []
    for label, val, href in d["contact_items"]:
        val_html = f'<a href="{href}">{html_mod.escape(val)}</a>' if href else html_mod.escape(val)
        contact_rows.append(f'<li><span class="contact-label">{html_mod.escape(label)}</span>{val_html}</li>')

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html_mod.escape(d['title'])}</title>
<link rel="stylesheet" href="{prefix}assets/fonts.css">
<link rel="stylesheet" href="{prefix}assets/styles-short.css">
<script src="{prefix}assets/nav.js" defer></script>
</head>
<body>
{navbar_html}
<main class="pages-stage">
  <div class="cv-sheet sheet-1">
    <aside class="sidebar">
      <div class="sidebar-pad">
        <div class="side-block brand-top">
          <h1 id="main-content" tabindex="-1">{html_mod.escape(d['name'])}</h1>
          <p class="brand-role">{html_mod.escape(d['p1_role'])}</p>
        </div>

        <section class="side-block">
          <h2 class="side-h">{html_mod.escape(d['sidebar_contact_h'])}</h2>
          <ul class="contact-list">{"".join(contact_rows)}</ul>
        </section>

        <section class="side-block">
          <h2 class="side-h">{html_mod.escape(d['languages_h'])}</h2>
          {render_skill_list(d['languages'])}
        </section>

        <section class="side-block">
          <h2 class="side-h">{html_mod.escape(d['soft_h'])}</h2>
          {render_skill_list(d['soft_skills'])}
        </section>
      </div>
    </aside>

    <div class="main-col">
      <p class="bio-lead">{html_mod.escape(d['bio'])}</p>
      <section class="main-block">
        <h2 class="main-h">{html_mod.escape(d['edu_h'])}</h2>
        {render_timeline(d['education'])}
      </section>
      <section class="main-block">
        <h2 class="main-h">{html_mod.escape(d['exp_p1_h'])}</h2>
        {render_timeline(d['exp_p1'])}
      </section>
    </div>
  </div>

  <div class="cv-sheet sheet-2">
    <aside class="sidebar">
      <img class="p2-portrait" src="{prefix}assets/portrait-short.jpg" alt="{portrait_alt}" width="648" height="424">
      <div class="sidebar-pad">
        <div class="p2-logo-wrap">
          <img src="{prefix}assets/director-logo.png" alt="{logo_alt}" width="210" height="222">
        </div>
        <div class="brand-top">
          <p class="p2-name">{html_mod.escape(d['name'])}</p>
          <p class="brand-role">{html_mod.escape(d['p2_role'])}</p>
          <p class="brand-creds">{html_mod.escape(d['creds'])}</p>
          <p class="stage-name">{html_mod.escape(d['stage_name'])}</p>
        </div>
      </div>

      <div class="sidebar-band-slate">
        <h2 class="side-h">{html_mod.escape(d['p2_tech_h'])}</h2>
        {render_skill_list(d['p2_tech'])}
      </div>

      <div class="sidebar-band-sage">
        <h2 class="side-h">{html_mod.escape(d['p2_craft_h'])}</h2>
        {render_skill_list(d['p2_craft'])}
      </div>
    </aside>

    <div class="main-col">
      <section class="main-block">
        <h2 class="main-h">{html_mod.escape(d['exp_p2_h'])}</h2>
        {render_timeline(d['exp_p2'])}
      </section>
      <section class="main-block">
        <h2 class="main-h">{html_mod.escape(d['ach_h'])}</h2>
        <ol class="ach-list">
          {"".join(f"<li>{a}</li>" for a in d['achievements'])}
        </ol>
      </section>
      <p class="print-colophon">{colophon}</p>
    </div>
  </div>
</main>
<footer class="web-footer web-only">
  <p>{html_mod.escape(d['footer_note'])} · <a href="{PORTFOLIO_CV_URL}">{back_port}</a></p>
</footer>
</body>
</html>"""


def main():
    gr_data = load_greek_cv_data()
    en_data = get_en_cv_data()
    short_data = get_short_cv_data()

    outputs = [
        (os.path.join(BASE_DIR, "index.html"), render_academic_page("en", en_data)),
        (os.path.join(BASE_DIR, "el", "index.html"), render_academic_page("el", gr_data)),
        (os.path.join(BASE_DIR, "publications", "index.html"), render_publications_page("en", en_data)),
        (os.path.join(BASE_DIR, "publications", "el", "index.html"), render_publications_page("el", gr_data)),
        (os.path.join(BASE_DIR, "short", "index.html"), render_short_page("en", short_data["en"])),
        (os.path.join(BASE_DIR, "short", "el", "index.html"), render_short_page("el", short_data["el"])),
    ]
    for path, content in outputs:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[OK] Wrote {os.path.relpath(path, BASE_DIR)} ({len(content):,} chars)")


if __name__ == "__main__":
    main()
