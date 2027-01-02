---
title: "med2bib(1)"
name: "med2bib"
section: "1"
letter: "m"
url: "/docs/linux/man/1-med2bib/"
description: "med2bib – script to convert Pubmed format files to BibTeX format files"
---

<p>med2bib – script to convert Pubmed format files to BibTeX format files</p>
 <h2>SYNOPSIS</h2>
<pre><code>med2bib &lt;input.med&gt; &lt;output.bib&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>med2bib</b> is a script to convert a Pubmed-format file into a BibTeX-format file. The conversion is a two step process: the Pubmed-format file is first converted into an XML-format file; that XML-format file is in turn converted into the BibTeX-format file (both utilities are shipped in the <b>bibutils</b> package).</p>
<p>This script is part of the <b>cb2bib</b> package and is located at <i>/usr/share/cb2bib/c2btools/med2bib</i>.</p>

 <h2>BIBLIOGRAPHICAL REFERENCES TO BE CITED</h2>
<p>P. Constans (2009) &quot;A simple extraction procedure for bibliographical author field&quot;, arXiv:0902.0755.</p>
<p>P. Constans (2007) &quot;Approximate textual retrieval&quot;, arXiv:0705.0751.</p>
 <h2>SEE ALSO</h2>
<p><b>cb2bib</b>(1), <b>bib2pdf</b>(1), <b>isi2bib</b>(1), <b>ris2bib</b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>Filippo Rusconi</b> &lt;lopippo@debian.org&gt; basing the writing on previous work by <b>Pere Constans</b> &lt;constans@molspaces.com&gt;.</p>

<dl> 
 
<dd>Program and man page (for the Debian distribution) author.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2009,2017 Filippo Rusconi</p>
<p>This manual page was written for the Debian system (but may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation. On a Debian system the complete text of the GNU General Public License version 3 can be found in the file <i>`/usr/share/common-licenses/GPL-3'</i>.</p>
