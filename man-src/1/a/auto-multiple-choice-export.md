---
title: "auto-multiple-choice-export(1)"
name: "auto-multiple-choice-export"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auto-multiple-choice-export/"
description: "auto-multiple-choice-export – exports marks for AMC multiple choice exams."
---

<p>auto-multiple-choice-export – exports marks for AMC multiple choice exams.</p> <h2>SYNOPSIS</h2>
<pre><code>auto-multiple-choice export --data project-data-dir --module module --fich-noms students-list.csv [--noms-encodage list-encoding] --o output-file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>auto-multiple-choice export</b> command exports marks from an Auto Multiple Choice exam.</p>
<p><b>--data </b><b></b><i>project-data-dir</i></p>
<p>gives the directory where data files are (see for example <b>auto-multiple-choice-prepare</b>(1)).</p>
<p><b>--module </b><b></b><i>module</i></p>
<p>selects a module for export. See below for the modules included in the AMC standard distribution.</p>
<p><b>--fich-noms </b><b></b><i>students-list.csv</i></p>
<p>sets the students list file.</p>
<p><b>--noms-encodage </b><b></b><i>list-encoding</i></p>
<p>selects an encoding for file <i>students-list.csv</i> (default is utf-8).</p>
<p><b>--o </b><b></b><i>output-file</i></p>
<p>gives the output file name.</p>
<p><b>--option-out </b><b></b><i>options</i></p>
<p>gives an option for selected module, in the form key=value (see below for possible options for each module). To specify multiple options, use <b>--option</b> several times.</p>
<p><b>--sort </b><b></b><i>sort-type</i></p>
<p>sort the students names, depending on <i>sort-type</i>. If <i>sort-type</i> is l, use line number from students list file to sort. If <i>sort-type</i> is m, use mark (and name if marks are equal) to sort. If <i>sort-type</i> is i, use student number to sort. If <i>sort-type</i> is n, use name to sort (or line from students list if equal).</p>
<p><b>--useall </b><b></b><i>all</i></p>
<p>if <i>all</i> is 0 or empty, only students with a scanned answer sheet appears in the output. If <i>all</i> is 1, all students in the students list appears in the output.</p> <h2>MODULES</h2> <h3>OpenDocument</h3>
<p>With &quot;<b>--module ods</b>&quot;, an OpenDocument (for use by OpenOffice or LibreOffice for example) is produced. The following options are recognized:</p>
<p>nom</p>
<p>gives a name for the exam, to be written on the beginning of the sheet.</p>
<p>code</p>
<p>gives an short name for the exam, to be used as a tab name.</p>
<p>columns</p>
<p>sets the list of columns that are to be added to each student.</p><p>Default value is student.key,student.name.</p> <p>stats</p>
<p>with a true value, a table will be added with statistics for all questions.</p>
<p>statsindic</p>
<p>with a true value, a table will be added with statistics for all indicative questions.</p> <h3>CSV</h3>
<p>With &quot;<b>--module CSV</b>&quot;, a CSV file is produced. The following options are recognized:</p>
<p>columns</p>
<p>sets the list of columns that are to be added to each student.</p><p>Default value is student.copy,student.key,student.name.</p> <p>decimal</p>
<p>sets the decimal point (default is a dot).</p>
<p>encodage</p>
<p>sets the encoding to use for output (default is utf-8).</p>
<p>separateur</p>
<p>sets the character used between columns (default is a comma).</p>
<p>entoure</p>
<p>sets the character used to enclose strings (default is a double quote).</p>
<p>ticked</p>
<p>if not empty, additional columns (with &quot;CHECKED:&quot; prefix) are included to give all the checked boxes on all the sheets. This can be used by an external program to retrieve all the checked boxes when marks are not sufficient. Use value 01 to get 0;0;1;1;0 if boxes 3 and 4 are checked, and value AB to get CD if boxes 3 and 4 are checked.</p> <h3>List</h3>
<p>With &quot;<b>--module List</b>&quot;, a PDF file is produced with a list of marks for all students. The following options are recognized:</p>
<p>pagesize</p>
<p>The page size. Default value is a4.</p>
<p>nom</p>
<p>gives the name of the exam, to be printed at the top of the page.</p>
<p>ncols</p>
<p>The number of columns. Default value is 2.</p>
<p>decimal</p>
<p>sets the decimal point (default is a dot).</p> <h2>AUTHORS</h2>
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
