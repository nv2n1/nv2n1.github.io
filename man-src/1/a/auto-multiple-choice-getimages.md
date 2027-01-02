---
title: "auto-multiple-choice-getimages(1)"
name: "auto-multiple-choice-getimages"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auto-multiple-choice-getimages/"
description: "auto-multiple-choice-getimages – prepares scan images before sending them to auto-multiple-choice-analyse(1) for analysis"
---

<p>auto-multiple-choice-getimages – prepares scan images before sending them to <b>auto-multiple-choice-analyse</b>(1) for analysis</p> <h2>SYNOPSIS</h2>
<pre><code>auto-multiple-choice getimages [--copy-to project-scans-dir] [--vector-density density] --list list-file [scan-files...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>auto-multiple-choice getimages</b> command prepares scan files before sending them to <b>auto-multiple-choice-analyse</b>(1):</p>

<p>•multipage image files are split to get one file per page.</p>

<p>•vector images (such as PDF, EPS) are converted to bitmap images.</p>
<p>The input images can be given either as arguments to <b>auto-multiple-choice getimages</b>, either as the name of a file which contains all the paths of the scan files.</p>
<p><b>--list </b><b></b><i>list-file</i></p>
<p>gives the name of the file that optionally contains (one per line) the paths of the scan files. This file will be cleared and filled with the paths of the scan files after processing, so that the same path can be passed to <b>auto-multiple-choice analyse</b> as the <b>--list-fichiers</b> option value.</p>
<p><b>--copy-to </b><b></b><i>project-scans-dir</i></p>
<p>gives a directory where to copy all the scans files.</p>
<p><b>--vector-density </b><b></b><i>density</i></p>
<p>sets the density used to convert vector graphics scans to bitmap files. Defaults to 300.</p> <h2>AUTHORS</h2>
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
