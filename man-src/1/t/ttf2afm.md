---

title: "ttf2afm(1)"
name: "ttf2afm"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttf2afm/"
description: "ttf2afm – generate afm files for TrueType fonts for a given encoding"
---

<p>ttf2afm – generate afm files for TrueType fonts for a given encoding</p> <h2>SYNOPSIS</h2>
<pre><code>ttf2afm [options] ttf-file</code></pre><h2>DESCRIPTION</h2>
<p><b>ttf2afm</b> is used to generate Adobe Font Metrics (AFM) files for TrueType (TTF) fonts to allow them to be used with TeX.</p>
<p><b>ttf2afm</b> takes the name of a TrueType font file as a required argument. It may also take one or more options from the list below; <b>-i</b> and <b>-u</b> are mutually exclusive.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>force printing glyph names in form `index'<i>decnum</i></dd> 
<dt><b>-u</b></dt> 
<dd>force printing glyph names in form `uni'<i>hexnum</i></dd> 
<dt><b>-c</b> <i>name</i></dt> 
<dd>write encoding tables to file <i>name.eMN</i>, where <i>M</i> is the platform ID and <i>N</i> is the encoding ID</dd> 
<dt><b>-v</b></dt> 
<dd>print program version</dd> 
<dt><b>-e</b> <i>enc</i></dt> 
<dd>encode AFM output using encoding vector from <i>enc</i></dd> 
<dt><b>-o</b> <i>outfile</i></dt> 
<dd>output to file <i>outfile</i> instead of standard output</dd> 
<dt><b>-m</b> <i>num</i></dt> 
<dd>use Unicode mapping <i>num</i> in the font</dd>
</dl>
<p>Platform numbers can be one of</p>
<dl> 
<dt>0</dt> 
<dd>Apple Unicode</dd> 
<dt>1</dt> 
<dd>Macintosh</dd> 
<dt>2</dt> 
<dd>ISO</dd> 
<dt>3</dt> 
<dd>Microsoft</dd>
</dl>
<p>Encodings can be</p>
<dl> 
<dt>0</dt> 
<dd>Roman (if platform is Macintosh)</dd> 
<dt>0</dt> 
<dd>Symbol (if platform is Microsoft)</dd> 
<dt>1</dt> 
<dd>Unicode (if platform is Microsoft)</dd>
</dl> <h2>SEE ALSO</h2>
<p>afm2tfm(1), <a href="/docs/linux/man/1-afm2pl/">afm2pl</a>(1).</p>
<p>FontForge (https://fontforge.org), <br/> LCDF TypeTools (https://lcdf.org).</p>
<p>A closer look at TrueType fonts and pdfTeX, Hàn The Thành, https://tug.org/TUGboat/tb30-1/tb94thanh.pdf</p> <h2>AUTHOR</h2>
<p><b>ttf2afm</b> is part of pdfTeX and was written by Hàn The Thành.</p>
<p>This manual page was originally written by C.M. Connelly, for the Debian GNU/Linux system, and updated by Karl Berry and others.</p>
<p>Public discussion list for ttf2afm: https://lists.tug.org/pdftex</p>
