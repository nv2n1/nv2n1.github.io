---
title: "sort-bed(1)"
name: "sort-bed"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sort-bed/"
description: "sort-bed – manual page for sort-bed 2.4.42+dfsg"
---

<p>sort-bed – manual page for sort-bed 2.4.42+dfsg</p> <h2>DESCRIPTION</h2>
<p>sort-bed</p>
<dl> 
 
<dd>citation: http://bioinformatics.oxfordjournals.org/content/28/14/1919.abstract</dd> 
 
<dd>https://doi.org/10.1093/bioinformatics/bts277</dd>
</dl>
<dl> 
<dt>version:</dt> 
<dd>2.4.42 (typical)</dd> 
<dt>authors:</dt> 
<dd>Scott Kuehn</dd>
</dl>
<p>USAGE: sort-bed [--help] [--version] [--check-sort] [--max-mem &lt;val&gt;] [--tmpdir &lt;path&gt;] [--unique] [--duplicates] &lt;file1.bed&gt; &lt;file2.bed&gt; &lt;...&gt;</p>
<dl> 
 
<dd>Sort BED file(s). May use '-' to indicate stdin. Results are sent to stdout.</dd> 
 
<dd>&lt;val&gt; for <b>--max-mem</b> may be 8G, 8000M, or 8000000000 to specify 8 GB of memory. <b>--tmpdir</b> is useful only with <b>--max-mem</b>. <b>--unique</b> can be used to print only unique BED elements (similar to 'sort <b>-u</b>'). Cannot be used with <b>--duplicates</b>. <b>--duplicates</b> can be used to print only duplicated or repeated elements (similar to 'uniq <b>-d</b>'). Cannot be used with <b>--unique</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>sort-bed</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>sort-bed</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info sort-bed</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
