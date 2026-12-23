---

title: "ppdi(1)"
name: "ppdi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppdi/"
description: "ppdi – import ppd files (deprecated)"
---

<p>ppdi – import ppd files (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>ppdi [ -I include-directory ] [ -o
    source-file ] ppd-file [ ... ppd-file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ppdi</b> imports one or more PPD files into a PPD compiler source file. Multiple languages of the same PPD file are merged into a single printer definition to facilitate accurate changes for all localizations. <b>This program is deprecated and will be removed in a future release of CUPS.</b></p> <h2>OPTIONS</h2>
<p><b>ppdi</b> supports the following options:</p>
<dl> 
<dt><b>-I </b><i>include-directory</i></dt> 
<dd>Specifies an alternate include directory. Multiple <i>-I</i> options can be supplied to add additional directories.</dd> 
<dt><b>-o </b><i>source-file</i></dt> 
<dd>Specifies the PPD source file to update. If the source file does not exist, a new source file is created. Otherwise the existing file is merged with the new PPD file(s) on the command-line. If no source file is specified, the filename <i>ppdi.drv</i> is used.</dd>
</dl> <h2>NOTES</h2>
<p>PPD files are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ppdc/">ppdc</a></b>(1), <b><a href="/docs/linux/man/1-ppdhtml/">ppdhtml</a></b>(1), <b><a href="/docs/linux/man/1-ppdmerge/">ppdmerge</a></b>(1), <b><a href="/docs/linux/man/1-ppdpo/">ppdpo</a></b>(1), <b><a href="/docs/linux/man/5-ppdcfile/">ppdcfile</a></b>(5), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
