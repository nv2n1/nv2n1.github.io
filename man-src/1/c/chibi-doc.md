---
title: "chibi-doc(1)"
name: "chibi-doc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chibi-doc/"
description: "chibi-doc – generate documentation from Scheme scribble syntax"
---

<p>chibi-doc – generate documentation from Scheme scribble syntax</p>
 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>chibi-doc</code></td> <td>[<b>-hst</b>] [<i>file</i>]</td> </tr>
</table><table> <tr> <td><code>chibi-doc</code></td> <td><i>dotted.name.of.module</i> [<i>identifier</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>chibi-doc</b> is a tool to generate documenatation from Scheme scribble syntax from Racket. It works like a UNIX filter, translating from the current input or a file to the standard output. You can also specify a module name, with components separated with dots, and it will search for the module and generate documentation for it by processing literate comments in the module or any of its source files. These comments are any line beginning with the characters <i>;;&gt;</i></p>
<p>The scribble syntax is described <a href="https://docs.racket-lang.org/scribble/index.html">in the manual</a>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Output in HTML format (the default).  </dd> 
<dt><b>-s</b></dt> 
<dd>Output in SXML format.  </dd> 
<dt><b>-t</b></dt> 
<dd>Output in text format (the default for describing a single identifier).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Alex Shinn</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs <a href="https://github.com/ashinn/chibi-scheme">on Github</a>.</p>
 <h2>SEE ALSO</h2>
<p><b>chibi-scheme</b>(1)</p>
