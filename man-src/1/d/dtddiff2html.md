---
title: "dtddiff2html(1)"
name: "dtddiff2html"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtddiff2html/"
description: "dtddiff2html – Convert DTD difference to HTML."
---

<p>dtddiff2html – Convert DTD difference to HTML.</p> <h2>SYNOPSIS</h2>
<pre><code> dtddiff parsed-dtd1.xml parsed-dtd2.xml &gt; dtd-diff.txt
 dtddiff2html dtd-diff.txt &gt; dtd-diff.html
 dtddiff parsed-dtd1.xml parsed-dtd2.xml | dtddiff2html &gt; dtd-diff.html</code></pre><h2>DESCRIPTION</h2>
<p><b>dtddiff2html</b> converts the diff-style output of <b>dtddiff</b> into HTML. The HTML created basically provides color-highlighting of the diff output.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>Print version and synopsis.</dd> 
<dt>--help</dt> 
<dd>Print synopsis and options available.</dd> 
<dt>--man</dt> 
<dd>Print manual page.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dtddiff</p>
<p>See SGML::DTDParse for an overview of the DTDParse package.</p> <h2>PREREQUISITES</h2>
<p><b>Getopt::Long</b></p> <h2>AVAILABILITY</h2>
<p>&lt;<i>http://dtdparse.sourceforge.net/</i>&gt;</p> <h2>AUTHORS</h2>
<p>Earl Hood, &lt;earl@earlhood.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See SGML::DTDParse for copyright and license information.</p>
