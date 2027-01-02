---
title: "auto-multiple-choice-analyse(1)"
name: "auto-multiple-choice-analyse"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auto-multiple-choice-analyse/"
description: "auto-multiple-choice-analyse – automatic data capture from scans for AMC multiple choice exams."
---

<p>auto-multiple-choice-analyse – automatic data capture from scans for AMC multiple choice exams.</p> <h2>SYNOPSIS</h2>
<pre><code>auto-multiple-choice analyse --projet project-dir [--seuil-coche threshold] [--tol-marque tol] [--list-fichiers files-list.txt | scan-files...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>auto-multiple-choice analyse</b> command performs automatic data capture from scans of completed answer sheets of an AMC multiple choice questionnaire. Before calling <b>auto-multiple-choice analyse</b>, <b>auto-multiple-choice-prepare</b>(1) should have been called to make working documents (<b>--mode s</b>) and the layout should have been processed with <b>auto-multiple-choice-meptex</b>(1).</p>
<p><b>--data </b><b></b><i>data-dir</i></p>
<p>gives the directory where data files are (see for example <b>auto-multiple-choice-meptex</b>(1)). Defaults to <i>project-dir</i>/data.</p>
<p><b>--cr </b><b></b><i>project-cr-dir</i></p>
<p>gives a directory where to create image reports of the data capture (zooms on the boxes in a zooms sub-directory, name filed extraction as a name-*.jpg file, and layout report as a page-*.jpg file).</p>
<p><b>--projet </b><b></b><i>project-dir</i></p>
<p>When using this option, if <b>--cr</b> is not used, <i>project-cr-dir</i> will be set to <i>project-dir</i>/cr.</p>
<p>Giving the names of the scan files to process can be done in two ways:</p>

<p>•these names can be given as arguments,</p>

<p>•these names can be written to a plain file (one filename per line), using the <b>--list-fichiers </b><b></b><i>files-list.txt</i> to give the name of this file.</p>
<p>Some parameters for data capture may be set using the following options:</p>
<p><b>--prop </b><b></b><i>proportion</i></p>
<p>sets the proportion of each box that will be measured to decide if the box is ticked or not. Default value is 0.8.</p>
<p><b>--bw-threshold </b><b></b><i>threshold</i></p>
<p>This parameter is used when converting the grayscale scan file to black and white. To get more black pixels, use a greater value. To get more white pixels, use a smaller value. The threshold must be between 0 and 1. The default value is 0.6.</p>
<p><b>--ignore-red</b></p>
<p>With this option, only red channel will be used from color scans. This way, all that is written in red will be ignored in the scan. This can be useful when the boxes are printed in red.</p>
<p><b>--tol-marque </b><b></b><i>tol</i></p>
<p>defines the tolerance when detecting the four marks in the scans corners. These marks are detected looking for black connected components which dimensions are <i>closed</i> to the target dimension <i>target</i> (exact dimensions of the marks if printing/scanning process where perfectly accurate). If <i>tol</i> is a real number, accepted dimensions are those between (1-<i>tol</i>)*<i>target</i> and (1+<i>tol</i>)*<i>target</i>. If <i>tol</i> is &quot;<i>tinf</i>,<i>tsup</i>&quot; (where <i>tinf</i> and <i>tsup</i> are real numbers), accepted dimensions are those between (1-<i>tinf</i>)*<i>target</i> and (1+<i>tsup</i>)*<i>target</i>. A standard value is 0.2.</p>
<p><b>--multiple</b></p>
<p>This option is to be used when the scans are photocopies from some subjects (different students can have the same subject). In this case, <i>copy</i> numbers are allocated to students so that their answer sheets, with the same subject number, can be differentiated.</p>
<p><b>--pre-allocate </b><b></b><i>copy_id</i></p>
<p>This option can be used in conjunction with <b>--multiple</b>. The copy numbers used for the scans will start from <i>copy_id</i>, in the same order than the scans given as arguments.</p>
<p>--try-three | --no-try-three</p>
<p>Use one of these options to tell if you allow processing of scans where only three corner marks are present.</p>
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
