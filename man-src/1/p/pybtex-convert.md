---
title: "pybtex-convert(1)"
name: "pybtex-convert"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pybtex-convert/"
description: "pybtex-convert – convert between bibliography database formats"
---

<p>pybtex-convert – convert between bibliography database formats</p> <h2>SYNOPSIS</h2>
<pre><code>pybtex-convert [ options ] in_filename out_filename</code></pre><h2>DESCRIPTION</h2>
<p>pybtex-convert converts bibliography database files between supported formats (currently BibTeX, BibTeXML and YAML).</p> <h2>GENERAL OPTONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--strict</b></dt> 
<dd>turn warnings into errors</dd> 
<dt><b>-f FORMAT, --from=FORMAT</b></dt> 
<dd>input format (bibtex, bibtexml, yaml)</dd> 
<dt><b>-t FORMAT, --to=FORMAT</b></dt> 
<dd>output format (bibtex, bibtexml, yaml)</dd> 
<dt><b>--keyless-bibtex-entries</b></dt> 
<dd>allow BibTeX entries without keys and generate unnamed-&lt;number&gt; keys for them</dd> 
<dt><b>--preserve-case</b></dt> 
<dd>do not convert identifiers to lower case</dd>
</dl> <h2>ENCODING OPTIONS</h2>
<dl> 
<dt><b>-e ENCODING, --encoding=ENCODING</b></dt> 
<dd>default encoding</dd> 
<dt><b>--input-encoding=ENCODING</b></dt> 
 
<dt><b>--output-encoding=ENCODING</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="https://pybtex.org/"><b>https://pybtex.org/</b></a></p>
