---

title: "dvipos(1)"
name: "dvipos"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvipos/"
description: "dvipos – compute positions in a DVI file"
---

<p>dvipos – compute positions in a DVI file</p>
 <h2>SYNOPSIS</h2>
<pre><code>dvipos [ OPTION... ] infile[.dvi]</code></pre><h2>DESCRIPTION</h2>
<p><b>dvipos</b> parses a DVI file looking for <i>pos:</i> specials. It currently recognizes <i>pos:pxy</i>, <i>pos:pxywhd</i>, <i>pos:pxyplus</i>, <i>pos:begbox</i>, <i>pos:endbox</i>, <i>pos:beglines</i>, and <i>pos:endlines</i>. It then outputs the information from those specials along with information that only a DVI postprocessor could determine, such as the current <i>x</i> and <i>y</i> location. The output looks like: <br/>
</p>
<pre>\pospxywhd{text:54}{54}{10663sp}{8535sp}{21326sp}{34081sp}{0sp}
</pre>
<p>and is suitable for including in a <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) or <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1) auxiliary file, such as <i>document.tuo</i>, to be read in by the next run of the <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) or similar typesetting engine.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>print usage.</dd> 
<dt><b>-W, --warning</b></dt> 
<dd>print warnings.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>print verbose output.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>print <b><a href="/docs/linux/man/1-dvitype/">dvitype</a></b>(1) debugging data.</dd> 
<dt><b>-s, --smashchars</b></dt> 
<dd>regard height and depth as zero.</dd> 
<dt><b>-o, --output=</b><i>FILE</i></dt> 
<dd>send all output to FILE. Without this option, output goes to stdout.</dd> 
<dt><b>-b, --bbox[=</b><i>FILE</i>]</dt> 
<dd>send bounding box to FILE (default FILE is <i>infile.pos</i>).</dd> 
<dt><b>-f, --framed[=</b><i>BASE</i>]</dt> 
<dd>request copy of DVI file, <i>BASE.dvi</i>, with bounding boxes <b>framed</b> (default FILE is <i>infile_frames.dvi</i>). See the <b>--framesize</b> option.</dd> 
<dt><b>-m, --mag=</b><i>INT</i></dt> 
<dd>override <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) magnification by INT.</dd> 
<dt><b>-w, --framesize=</b><i>INT</i></dt> 
<dd>set frame rule size by INT (default 6554 = .1pt).</dd> 
<dt><b>-p, --pages=</b><i>X:Y</i></dt> 
<dd>set page ranges from X to Y.  </dd>
</dl> <h2>USAGE</h2>
<p><b>dvipos</b> is run mostly behind the scenes by ConTeXt's <b><a href="/docs/linux/man/1-texexec/">texexec</a></b>(1) between runs of <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) or <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1), in order to provide information to and get information about positional graphics. These graphics are provided by the MetaFun interface to <b><a href="/docs/linux/man/1-mpost/">mpost</a></b>(1). <b>dvipos</b> is not used (or needed) in PDF-output mode but is needed for DVI-output mode. <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1) starting with version 1.40 can produce position information even in DVI mode, so once the ConTeXt macros take advantage of this feature, the need for <b>dvipos</b> will fade.</p>
<p>Until then, here is a typical use of <b>dvipos</b>: <br/>
</p>
<pre>dvipos notes.dvi
</pre><p>The position information that is output is collected by <b><a href="/docs/linux/man/1-texexec/">texexec</a></b>(1) to include in the <i>notes.tuo</i> auxiliary file to use in the next run.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>Extract positions from <i>doc.dvi</i>, with output to <i>doc.loc</i>:</dt> 
<dd>dvipos -o doc.loc doc.dvi</dd> 
<dt>Same as above, but also send bbox information to <i>doc.pos</i>:</dt> 
<dd>dvipos -b -o doc.loc doc.dvi</dd> 
<dt>Instead send bbox information to <i>/tmp/debug.pos</i>:</dt> 
<dd>dvipos -b=/tmp/debug.pos -o doc.loc doc.dvi  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), <b><a href="/docs/linux/man/1-dvitype/">dvitype</a></b>(1), <b><a href="/docs/linux/man/1-mpost/">mpost</a></b>(1), <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1), <b><a href="/docs/linux/man/1-texexec/">texexec</a></b>(1).</p>
<p>For more about positional graphics, see the MetaFun documentation on the ConTeXt wiki ⟨URL: https://wiki.contextgarden.net/MetaFun ⟩.</p>
 <h2>BUGS</h2>
<p>If you specify a file for the <b>-b</b> option, you must join the option and name with <b>=</b> rather than (the more common) space: <br/>
</p>
<pre>dvipos -b=/tmp/debug.pos notes.dvi
</pre>
<p>works, but <br/>
</p>
<pre>dvipos -b /tmp/debug.pos notes.dvi
</pre>
<p>does not.</p>
 <h2>AUTHOR</h2>
<p><b>dvipos</b> is written by Jin-Hwan Cho &lt;chofchof@ktug.or.kr&gt;. It is free software (GPLv2 or later). This manpage was written by Sanjoy Mahajan &lt;sanjoy@mit.edu&gt; and is in the public domain. It is currently maintained as part of TeX Live.</p>
