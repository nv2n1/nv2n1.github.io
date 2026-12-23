---

title: "ppdmerge(1)"
name: "ppdmerge"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppdmerge/"
description: "ppdmerge – merge ppd files (deprecated)"
---

<p>ppdmerge – merge ppd files (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>ppdmerge [ -o output-ppd-file ]
    ppd-file ppd-file [ ... ppd-file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ppdmerge</b> merges two or more PPD files into a single, multi-language PPD file. <b>This program is deprecated and will be removed in a future release of CUPS.</b></p> <h2>OPTIONS</h2>
<p><b>ppdmerge</b> supports the following options:</p>
<dl> 
<dt><b>-o </b><i>output-ppd-file</i></dt> 
<dd>Specifies the PPD file to create. If not specified, the merged PPD file is written to the standard output. If the output file already exists, it is silently overwritten.</dd>
</dl> <h2>NOTES</h2>
<p>PPD files are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p>
<p><b>ppdmerge</b> does not check whether the merged PPD files are for the same device. Merging of different device PPDs will yield unpredictable results.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ppdc/">ppdc</a></b>(1), <b><a href="/docs/linux/man/1-ppdhtml/">ppdhtml</a></b>(1), <b><a href="/docs/linux/man/1-ppdi/">ppdi</a></b>(1), <b><a href="/docs/linux/man/1-ppdpo/">ppdpo</a></b>(1), <b><a href="/docs/linux/man/5-ppdcfile/">ppdcfile</a></b>(5), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
