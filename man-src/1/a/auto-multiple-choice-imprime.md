---
title: "auto-multiple-choice-imprime(1)"
name: "auto-multiple-choice-imprime"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auto-multiple-choice-imprime/"
description: "auto-multiple-choice-imprime – prints AMC multiple choice answer sheets to be distributed to the students"
---

<p>auto-multiple-choice-imprime – prints AMC multiple choice answer sheets to be distributed to the students</p> <h2>SYNOPSIS</h2>
<pre><code>auto-multiple-choice imprime --sujet subject.pdf --fich-nums numbers-file.txt --data data-dir --methode method [where-to-print-arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>auto-multiple-choice imprime</b> command prints selected copies from a AMC multiple choice answer sheet.</p> <h3>What to print</h3>
<p>The following arguments describe what to print:</p>
<p><b>--sujet </b><b></b><i>subject.pdf</i></p>
<p>sets the subject file (prepared by <b>auto-multiple-choice-prepare</b>(1)).</p>
<p><b>--fich-nums </b><b></b><i>numbers-file.txt</i></p>
<p>gives a file where the numbers of the copies to be printed are written (one number per line). If this argument is not given, all the copies will be printed.</p>
<p><b>--data </b><b></b><i>data-dir</i></p>
<p>gives the directory where data files are (see for example <b>auto-multiple-choice-meptex</b>(1)). The layout database in the data directory is used to know at which page of the subject file each copy begins and ends.</p>
<p><b>--split</b></p>
<p>asks to print separate answer sheets separately.</p>
<p><b>--answer-first</b></p>
<p>asks to reorder the pages of each copy to get the separate answer sheet first.</p> <h3>Where to print</h3>
<p>Several printing methods are currently defined:</p>

<p>•with &quot;<b>--methode CUPS</b>&quot;, <b>auto-multiple-choice imprime</b> prints to a CUPS printer. One print job is sent for each copy, allowing for example to use stapling. Use the following options with this method:</p><p><b>--imprimante </b><b></b><i>printer</i></p>
<p>sets the CUPS printer name to print to.</p>
<p><b>--options </b><b></b><i>cups-options</i></p>
<p>gives CUPS options, in the <b>opt1=value1,opt2=value2,...</b> format.</p> 
<p>•with &quot;<b>--methode file</b>&quot;, <b>auto-multiple-choice imprime</b> outputs the answer sheets to files (one for each copy).</p><p><b>--output </b><b></b><i>filename</i></p>
<p>sets the filename for outputs. The '%e' sequence will be replaced by a 4-digits copy number. If <i>filename</i> does not contain '%e', the string '-%e.pdf' will be added at its end.</p> 
<p>•with &quot;<b>--methode command</b>&quot;, <b>auto-multiple-choice imprime</b> will use a provided command for each copy.</p><p><b>--print-command </b><b></b><i>command</i></p>
<p>gives the command to be used for printing. The <i>command</i> string will be split at each space character (even when using quotes...). The sequence '%f' will be replaced by a PDF filename (containing the copy to print), and '%e' will be replaced by the copy number.</p> <h3>Other options</h3>
<p>Other available options:</p>
<p>--extract-with <i>command</i></p>
<p>gives the command to use to extract pages from the PDF subject. Currently, <b>pdftk</b>, <b>gs</b> and <b>qpdf</b> are available. The default value is <b>pdftk</b>, but <b>qpdf</b> and then <b>gs</b> will be used if the <b>pdftk</b> command is not installed.</p> <h2>AUTHORS</h2>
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
