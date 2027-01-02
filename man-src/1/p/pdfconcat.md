---
title: "pdfconcat(1)"
name: "pdfconcat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfconcat/"
description: "pdfconcat – program to concatenate several PDF files."
---

<p>pdfconcat – program to concatenate several PDF files.</p> <h2>SYNOPSIS</h2>
<pre><code>pdfconcat -o outfile.pdf input1.pdf [inputN.pdf ...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pdfconcat</b> command.</p>
<p><b>pdfconcat</b> is a small and fast command-line utility written in ANSI C that can concatenate (merge) several PDF files into a long PDF document. External libraries are not required, only ANSI C functions are used. Several features of the output file are taken from the first input file only. For example, outlines (also known as hierarchical bookmarks) in subsequent input files are ignored. pdfconcat compresses its input a little bit by removing whitespace and unused file parts. This program has been tested on various huge PDFs downloaded from the Adobe web site, plus an 1200-pages long mathematics manual typeset by LaTeX, emitted by pdflatex, dvipdfm and `gs -sDEVICE=pdfwrite', totalling 5981 pages in a single PDF file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o output.pdf</b></dt> 
<dd>Place output in file output.pdf</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>imgmerge</b>(1), <b>xpaint</b>(1).</p> <h2>AUTHOR</h2>
<p>pdfconcat was written by Peter Szabo &lt;pts@fazekas.hu&gt;.</p>
<p>This manual page was written by Josue Abarca &lt;jmaslibre@debian.org.gt&gt;, for the Debian project (and may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation please see /usr/share/common-licenses/GPL-2 for the full text of the licence.</p>
