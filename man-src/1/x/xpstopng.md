---

title: "xpstopng(1)"
name: "xpstopng"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpstopng/"
description: "xpstopng – XPS to PNG converter"
---

<p>xpstopng – XPS to PNG converter</p> <h2>SYNOPSIS</h2>
<pre><code>xpstopng [OPTION...] FILE [OUTPUT FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>xpstopng</b> converts XPS documents to PNG format. <b>xpstopng</b> reads the XPS file, <i>FILE</i>, and writes a PNG file per page with the page number and file type appended to <i>OUTPUT FILE</i>. If <i>OUTPUT FILE</i> is not specified &quot;page&quot; will be used.</p> <h2>OPTIONS</h2>
<p><b>-?</b>, <b>--help</b></p>
<p>Show help options.</p>
<p><b>-d</b> <i>DOCUMENT</i>, <b>--document</b>=<i>DOCUMENT</i></p>
<p>The document inside the XPS file to convert. By default, the first document of the XPS file is used.</p>
<p><b>-f</b> <i>PAGE</i>, <b>--first</b>=<i>PAGE</i></p>
<p>The first page to convert.</p>
<p><b>-l</b> <i>PAGE</i>, <b>--last</b>=<i>PAGE</i></p>
<p>The last page to convert.</p>
<p><b>-o</b>, <b>--odd</b></p>
<p>Convert only odd pages.</p>
<p><b>-e</b>, <b>--even</b></p>
<p>Convert only even pages.</p>
<p><b>-r</b> <i>RESOLUTION</i>, <b>--resolution</b>=<i>RESOLUTION</i></p>
<p>Horizontal and vertical resolution in PPI (Pixels Per Inch). The default is 150 PPI.</p>
<p><b>--rx</b>=<i>RESOLUTION</i></p>
<p>Horizontal resolution in PPI (Pixels Per Inch). The default is 150 PPI.</p>
<p><b>--ry</b>=<i>RESOLUTION</i></p>
<p>Vertical resolution in PPI (Pixels Per Inch). The default is 150 PPI.</p>
<p><b>-x</b> <i>X</i>, <b>--crop-x</b>=<i>X</i></p>
<p>The x-coordinate of the crop area top left corner.</p>
<p><b>-y</b> <i>Y</i>, <b>--crop-y</b>=<i>Y</i></p>
<p>The y-coordinate of the crop area top left corner.</p>
<p><b>-w</b> <i>WIDTH</i>, <b>--crop-width</b>=<i>WIDTH</i></p>
<p>The width of crop area.</p>
<p><b>-h</b> <i>HEIGHT</i>, <b>--crop-height</b>=<i>HEIGHT</i></p>
<p>The height of crop area.</p>
<p><b>-t</b>, <b>--transparent-bg</b></p>
<p>Use a transparent background for pages instead of white.</p> <h2>BUGS</h2>
<p>Please send bug reports to <b>https://bugzilla.gnome.org/enter_bug.cgi?product=libgxps</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xpstojpeg/">xpstojpeg</a></b>(1) <b><a href="/docs/linux/man/1-xpstopdf/">xpstopdf</a></b>(1) <b><a href="/docs/linux/man/1-xpstops/">xpstops</a></b>(1) <b><a href="/docs/linux/man/1-xpstosvg/">xpstosvg</a></b>(1)</p>
