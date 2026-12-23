---

title: "ppdhtml(1)"
name: "ppdhtml"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppdhtml/"
description: "ppdhtml – cups html summary generator (deprecated)"
---

<p>ppdhtml – cups html summary generator (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>ppdhtml [ -D name[=value] ] [
    -I include-directory ] source-file</code></pre><h2>DESCRIPTION</h2>
<p><b>ppdhtml</b> reads a driver information file and produces a HTML summary page that lists all of the drivers in a file and the supported options. <b>This program is deprecated and will be removed in a future release of CUPS.</b></p> <h2>OPTIONS</h2>
<p><b>ppdhtml</b> supports the following options:</p>
<dl> 
<dt><b>-D </b><i>name</i>[<b>=</b><i>value</i>]</dt> 
<dd>Sets the named variable for use in the source file. It is equivalent to using the <i>#define</i> directive in the source file.</dd> 
<dt><b>-I </b><i>include-directory</i></dt> 
<dd>Specifies an alternate include directory. Multiple <i>-I</i> options can be supplied to add additional directories.</dd>
</dl> <h2>NOTES</h2>
<p>PPD files are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ppdc/">ppdc</a></b>(1), <b><a href="/docs/linux/man/5-ppdcfile/">ppdcfile</a></b>(5), <b><a href="/docs/linux/man/1-ppdi/">ppdi</a></b>(1), <b><a href="/docs/linux/man/1-ppdmerge/">ppdmerge</a></b>(1), <b><a href="/docs/linux/man/1-ppdpo/">ppdpo</a></b>(1), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
