---
title: "muraster(1)"
name: "muraster"
section: "1"
letter: "m"
url: "/docs/linux/man/1-muraster/"
description: "muraster -"
---

<p>muraster -</p>
<p>This is a much simpler version of <i>mutool draw</i> command. As such it can be used to quickly rasterize an input file with a set of options.</p> <h2>Command Line Options</h2> 
<pre>muraster [options] file [pages]
</pre>
<p><i>[options]</i></p> <dl> 
<dt><b><i>-p</i> password</b></dt> 
<dd>The password needed to open a password protected <i>PDF</i> file.</dd> 
<dt><b><i>-o</i> filename</b></dt> 
<dd>The output file name.</dd> 
<dt><b><i>-F</i> format</b></dt> 
<dd>The output format (default inferred from output file name), e.g. <i>pam</i>, <i>pbm</i>, <i>pgm</i>, <i>pkm</i>, <i>ppm</i>.</dd> 
<dt><b><i>-s</i> information</b></dt> 
<dd>Show extra information: - <i>m</i>: show memory use. - <i>t</i>: show timings.</dd> 
<dt><b><i>-R</i> rotation</b></dt> 
<dd>Set a rotation for the output (default <i>auto</i>): - <i>auto</i>. - <i>0</i>. - <i>90</i>. - <i>180</i>. - <i>270</i>. - <i>clockwise</i>.</dd> 
<dt><b><i>-r</i> x,y</b></dt> 
<dd>Comma separated x and y resolution in DPI (default: 300,300).</dd> 
<dt><b><i>-w</i> width</b></dt> 
<dd>Printable width (in inches) (default: 8.27).</dd> 
<dt><b><i>-h</i> height</b></dt> 
<dd>Printable height (in inches) (default: 11.69).</dd> 
<dt><b><i>-f</i></b></dt> 
<dd>Fit file to page if too large.</dd> 
<dt><b><i>-B</i> height</b></dt> 
<dd>Set the minimum band height (e.g. 32).</dd> 
<dt><b><i>-M</i> memory</b></dt> 
<dd>Sets the maximum band memory (e.g. 655360).</dd> 
<dt><b><i>-W</i> width</b></dt> 
<dd>Page width for EPUB layout.</dd> 
<dt><b><i>-H</i> height</b></dt> 
<dd>Page height for EPUB layout.</dd> 
<dt><b><i>-S</i> size</b></dt> 
<dd>Font size for EPUB layout.</dd> 
<dt><b><i>-U</i> filename</b></dt> 
<dd>File name of user stylesheet for EPUB layout</dd> 
<dt><b><i>-X</i></b></dt> 
<dd>Disable document styles for EPUB layout</dd> 
<dt><b><i>-A</i> level</b></dt> 
<dd>Set anti-aliasing level.</dd>
</dl> <ul> <li><i>0</i>: off.</li> <li><i>2</i>: 4 levels.</li> <li><i>4</i>: 16 levels.</li> <li><i>8</i>: 256 levels.</li>
</ul>
<dl> 
<dt><b><i>-A</i> graphics level / text level</b></dt> 
<dd>Independently set the anti-aliasing levels for graphics and text. <p>e.g. <i>-A 0/4</i>.</p> </dd>
</dl>
<dl> 
<dt><b><i>[pages]</i></b></dt> 
<dd>A comma separated list of page numbers and ranges.</dd>
</dl><p><b>Example usage #1:</b></p>
<p>This will render a raster file from page one of the input file &quot;mupdf_explored.pdf&quot;. The output file will be called &quot;test.ppm&quot;, have a clockwise rotation and specific graphics/text anti-aliasing applied.</p> 
<pre>muraster -o test.ppm -R clockwise -A 0/8 mupdf_explored.pdf 1
</pre>
