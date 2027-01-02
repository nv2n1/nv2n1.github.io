---
title: "auto-multiple-choice-association-auto(1)"
name: "auto-multiple-choice-association-auto"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auto-multiple-choice-association-auto/"
description: "auto-multiple-choice-association-auto – automatic association between students and answer sheets for AMC multiple choice exams."
---

<p>auto-multiple-choice-association-auto – automatic association between students and answer sheets for AMC multiple choice exams.</p> <h2>SYNOPSIS</h2>
<pre><code>auto-multiple-choice association-auto --data project-data-dir --notes-id id --liste students-list.csv [--encodage-liste list-encoding] --liste-key key</code></pre><h2>DESCRIPTION</h2>
<p>The <b>auto-multiple-choice association-auto</b> command associates students with their answer sheet (when there are no errors from students when coding their student number and no error during data capture). See the section called “Identification of the students” from English user documentation for details.</p>
<p><b>--data </b><b></b><i>project-data-dir</i></p>
<p>gives the directory where data files are (see for example <b>auto-multiple-choice-prepare</b>(1)).</p>
<p><b>--notes-id </b><b></b><i>id</i></p>
<p>gives the identification string of the code provided for student numbers (command <b>\AMCcode</b> in the LaTeX source file).</p>
<p><b>--pre-association</b></p>
<p>if used, the <b>--notes-id</b> option is ignored and the automatic association is made from the pre-association data (command <b>\AMCassociation</b> in the LaTeX source file).</p>
<p><b>--liste </b><b></b><i>students-list.csv</i></p>
<p>gives the students list.</p>
<p><b>--encodage-liste </b><b></b><i>list-encoding</i></p>
<p>gives the students list file encoding (default is utf-8).</p>
<p><b>--liste-key </b><b></b><i>key</i></p>
<p>gives the column name where to find the student number in the students list.</p>
<p><b>--debug </b><b></b><i>file.log</i></p>
<p>gives a file to fill with debugging information.</p> <h2>AUTHORS</h2>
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
