---
title: "auto-multiple-choice-annotate(1)"
name: "auto-multiple-choice-annotate"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auto-multiple-choice-annotate/"
description: "auto-multiple-choice-annotate – completed answer sheets annotation after marking for AMC multiple choice exams."
---

<p>auto-multiple-choice-annotate – completed answer sheets annotation after marking for AMC multiple choice exams.</p> <h2>SYNOPSIS</h2>
<pre><code>auto-multiple-choice annotate --project project-dir --names-file students.csv [annotation options...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>auto-multiple-choice annotate</b> command annotates papers scans with scores for all questions, global score and mark, resulting in PDF files (one for each student, or one single file).</p> <h3>General options</h3>
<p><b>--project </b><b></b><i>project-dir</i></p>
<p>sets the project name or directory.</p>
<p><b>--data </b><b></b><i>project-data-dir</i></p>
<p>gives the directory where data files are (default value is <i>project-dir</i>/data).</p>
<p><b>--pdf-dir </b><b></b><i>pdf-dir</i></p>
<p>sets the project pdf directory, where to output annotated scans (default value is <i>project-dir</i>/cr/corrections/pdf).</p>
<p><b>--names-file </b><b></b><i>students-list.csv</i></p>
<p>sets the students list file name.</p>
<p><b>--names-encoding </b><b></b><i>encoding</i></p>
<p>selects an encoding for file <i>students-list.csv</i> (default is utf-8).</p>
<p><b>--association-key </b><b></b><i>key</i></p>
<p>sets the key (column name in the students list file) that is used for association. Default value is stored in the database from value actually used for association, so this option should not be used.</p>
<p><b>--subject </b><b></b><i>subject.pdf</i></p>
<p>sets the path to the PDF question file (default is <i>project-dir</i>/DOC-sujet.pdf).</p>
<p><b>--compose </b><b></b><i>mode</i></p>
<p>use this option if you want to take pages from the subject when there is no boxes to be filled on them (for example, question pages before the annotated answer sheet). When <i>mode</i> equals 1, the pages are taken from the subject, are filled or not according to the student's answers (the same as on the answer sheet), and the same correction marks are drawn as on the answer sheet. When mode equals 2, the pages are taken from the corrected answer sheet (so the ticked answers are the correct ones), and no correction marks are drawn.</p>
<p><b>--corrected </b><b></b><i>corrected.pdf</i></p>
<p>sets the path to the PDF corrected subject (default is <i>project-dir</i>/DOC-corrected.pdf). If not present, this file will be built using values from options <b>--n-copies</b>, <b>--with</b>, <b>--filter</b> and <b>--filtered-source</b>).</p>
<p><b>--darkness-threshold </b><b></b><i>t</i></p>
<p>sets the darkness threshold. Default value is stored in the database from value actually used for scoring, so this option should not be used.</p>
<p><b>--darkness-threshold-up </b><b></b><i>upper_t</i></p>
<p>sets the upper darkness threshold. Default value is stored in the database from value actually used for scoring, so this option should not be used.</p>
<p><b>--csv-build-name </b><b></b><i>name-model</i></p>
<p>sets the model for building students names from the students list file. Default value is '(nom|surname) (prenom|name)', so that the name is built using the nom column content (or the surname column if the nom column does not exist), followed by the content of the prenom column (or the name column), so that the result should be OK for French or English simple CSV files.</p>
<p><b>--id-file </b><b></b><i>ids.txt</i></p>
<p>gives a filename where to find the ids of copies to annotate (one per line, either the student number if photocopy mode is off, or <i>student</i>:<i>copy</i> if the photocopy mode is on). If no file is given, then all copies will be annotated.</p>
<p><b>--debug </b><b></b><i>file.log</i></p>
<p>gives a file to fill with debugging information.</p> <h3>PDF output options</h3>
<p><b>--single-output</b></p>
<p>use this option if you need all annotated copies in a single PDF file. Default behavior is to build one PDF file per student.</p>
<p><b>--sort </b><b></b><i>s</i></p>
<p>sets the sort key (only useful when using <b>--single-output</b>): use</p><p>l</p>
<p>to keep students in the same order as in the students list file.</p>
<p>m</p>
<p>to sort students according to their marks.</p>
<p>i</p>
<p>to sort students according to the copy id.</p>
<p>n</p>
<p>to sort students according to their names.</p> <p><b>--filename-model </b><b></b><i>model</i></p>
<p>sets a file name model for annotated PDFs. In this model, some sequences will be substituted:</p><p>(ID)</p>
<p>is replaced by the student's name (see <b>--csv-build-name</b>).</p>
<p>(N)</p>
<p>is replaced by the student number.</p>
<p>(<i>COL</i>)</p>
<p>is replaced by the value of column <i>COL</i> in the students list for the current student.</p>
<p>The default value is '(N)-(ID).pdf'.</p> <h3>Source file options</h3>
<p>These options are used when the <b>--corrected</b> path points to a non-existing file, so that this file can be rebuilt.</p>
<p><b>--src </b><b></b><i>mcq-source-file</i><b> --n-copies </b><b></b><i>n</i><b> --with </b><b></b><i>latex-engine</i><b> --filter </b><b></b><i>filter-name</i><b> --filtered-source </b><b></b><i>fs.tex</i></p>
<p>see <b>auto-multiple-choice-prepare</b>(1).</p> <h3>Options for embedded scans</h3>
<p>When present, scans are embedded in the annotated PDF file. The following options control the quality of the embedded scans, to reduce the annotated file size.</p>
<p><b>--embedded-max-size </b><b></b><i>maxsize</i></p>
<p>sets the maximal size for scans (in the format <i>width</i>x<i>height</i>, in pixels). Default value is the empty string, which means there is no maximum size. Scans that are larger will be reduced before being included in the annotated file.</p>
<p><b>--embedded-format </b><b></b><i>format</i></p>
<p>sets the format for scans inclusion: <i>jpeg</i> or <i>png</i>.</p>
<p><b>--embedded-jpeg-quality </b><b></b><i>quality</i></p>
<p>sets the JPEG quality (from 1 to 100) for jpeg embedded scans.</p> <h3>Annotation options</h3>
<p>These options controls what kind of annotations are being to be drawn.</p>
<p><b>--font-size </b><b></b><i>fs</i></p>
<p>sets the font size, in points, for annotations.</p>
<p><b>--text-color </b><b></b><i>color</i></p>
<p>text color for annotations. Default value is <i>red</i>.</p>
<p><b>--verdict </b><b></b><i>header</i></p>
<p>sets the text header to be printed on each first page of the students copies. This text may contain CR characters for multi-line headers. Some sequences are substituted in it:</p><p>%S</p>
<p>is replaced by the student total score.</p>
<p>%M</p>
<p>is replaced by the maximum total score.</p>
<p>%s</p>
<p>is replaced by the student mark.</p>
<p>%m</p>
<p>is replaced by the maximum mark.</p>
<p>%(ID)</p>
<p>is replaced by the student's name.</p>
<p>%(<i>COL</i>)</p>
<p>is replaced by the value of column <i>COL</i> in the students list for the current student.</p> <p><b>--position </b><b></b><i>pos</i></p>
<p>sets the position where question scores are to be written:</p><p>marge</p>
<p>the scores will be written in the left margin</p>
<p>marges</p>
<p>the scores will be written in the closest margin (left or right).</p>
<p>case</p>
<p>the scores will be written near the boxes</p>
<p>none</p>
<p>the scores won't be written.</p> <p>--verdict-question <i>perl-expression</i></p>
<p>sets the text to be printed next to all questions, through a perl expression to be evaluated (if you need a simple text, simply quote it with &quot;). Some sequences are substituted in it before evaluation:</p><p>%S</p>
<p>is replaced by the student score for this question.</p>
<p>%M</p>
<p>is replaced by the maximum score for this question.</p>
<p>%s</p>
<p>is the same as %S, but rounded to <i>nc</i> significant digits (see option <b>--ch-sign</b>).</p>
<p>%m</p>
<p>is the same as %M, but rounded to <i>nc</i> significant digits (see option <b>--ch-sign</b>).</p>
<p>A standard value for this option is &quot;\&quot;%s/%m\&quot;&quot;. You can also use tests (with the perl syntax ( TEST ? IF-YES : IF-NO )) to write <i>Valid</i> if the score is the maximal score, or <i>Failed</i> if not, using</p>
 <pre>--verdict-question &quot;(%S==%M ? \&quot;Valid\&quot; : \&quot;Failed\&quot;)&quot;</pre> <p>--verdict-question-cancelled <i>perl-expression</i></p>
<p>same as <b>--verdict-question</b>, but applies for cancelled questions (see allowempty scoring strategy). The default value is &quot;X&quot;.</p>
<p><b>--indicatives</b></p>
<p>use this option to request boxes annotation for indicative questions (these questions' scores won't be taken into account while computing the global score. The correct/wrong status is often irrelevant for these questions, so there is no point correcting the corresponding boxes).</p>
<p><b>--line-width </b><b></b><i>width</i></p>
<p>sets the line width (in points) when drawing symbols to correct answers.</p>
<p><b>--symbols </b><b></b><i>symbols-definition</i></p>
<p>defines how boxes will be annotated. symbols-definition is a comma separated list of <i>H</i>-<i>A</i>:<i>shape</i>:<i>color</i> constructs, where <i>H</i> is 0 or 1 depending on whether the box has to be checked or not, <i>A</i> is 0 or 1 depending on whether the box is actually checked or not, <i>shape</i> is one of none, circle, mark, box and <i>color</i> is a color (name or #RGB, see ImageMagick or GraphicsMagick documentation for details).</p><p>Default value is &quot;0-0:none,0-1:circle:red,1-0:mark:red,1-1:mark:blue&quot;.</p> <h3>Lengths</h3>
<p>The following length can be given with a unit (in, ft, pt, cm or mm).</p>
<p><b>--dist-to-box </b><b></b><i>d</i></p>
<p>sets the distance from the boxes (going left) where to write questions scores when using <b>--position case</b>.Defaults to 1cm.</p>
<p><b>--dist-margin </b><b></b><i>d</i></p>
<p>sets the margin size. Defaults to 5mm.</p>
<p><b>--dist-margin-global </b><b></b><i>d</i></p>
<p>sets the margin size for the header. Defaults to 3mm.</p> <h2>AUTHORS</h2>
<p><b>Alexis Bienvenüe</b> &lt;paamc@passoire.fr&gt;</p>
<p>Main author</p>
<p><b>Anirvan Sarkar</b></p>
<p>Author and Editor</p>
<p><b>Hiroto Kagotani</b></p>
<p>Editor</p>
<p><b>Frédéric Bréal</b></p>
<p>Author and Editor</p>
<p><b>Jean Bérard</b></p>
<p>Translation from French</p>
<p><b>Georges Khaznadar</b></p>
<p>Translation from French</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2025 Alexis Bienvenüe <br/>
</p>
<p>This document can be used according to the terms of the GNU General Public License, version 2 or later.</p>
