---
title: "latexencode(1)"
name: "latexencode"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latexencode/"
description: "latexencode – part of pylatexenc: simple LaTeX parser provider conversion to/from unicode"
---

<p>latexencode – part of pylatexenc: simple LaTeX parser provider conversion to/from unicode</p> <h2>DESCRIPTION</h2>
<p>usage: latexencode [--non-ascii-only] [--no-non-ascii-only]</p>
<dl> 
 
<dd>[--replacement-latex-protection {braces,braces-all,braces-almost-all,braces-after-macro,none}] [--unknown-char-policy {keep,replace,ignore,fail}] [-q] [--version] [--help] [FILE [FILE ...]]</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>FILE</dt> 
<dd>Input files (if none specified, read from stdandard input)</dd>
</dl> <h3>optional arguments:</h3>
<p><b>--non-ascii-only</b></p>
<dl> 
<dt><b>--no-non-ascii-only</b></dt> 
<dd>The option <b>--non-ascii-only</b> specifies that only nonascii characters are to be encoded into LaTeX sequences, and not characters like '$' even though they might have a special LaTeX meaning.</dd> 
<dt><b>--replacement-latex-protection</b> {braces,braces-all,braces-almost-all,braces-after-macro,none}</dt> 
<dd>How to protect replacement latex code from producing invalid latex code when concatenated in a longer string. One of 'braces', 'braces-all', 'braces-almostall', 'braces-after-macro', 'none'. Example: using choice 'braces' we avoid the invalid replacement 'a???b' -&gt; 'a\tob' with instead 'a{\to}b'.</dd> 
<dt><b>--unknown-char-policy</b> {keep,replace,ignore,fail}</dt> 
<dd>How to deal with nonascii characters with no known latex code equivalent.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress warning messages</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Show this help information and exit</dd>
</dl> <h2>AUTHORS</h2><p> pylatexenc was primarily written by Philippe Faist.</p> <h2>SEE ALSO</h2><p> This script is part of pylatexenc. Full documentation for the pylatexenc suite <br/> can be consulted at https://pylatexenc.readthedocs.io .</p>
