---
title: "bib2pdf(1)"
name: "bib2pdf"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bib2pdf/"
description: "bib2pdf – script to convert BibTeX format files to PDF format files"
---

<p>bib2pdf – script to convert BibTeX format files to PDF format files</p>
 <h2>SYNOPSIS</h2>
<pre><code>bib2pdf &lt;input.bib&gt; &lt;output.pdf&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>bib2pdf</b> is a script to convert a BibTeX file into a PDF file. The conversion is performed by first creating a small LaTeX file in which all the bibliographical records are inserted. That LaTeX file is then <b>latex</b>-compiled into a DVI file which, in turn, gets converted into a PDF file using <b>dvipdfm</b>. Note that the script might be configured to use <b>pdflatex</b> instead of <b>latex</b>, thus producing the PDF output file with no extra conversion step.</p>
<p>This script is part of the <b>cb2bib</b> package and is located at <i>/usr/share/cb2bib/c2btools/bib2pdf</i>.</p>
 <h2>BIBLIOGRAPHICAL REFERENCES TO BE CITED</h2>
<p>P. Constans (2009) &quot;A simple extraction procedure for bibliographical author field&quot;, arXiv:0902.0755.</p>
<p>P. Constans (2007) &quot;Approximate textual retrieval&quot;, arXiv:0705.0751.</p>
 <h2>SEE ALSO</h2>
<p><b>cb2bib</b>(1), <b>med2bib</b>(1), <b>isi2bib</b>(1), <b>ris2bib</b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>Pere Constans</b> &lt;constans@molspaces.com&gt; and <b>Filippo</b> <b>Rusconi</b> &lt;lopippo@debian.org&gt;</p>

<dl> 
 
<dd>Program authors.</dd>
</dl>
<p><b>Filippo Rusconi</b> &lt;lopippo@debian.org&gt;</p>

<dl> 
 
<dd>Man-page author for the Debian distribution.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2008 Pere Constans Copyright © 2009,2017 Filippo Rusconi</p>
<p>This manual page was written for the Debian system (but may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation. On a Debian system the complete text of the GNU General Public License version 3 can be found in the file `<i>/usr/share/common-licenses/GPL-3'</i>.</p>
