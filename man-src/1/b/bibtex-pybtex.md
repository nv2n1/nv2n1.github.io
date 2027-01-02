---
title: "bibtex.pybtex(1)"
name: "bibtex-pybtex"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibtex-pybtex/"
description: "pybtex – BibTeX-compatible bibliography processor in Python"
---

<p>pybtex – BibTeX-compatible bibliography processor in Python</p> <h2>SYNOPSIS</h2>
<pre><code>pybtex [ options ] auxfile.aux</code></pre><h2>DESCRIPTION</h2>
<p>Pybtex reads citation information from a LaTeX .aux file and produces a formatted bibliography. Pybtex understands BibTeX .bib and .bst style files and can be used as a drop-in replacement for BibTeX.</p>
<p>Besides BibTeX .bib files, BibTeXML and YAML bibliography files are supported.</p>
<p>It is also possible to define bibliography formatting styles in Python.</p> <h2>GENERAL OPTONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--strict</b></dt> 
<dd>turn warnings into errors</dd> 
<dt><b>--terse</b></dt> 
<dd>ignored for compatibility with BibTeX</dd> 
<dt><b>--min-crossrefs=NUMBER</b></dt> 
<dd>include item after NUMBER crossrefs; default 2</dd> 
<dt><b>-f FORMAT, --bibliography-format=FORMAT</b></dt> 
<dd>bibliograpy format (bibtex, bibtexml, yaml)</dd> 
<dt><b>-b BACKEND, --output-backend=BACKEND</b></dt> 
<dd>output backend (html, latex, markdown, plaintext)</dd> 
<dt><b>-s STYLE, --style=STYLE</b></dt> 
<dd>bibliography formatting style</dd> 
<dt><b>-l LANGUAGE, --style-language=LANGUAGE</b></dt> 
<dd>style definition language to use (bibtex or python)</dd>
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
<dt><b>--bibtex-encoding=ENCODING</b></dt> 
 
<dt><b>--bst-encoding=ENCODING</b></dt> 
 
<dt><b>--output-encoding=ENCODING</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="https://pybtex.org/"><b>https://pybtex.org/</b></a></p>
