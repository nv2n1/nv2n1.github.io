---

title: "ttftotype42(1)"
name: "ttftotype42"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttftotype42/"
description: "ttftotype42 – create PostScript Type 42 wrapper of TrueType font"
---

<p>ttftotype42 – create PostScript Type 42 wrapper of TrueType font</p> <h2>SYNOPSIS</h2>
<pre><code>ttftotype42 [input [output]]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ttftotype42</b> converts TrueType or TrueType-flavored OpenType font programs into PostScript Type 42 format, which is a wrapper for the TrueType outlines. This conversion preserves all outlines and hint information from the original TrueType font. The Type 42 wrapper uses glyph names identical to those expected by <b><a href="/docs/linux/man/1-pdflatex/">pdflatex</a></b>(1) or <b><a href="/docs/linux/man/1-otftotfm/">otftotfm</a></b>(1), so encoding files suitable for TrueType fonts and <b>pdflatex</b> will also work for the Type 42 fonts and <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1). If the file <i>output</i> is not specified output goes to the standard output. If the file <i>input</i> is not specified input comes from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b><i> file, </i><b>--output</b><i> file</i></dt> 
<dd>Write output font to <i>file</i> instead of the standard output.  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not generate any error messages.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version number and some short non-warranty information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cfftot1/">cfftot1</a></b>(1), <b><a href="/docs/linux/man/1-otftotfm/">otftotfm</a></b>(1), <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1), <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1)</p>
<p>Adobe Technical Note #5012, <i>The Type 42 Font Format Specification</i></p>
<p><i>OpenType Specification</i>, Version 1.4</p> <h2>AUTHOR</h2>
<p>Eddie Kohler (ekohler@gmail.com)</p>
<p>The latest version is available from: <br/> http://www.lcdf.org/type/</p>
