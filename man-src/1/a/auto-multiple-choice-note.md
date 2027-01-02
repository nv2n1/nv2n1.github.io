---
title: "auto-multiple-choice-note(1)"
name: "auto-multiple-choice-note"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auto-multiple-choice-note/"
description: "auto-multiple-choice-note – computes marks after scans data capture for AMC multiple choice exams."
---

<p>auto-multiple-choice-note – computes marks after scans data capture for AMC multiple choice exams.</p> <h2>SYNOPSIS</h2>
<pre><code>auto-multiple-choice note --data project-data-dir [--seuil threshold] [--grain granularity] [--arrondi rounding] [--notemin min] [--notemax max] [--no-plafond | --plafond]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>auto-multiple-choice note</b> command computes marks for all students from the scoring strategy extracted from the LaTeX source file by <b>auto-multiple-choice-prepare</b>(1) and from the data capture reports made by <b>auto-multiple-choice-analyse</b>(1).</p>
<p><b>--data </b><b></b><i>project-data-dir</i></p>
<p>gives the directory where data files are (see for example <b>auto-multiple-choice-meptex</b>(1)).</p>
<p><b>--seuil </b><b></b><i>threshold</i></p>
<p>gives the black ratio threshold for deciding whether a box is ticked or not. When deciding whether a box is checked or not, <b>auto-multiple-choice note</b> compares the black ratio (number of black pixels over total number of pixels) to <i>threshold</i>. If the black ratio is greater then <i>threshold</i>, the box is declared to be checked. Standard values can be 0.15 in the standard layout, or 0.5 for separate answer sheet layout (in this last case, letters are drawn in the boxes, and the students are told to fill the boxes entirely).</p>
<p><b>--seuil-up </b><b></b><i>upper_threshold</i></p>
<p>gives the black ratio threshold over which a box is considered as not being ticked. You can set this value to (for example) 0.6 to allow students to cancel a ticked box filling it completely: if the black ratio is between <i>threshold</i> and <i>upper_threshold</i>, the box is considered as being ticked, but if the black ratio is greater than <i>upper_threshold</i> (for example when the box is filled), the box is considered as not being ticked. The default value is 1.0, so that this feature is disabled.</p>
<p><b>--grain </b><b></b><i>granularity</i><b> --arrondi </b><b></b><i>rounding</i></p>
<p>ask marks to be rounded to a multiple of <i>granularity</i>. If <i>rounding</i> is 'i', rounding is done from below (as with <b><a href="/docs/linux/man/3-floor/">floor</a></b>(3)). If <i>rounding</i> is 'n', rounding is done to the nearest multiple of <i>granularity</i>. If <i>rounding</i> is 's', rounding is done from above (as with <b><a href="/docs/linux/man/3-ceil/">ceil</a></b>(3)). For example, with options &quot;<b>--grain 0.25 --arrondi s</b>&quot;, mark 6.285 is rounded to 6.5.</p>
<p><b>--notemin </b><b></b><i>min</i></p>
<p>with this option, all marks below <i>min</i> will be replaced by <i>min</i>.</p>
<p><b>--notemax </b><b></b><i>max</i></p>
<p>gives the mark to associate to a sheet where all answers are correct. If not used, marks are not scaled.</p>
<p><b>--plafond</b></p>
<p>with this option, all marks above <i>max</i> will be replaced by <i>max</i>.</p>
<p><b>--debug </b><b></b><i>file.log</i></p>
<p>gives a file to fill with debugging information.</p>
<p><b>--postcorrect-student </b><b></b><i>s</i><b> --postcorrect-copy </b><b></b><i>c</i></p>
<p>requests port-correction from the completed answer sheet identified by student and copy numbers. In post-correction mode, correct answers are not extracted from the LaTeX source file, but taken from the answers given on this sheet.</p> <h2>AUTHORS</h2>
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
