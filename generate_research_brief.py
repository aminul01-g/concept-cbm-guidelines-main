"""Build the one-page research brief (Concept-CBM-Research-Brief.pdf).

All numbers are copied from the audited report, manuscript and result artifacts in this repo.
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle)

HERE = Path(__file__).resolve().parent
OUT = HERE / "Concept-CBM-Research-Brief.pdf"

NAVY = colors.HexColor("#13294B")
TEAL = colors.HexColor("#0F7B7B")
GREY = colors.HexColor("#555555")
LIGHT = colors.HexColor("#F1F5F9")
RULE = colors.HexColor("#C7D2DE")


def find_font(bold=False):
    candidates = [
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/TTF/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for c in candidates:
        if Path(c).exists():
            return c
    return None


fb, fr = find_font(True), find_font(False)
BODY_FONT = "Helvetica"
BOLD_FONT = "Helvetica-Bold"
if fb and fr:
    pdfmetrics.registerFont(TTFont("BriefSans", fr))
    pdfmetrics.registerFont(TTFont("BriefSans-Bold", fb))
    BODY_FONT, BOLD_FONT = "BriefSans", "BriefSans-Bold"

S = {
    "kicker": ParagraphStyle("kicker", fontName=BOLD_FONT, fontSize=8, textColor=TEAL,
                             leading=10, spaceAfter=2),
    "title": ParagraphStyle("title", fontName=BOLD_FONT, fontSize=16, textColor=NAVY,
                            leading=20, spaceAfter=3),
    "sub": ParagraphStyle("sub", fontName=BODY_FONT, fontSize=8.8, textColor=GREY,
                          leading=11.5, spaceAfter=2),
    "h": ParagraphStyle("h", fontName=BOLD_FONT, fontSize=9.5, textColor=NAVY,
                        leading=12, spaceBefore=6, spaceAfter=3),
    "body": ParagraphStyle("body", fontName=BODY_FONT, fontSize=8.4, textColor=colors.black,
                           leading=11.0, alignment=TA_LEFT),
    "small": ParagraphStyle("small", fontName=BODY_FONT, fontSize=7.4, textColor=GREY,
                            leading=9.5),
    "cardnum": ParagraphStyle("cardnum", fontName=BOLD_FONT, fontSize=14.5, textColor=NAVY,
                              leading=16.5, alignment=1),
    "cardlab": ParagraphStyle("cardlab", fontName=BODY_FONT, fontSize=6.6, textColor=GREY,
                              leading=8.0, alignment=1),
    "bullet": ParagraphStyle("bullet", fontName=BODY_FONT, fontSize=8.2,
                             leading=10.7, leftIndent=9, firstLineIndent=-9, spaceAfter=1.4),
}


def card(num, label):
    return [Paragraph(num, S["cardnum"]), Paragraph(label, S["cardlab"])]


story = []
story.append(Paragraph("MD AMINUL ISLAM BHUIYAN AMIN &nbsp;·&nbsp; APPLIED ML RESEARCH", S["kicker"]))
story.append(Paragraph("Cross-fitted concept bottlenecks on Derm7pt: equivalence testing, folding sensitivity, and the filtered-pool effect",
                       S["title"]))
story.append(Paragraph("With AL Imran Khan and Parvez Hasan Sharif · Supervisor: Ashifur Rahman (ASR), CSE, BUBT "
                       "&nbsp;·&nbsp; github.com/aminul01-g/concept-cbm-guidelines-main", S["sub"]))
story.append(Spacer(1, 4))

cards = Table(
    [[card("54 pp.", "research project report<br/>· 17 pp. journal manuscript in submission/"),
      card("±0.03", "soft-CBM equivalence at 90% DeLong CI<br/>pooled — not ±0.02"),
      card("13/13", "Cycle-2 tests pass<br/>· frozen SHA-256 manifest")]],
    colWidths=[60 * mm, 62 * mm, 62 * mm],
)
cards.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
    ("BOX", (0, 0), (-1, -1), 0.4, RULE),
    ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.white),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
story.append(cards)

story.append(Paragraph("What we built and asked", S["h"]))
story.append(Paragraph(
    "A concept bottleneck model (CBM) routes a skin-lesion classifier through clinically named dermoscopic "
    "concepts (pigment network, dots and globules, blue-whitish veil). We asked whether that mediation costs "
    "diagnostic discrimination — and whether the answer survives cross-fitted label-head training, an explicit "
    "equivalence margin, diagnosis-prefix-grouped folds, and removal of a label-dependent pool filter. Using "
    "frozen ResNet-50, CLIP ViT-B/16 and DermLIP features, 10×5 repeated cross-validation, DeLong/TOST "
    "equivalence testing against preregistered margins (0.05/0.03/0.02), leave-one-prefix-out and a prefix-"
    "permutation null, an exactly reconstructed unfiltered 609-case pool, per-concept value decomposition, a "
    "calibration re-audit, cross-cohort transfer, a guideline-prompted LLM experiment, prefix debiasing and "
    "concept-label-noise sensitivity, we measured when CBM equivalence claims actually hold.", S["body"]))

story.append(Paragraph("Selected findings (Cycle 2, confirmatory)", S["h"]))
findings = [
    "<b>Soft CBM is equivalent to the black box at ±0.03 AUROC pooled — not ±0.02.</b> "
    "ResNet-50 −0.003, 90% DeLong CI [−0.027, +0.021]; CLIP −0.004, [−0.024, +0.016]; per-repeat "
    "single-model gaps −0.006 and −0.004.",
    "<b>Hard (argmax) CBM trails robustly</b> under every protocol examined: −0.054 (ResNet-50) and "
    "−0.072 (CLIP) per-repeat grouped.",
    "<b>Cross-fitting slightly lowered AUROC</b> versus the legacy in-sample protocol (soft −0.001 to "
    "−0.004; hard grouped ResNet-50 −0.010): the legacy protocol was mildly optimistic.",
    "<b>The asymmetric pool filter flatters every condition.</b> On the unfiltered 609-case pool the "
    "pooled soft gap widens to −0.020; oracle AUROC 0.957 → 0.924; seven-point rule 0.953 → 0.926.",
    "<b>Prefix identity carries the grouping effect.</b> Permuted-prefix folds behave like random folds "
    "(pooled BB 0.795–0.798 vs 0.804 random, 0.778 grouped; 3 permutations, descriptive); LOPO tracks "
    "grouped per-repeat.",
    "<b>Concept value and calibration.</b> Seven-concept soft CBM is within +0.010/−0.002 AUROC of the "
    "black box; dots-and-globules is strongest single concept, dropping blue-whitish veil hurts most. "
    "Discrimination ≠ calibration: ResNet-50 soft slope 0.68 → 1.23 (ECE 0.054); CLIP BB slope 1.01.",
    "<b>Legacy-protocol context (Sessions 30–36).</b> Folding changes BB AUROC by +0.026/+0.013; "
    "3-level vs binary oracle differs by −0.002 despite a 97.38% accuracy ceiling; transfer is "
    "direction-dependent; a guideline prompt changes bank choice 9/9 with no downstream gain "
    "(−0.016 [−0.066, +0.035]); prefix debiasing (−0.008) and 20% noise (−0.045 / −0.121) are negative.",
]
for f in findings:
    story.append(Paragraph("•&nbsp;&nbsp;" + f, S["bullet"]))

story.append(Paragraph("Methods and engineering skills", S["h"]))
story.append(Paragraph(
    "<b>Statistics &amp; inference:</b> AUROC, DeLong paired intervals, TOST equivalence testing, Hanley–McNeil SE, "
    "bootstrap CIs, Wilcoxon signed-rank tests, Holm correction, calibration slope/intercept, ECE, Brier score.<br/>"
    "<b>Evaluation design:</b> repeated stratified and grouped CV, cross-fitted label heads (stacked generalization), "
    "leave-one-prefix-out, prefix-permutation null, unfiltered-pool reconstruction, preregistered protocols.<br/>"
    "<b>Engineering:</b> Python, NumPy, pandas, scikit-learn, SciPy, matplotlib, PyTorch / OpenCLIP, pytest, "
    "Jupyter, Git, LaTeX; frozen-artifact SHA-256 manifests and automated submission validation.", S["body"]))

story.append(Paragraph("Why it stands out", S["h"]))
story.append(Paragraph(
    "Every claim is tied to a released result artifact. The study was preregistered, executed, audited and packaged "
    "for submission: a 54-page thesis report, a 17-page Elsevier-format manuscript targeting Artificial Intelligence "
    "in Medicine, a 3-page supplementary PDF generated from result artifacts, and data/code/ethics/reproducibility "
    "statements. Negative and inconclusive results are reported as such, and the limitations — label-dependent "
    "filtering, no patient identifiers, frozen linear heads, ensemble pooled estimands and no clinician validation — "
    "are stated explicitly.", S["body"]))

story.append(Spacer(1, 2))
story.append(Paragraph(
    "<b>Repository:</b> github.com/aminul01-g/concept-cbm-guidelines-main &nbsp;·&nbsp; "
    "<b>Report:</b> Concept-CBM-Report-Overleaf/Concept-CBM-Final-Report.pdf &nbsp;·&nbsp; "
    "<b>Manuscript:</b> submission/manuscript/main.pdf &nbsp;·&nbsp; <b>Audit trail:</b> research_audit/", S["small"]))

doc = BaseDocTemplate(
    str(OUT), pagesize=A4,
    leftMargin=15 * mm, rightMargin=15 * mm, topMargin=13 * mm, bottomMargin=12 * mm,
    title="Concept-CBM Research Brief — Md Aminul Islam Bhuiyan Amin",
    author="Md Aminul Islam Bhuiyan Amin",
)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.4)
    canvas.line(15 * mm, 11 * mm, A4[0] - 15 * mm, 11 * mm)
    canvas.setFont(BODY_FONT, 6.8)
    canvas.setFillColor(GREY)
    canvas.drawString(15 * mm, 7.5 * mm,
                      "Concept-CBM Guidelines · Research brief · github.com/aminul01-g/concept-cbm-guidelines-main")
    canvas.drawRightString(A4[0] - 15 * mm, 7.5 * mm, "1 / 1")
    canvas.restoreState()


frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([PageTemplate(id="main", frames=frame, onPage=footer)])
doc.build(story)
print("written", OUT, OUT.stat().st_size)
