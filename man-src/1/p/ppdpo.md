---

title: "ppdpo(1)"
name: "ppdpo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppdpo/"
description: "ppdpo – ppd message catalog generator (deprecated)"
---

<p>ppdpo – ppd message catalog generator (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>ppdpo [ -D name[=value] ] [
    -I include-directory ] [ -o output-file ]
    source-file</code></pre><h2>DESCRIPTION</h2>
<p><b>ppdpo</b> extracts UI strings from PPDC source files and updates either a GNU gettext or macOS strings format message catalog source file for translation. <b>This program is deprecated and will be removed in a future release of CUPS.</b></p> <h2>OPTIONS</h2>
<p><b>ppdpo</b> supports the following options:</p>
<dl> 
<dt><b>-D </b><i>name</i>[<b>=</b><i>value</i>]</dt> 
<dd>Sets the named variable for use in the source file. It is equivalent to using the <i>#define</i> directive in the source file.</dd> 
<dt><b>-I </b><i>include-directory</i></dt> 
<dd>Specifies an alternate include directory. Multiple <i>-I</i> options can be supplied to add additional directories.</dd> 
<dt><b>-o </b><i>output-file</i></dt> 
<dd>Specifies the output file. The supported extensions are <i>.po</i> or <i>.po.gz</i> for GNU gettext format message catalogs and <i>.strings</i> for macOS strings files.</dd>
</dl> <h2>NOTES</h2>
<p>PPD files are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ppdc/">ppdc</a></b>(1), <b><a href="/docs/linux/man/1-ppdhtml/">ppdhtml</a></b>(1), <b><a href="/docs/linux/man/1-ppdi/">ppdi</a></b>(1), <b><a href="/docs/linux/man/1-ppdmerge/">ppdmerge</a></b>(1), <b>ppdcfile(5),</b> CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
