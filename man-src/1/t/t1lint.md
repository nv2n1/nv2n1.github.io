---

title: "t1lint(1)"
name: "t1lint"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1lint/"
description: "t1lint – check a PostScript Type 1 font for correctness"
---

<p>t1lint – check a PostScript Type 1 font for correctness</p> <h2>SYNOPSIS</h2>
<pre><code>t1lint font [font...]</code></pre><h2>DESCRIPTION</h2>
<p><b>T1lint</b> checks PostScript Type 1 font programs for correctness. Any errors or variances from the specification are reported to standard error. If there are no errors, the command prints nothing. It exits with status 0 if all fonts were OK, and status 1 otherwise. If no input files are supplied, t1lint reads a font from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not generate any error messages. The only output will be the exit status.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version number and some short non-warranty information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-t1disasm/">t1disasm</a></b>(1)</p>
<p><i>Adobe Type 1 Font Format</i></p> <h2>AUTHOR</h2>
<p>Eddie Kohler (ekohler@gmail.com)</p>
