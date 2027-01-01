---

title: "latex2png(1)"
name: "latex2png"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latex2png/"
description: "latex2png – Convert a LaTeX file to a PNG image"
---

<p>latex2png – Convert a LaTeX file to a PNG image</p> <h2>DESCRIPTION</h2>
<p>latex2png <b>--</b> Convert a LaTeX file to a PNG image</p> <h2>SYNOPSIS</h2>
<pre><code>latex2png [-d density] [-h] [-k] [-c] [-g] [-m] [-H home dir] file[.tex|.eps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>latex2png</i> command converts a LaTeX file into a PNG image. The first page is translated into an image at the specified resolution. <i>latex2png</i> can also be used to convert encapsulated postscript (EPS) files to PNG images.</p> <h2>OPTIONS</h2>
<p><b>-c</b> produce color image</p>
<dl> 
<dt><b>-d</b> density</dt> 
<dd><i>density</i> is the number of dots per inch to use in the created image (default 144 dpi)</dd>
</dl>
<p><b>-g</b> produce gray images</p>
<dl> 
<dt><b>-h</b> help</dt> 
 
<dt><b>-H</b> home_dir</dt> 
<dd><i>home_dir</i> is a directory to be included in search path (default is directory that contains the LaTeX file). This is used to create PNG images in another directory (e.g., /tmp) and still allow LaTeX to find files that it needs to include.</dd> 
<dt><b>-k</b> keep intermediate files (for debugging)</dt> 
 
<dt><b>-m</b> produce monochrome (black and white) image</dt> 
<dd>(default)</dd> 
<dt><b>-v</b> version</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>latex2png <b>-d</b> 144 /tmp/file</dt> 
<dd>#create /tmp/file.png at 144 dpi</dd> 
<dt>latex2png file.eps</dt> 
<dd>#create file.png</dd> 
<dt>latex2png file.tex</dt> 
<dd>#create file.png via latex</dd> 
<dt>latex2png <b>-H</b> . /tmp/file</dt> 
<dd>#search the cwd for image files</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>latex2png</b> is a part of <b>latex2rtf</b> and has a special mode to assist in finding the baseline of a latex equation. Documentation for <b>latex2rtf</b> may be found in <b>latex2rtf.info,</b> the PDF file <b>latex2rtf.pdf</b> or the HTML file <b>latex2rtf.html</b> which are made from the TeXInfo source file <b>latex2rtf.texi.</b></p>
