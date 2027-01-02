---
title: "pybtex-format(1)"
name: "pybtex-format"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pybtex-format/"
description: "pybtex-format – format bibliography database as human-readable text"
---

<p>pybtex-format – format bibliography database as human-readable text</p> <h2>SYNOPSIS</h2>
<pre><code>pybtex-format [ options ] in_filename out_filename</code></pre><h2>DESCRIPTION</h2>
<p>pybtex-format formats bibliography database as human-readable text.</p> <h2>GENERAL OPTONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--strict</b></dt> 
<dd>turn warnings into errors</dd> 
<dt><b>-f FORMAT, --bibliography-format=FORMAT</b></dt> 
<dd>bibliograpy format (bibtex, bibtexml, yaml)</dd> 
<dt><b>-b BACKEND, --output-backend=BACKEND</b></dt> 
<dd>output backend (html, latex, markdown, plaintext)</dd> 
<dt><b>--min-crossrefs=NUMBER</b></dt> 
<dd>include item after NUMBER crossrefs; default 2</dd> 
<dt><b>--keyless-bibtex-entries</b></dt> 
<dd>allow BibTeX entries without keys and generate unnamed-&lt;number&gt; keys for them</dd> 
<dt><b>-s STYLE, --style=STYLE</b></dt> 
<dd>bibliography formatting style</dd>
</dl> <h2>PYTHONIC STYLE OPTIONS</h2>
<dl> 
<dt><b>--label-style=STYLE</b></dt> 
<dd>label formatting style (alpha, number)</dd> 
<dt><b>--name-style=STYLE</b></dt> 
<dd>name formatting style (lastfirst, plain)</dd> 
<dt><b>--sorting-style=STYLE</b></dt> 
<dd>sorting style (author_year_title, none)</dd> 
<dt><b>--abbreviate-names</b></dt> 
<dd>use abbreviated name formatting style</dd>
</dl> <h2>ENCODING OPTIONS</h2>
<dl> 
<dt><b>-e ENCODING, --encoding=ENCODING</b></dt> 
<dd>default encoding</dd> 
<dt><b>--input-encoding=ENCODING</b></dt> 
 
<dt><b>--output-encoding=ENCODING</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="https://pybtex.org/"><b>https://pybtex.org/</b></a></p>
