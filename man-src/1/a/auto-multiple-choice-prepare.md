---
title: "auto-multiple-choice-prepare(1)"
name: "auto-multiple-choice-prepare"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auto-multiple-choice-prepare/"
description: "auto-multiple-choice-prepare – prepares working documents from LaTeX source file"
---

<p>auto-multiple-choice-prepare – prepares working documents from LaTeX source file</p> <h2>SYNOPSIS</h2>
<p>auto-multiple-choice prepare --mode s --prefix project-dir mcq-source-file</p><p>auto-multiple-choice prepare --mode b --data project-data-dir mcq-source-file</p><h2>DESCRIPTION</h2>
<p>The <b>auto-multiple-choice prepare</b> command extracts working documents from the source file describing the multiple choice questionnaire. Information to be extracted depends on the <b>--mode</b> argument value. In any mode, the source filename must be given as an argument.</p>

<p>•with &quot;<b>--mode s</b>&quot;, <b>auto-multiple-choice prepare</b> makes the subject file (answer sheet to be printed and given to the students), the correction (single corrected answer sheet) and the positions file (file containing information about the positions of the boxes on the pages). The following arguments can be used:</p><p><b>--out-sujet </b><b></b><i>subject.pdf</i></p>
<p>sets the subject file to build.</p>
<p><b>--out-corrige </b><b></b><i>corrected.pdf</i></p>
<p>sets the correction to build.</p>
<p><b>--out-calage </b><b></b><i>calage.xy</i></p>
<p>sets the positions file to build.</p>
<p><b>--prefix </b><b></b><i>directory</i></p>
<p>this directory is only necessary if one or more of the three previous options are not used: default values are then <i>directory</i>/sujet.pdf, <i>directory</i>/corrige.pdf and <i>directory</i>/calage.xy.</p> 
<p>•with &quot;<b>--mode b</b>&quot;, <b>auto-multiple-choice prepare</b> extracts scoring data from the source file. In this mode, the <b>--data</b> argument must be used (see below).</p>
<p>The following optional arguments can be used in any mode:</p>
<p><b>--with </b><b></b><i>latex-engine</i></p>
<p>gives the LaTeX engine (command) to be used. <i>latex-engine</i> can be <b>pdflatex</b> or <b>xelatex</b> for example.</p>
<p><b>--filter </b><b></b><i>filter</i></p>
<p>sets the filter name to transform the MCQ source file into a LaTeX file. Native filters are latex (no change at all) and plain (source is an AMC-TXT file).</p>
<p><b>--filtered-source </b><b></b><i>mcq-latex-file</i></p>
<p>gives the LaTeX file to make from the source file using specified filter. If omitted, a filename derived from <i>mcq-source-file</i> adding _filtered.tex is used.</p>
<p><b>--n-copies </b><b></b><i>n</i></p>
<p>sets the number of copies to produce, overriding the number given in the LaTeX source file (first argument of the <b>\onecopy</b> command).</p>
<p><b>--debug </b><b></b><i>file.log</i></p>
<p>gives a file to fill with debugging information.</p>
<p><b>--epoch </b><b></b><i>EPOCH</i></p>
<p>gives an epoch (number of seconds since january 1, 1970) to get a reproducible pdf output.</p>
<p><b>--data </b><b></b><i>project-data-dir</i></p>
<p>sets the directory where the project's SQLite data files are.</p> <h2>AUTHORS</h2>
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
