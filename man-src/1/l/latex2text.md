---
title: "latex2text(1)"
name: "latex2text"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latex2text/"
description: "latex2text – part of pylatexenc: simple LaTeX parser provider conversion to/from unicode"
---

<p>latex2text – part of pylatexenc: simple LaTeX parser provider conversion to/from unicode</p> <h2>DESCRIPTION</h2>
<p>usage: latex2text [--code LATEX_CODE] [--tolerant-parsing]</p>
<dl> 
 
<dd>[--no-tolerant-parsing] [--math-mode {text,with-delimiters,verbatim,remove}] [--fill-text [FILL_TEXT]] [--keep-comments] [--no-keep-comments] [--strict-latex-spaces {off,on,based-on-source,macros,except-in-equations}] [--keep-braced-groups] [--no-keep-braced-groups] [--keep-braced-groups-minlen KEEP_BRACED_GROUPS_MINLEN] [-q] [-v] [--version] [--help] [FILE [FILE ...]]</dd>
</dl> <h3>Input options:</h3>
<dl> 
<dt><b>--code</b> LATEX_CODE, <b>-c</b> LATEX_CODE</dt> 
<dd>Convert the given LATEX_CODE to unicode text instead of reading from FILE or standard input. You cannot specify FILEs if you use this option, and any standard input is ignored.</dd> 
<dt>FILE</dt> 
<dd>Input files to read LaTeX code from. If no FILE(s) is/are specified, LaTeX code is read from standard input unless <b>--code</b> is specified</dd>
</dl> <h3>LatexWalker options:</h3>
<p><b>--tolerant-parsing</b></p>
<dl> 
<dt><b>--no-tolerant-parsing</b></dt> 
<dd>Tolerate syntax errors when parsing, and attempt to continue (default yes)</dd>
</dl> <h3>LatexNodes2Text options:</h3>
<dl> 
<dt><b>--math-mode</b> {text,with-delimiters,verbatim,remove}</dt> 
<dd>How to handle chunks of math mode LaTeX code. 'text' = convert to text like the rest; 'with-delimiters' = same as 'text' but retain the original math mode delimiters; 'verbatim' = keep verbatim LaTeX code; 'remove' = remove from input entirely</dd> 
<dt><b>--fill-text</b> [FILL_TEXT]</dt> 
<dd>Attempt to wrap text to the given width, or 80 columns if option is specified with no argument</dd>
</dl>
<p><b>--keep-comments</b></p>
<dl> 
<dt><b>--no-keep-comments</b></dt> 
<dd>Keep LaTeX comments in text output (default no)</dd> 
<dt><b>--strict-latex-spaces</b> {off,on,based-on-source,macros,except-in-equations}</dt> 
<dd>How to handle whitespace. See documentation for the class LatexNodes2Text().</dd>
</dl>
<p><b>--keep-braced-groups</b></p>
<dl> 
<dt><b>--no-keep-braced-groups</b></dt> 
<dd>Keep LaTeX {braced groups} in text output (default no)</dd> 
<dt><b>--keep-braced-groups-minlen</b> KEEP_BRACED_GROUPS_MINLEN</dt> 
<dd>Only apply <b>--keep-braced-groups</b> to groups that contain at least this many characters</dd>
</dl> <h3>General options:</h3>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress warning messages</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Show this help information and exit</dd>
</dl> <h2>AUTHORS</h2><p> pylatexenc was primarily written by Philippe Faist.</p> <h2>SEE ALSO</h2><p> This script is part of pylatexenc. Full documentation for the pylatexenc suite <br/> can be consulted at https://pylatexenc.readthedocs.io .</p>
