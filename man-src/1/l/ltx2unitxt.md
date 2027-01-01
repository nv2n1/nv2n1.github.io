---
title: "ltx2unitxt(1)"
name: "ltx2unitxt"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ltx2unitxt/"
description: "ltx2unitxt – convert LaTeX source fragment to plain (Unicode) text or simple html"
---

<p>ltx2unitxt – convert LaTeX source fragment to plain (Unicode) text or simple html</p> <h2>SYNOPSIS</h2>
<pre><code>ltx2unitxt [-c CONFIG] [-o OUTPUT] [--html] [...] [INFILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Convert the LaTeX source in INFILE (or standard input) to plain text using Unicode code points for accents and other special characters; or, optionally, output HTML with simple translations for font changes and url commands.</p>
<p>Common accent sequences, special characters, and simple markup commands are translated, but there is no attempt at completeness. Math, tables, figures, sectioning, etc., are not handled in any way, and mostly left in their TeX form in the output. The translations assume standard LaTeX meanings for characters and control sequences; macros in the input are not considered.</p>
<p>The input can be a fragment of text, not a full document, as the purpose of this script was to handle bibliography entries and abstracts (for the ltx2crossrefxml script that is part of the crossrefware package). Patches to extend this script are welcome. It uses the LaTeX::ToUnicode Perl library for the conversion; see its documentation for details.</p>
<p>Conversion is currently done line by line, so TeX constructs that cross multiple lines are not handled properly. If it turns out to be useful, conversion could be done by paragraph instead.</p>
<p>The config file is read as a Perl source file. It can define a function `LaTeX_ToUnicode_convert_hook()' which will be called early; the value it returns (which must be a string) will then be subject to the standard conversion.</p>
<p>For an example of using this script and associated code, see the TUGboat processing at https://github.com/TeXUsersGroup/tugboat/tree/trunk/capsules/crossref.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>read (Perl) config FILE for a hook, as explained above</dd> 
<dt><b>-e</b>, <b>--entities</b></dt> 
<dd>output entities &amp;#xNNNN; instead of literal characters</dd> 
<dt><b>-g</b>, <b>--german</b></dt> 
<dd>handle some features of the german package</dd> 
<dt><b>-h</b>, <b>--html</b></dt> 
<dd>output simplistic HTML instead of plain text</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>output to FILE instead of stdout</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>display this help and exit</dd>
</dl>
<p>Options can be abbreviated unambiguously, and start with either - or <b>--</b>.</p>
<p>Dev sources, bug tracker: https://github.com/borisveytsman/bibtexperllibs Releases: https://ctan.org/pkg/bibtexperllibs</p>
<p>ltx2unitxt (bibtexperllibs) 0.51 Copyright 2023 Karl Berry. This is free software: you can redistribute it and/or modify it under the same terms as Perl itself.</p>
