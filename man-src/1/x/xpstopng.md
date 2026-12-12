---

title: "xpstopng(1)"
name: "xpstopng"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpstopng/"
description: "xpstopng – XPS to PNG converter"
---

<p> xpstopng &#8211; XPS to PNG converter </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>xpstopng</code> [<i>OPTION</i>&#8230;] FILE [<i>OUTPUT FILE</i>]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>xpstopng</code></p>
<dd>converts XPS documents to PNG format. <code>xpstopng</code> reads the XPS file, <i>FILE</i>, and writes a PNG file per page with the page number and file type appended to <i>OUTPUT FILE</i>. If <i>OUTPUT FILE</i> is not specified &quot;page&quot; will be used.</dd>
<h2>OPTIONS</h2>
<p> <code>-?</code>, <code>--help</code></p>
<dl>
<dd> Show help options.</dd></dl>
<p> <code>-d</code> <i>DOCUMENT</i>, <code>--document</code>=<i>DOCUMENT</i></p>
<dl>
<dd> The document inside the XPS file to convert. By default, the first document of the XPS file is used.</dd></dl>
<p> <code>-f</code> <i>PAGE</i>, <code>--first</code>=<i>PAGE</i></p>
<dl>
<dd> The first page to convert.</dd></dl>
<p> <code>-l</code> <i>PAGE</i>, <code>--last</code>=<i>PAGE</i></p>
<dl>
<dd> The last page to convert.</dd></dl>
<p> <code>-o</code>, <code>--odd</code></p>
<dl>
<dd> Convert only odd pages.</dd></dl>
<p> <code>-e</code>, <code>--even</code></p>
<dl>
<dd> Convert only even pages.</dd></dl>
<p> <code>-r</code> <i>RESOLUTION</i>, <code>--resolution</code>=<i>RESOLUTION</i></p>
<dl>
<dd> Horizontal and vertical resolution in PPI (Pixels Per Inch). The default is 150 PPI.</dd></dl>
<p> <code>--rx</code>=<i>RESOLUTION</i></p>
<dl>
<dd> Horizontal resolution in PPI (Pixels Per Inch). The default is 150 PPI.</dd></dl>
<p> <code>--ry</code>=<i>RESOLUTION</i></p>
<dl>
<dd> Vertical resolution in PPI (Pixels Per Inch). The default is 150 PPI.</dd></dl>
<p> <code>-x</code> <i>X</i>, <code>--crop-x</code>=<i>X</i></p>
<dl>
<dd> The x-coordinate of the crop area top left corner.</dd></dl>
<p> <code>-y</code> <i>Y</i>, <code>--crop-y</code>=<i>Y</i></p>
<dl>
<dd> The y-coordinate of the crop area top left corner.</dd></dl>
<p> <code>-w</code> <i>WIDTH</i>, <code>--crop-width</code>=<i>WIDTH</i></p>
<dl>
<dd> The width of crop area.</dd></dl>
<p> <code>-h</code> <i>HEIGHT</i>, <code>--crop-height</code>=<i>HEIGHT</i></p>
<dl>
<dd> The height of crop area.</dd></dl>
<p> <code>-t</code>, <code>--transparent-bg</code></p>
<dl>
<dd> Use a transparent background for pages instead of white.</dd></dl>
<h2>BUGS</h2>
<p> Please send bug reports to m[blue]<code><a rel="nofollow" href="https://bugzilla.gnome.org/enter_bug.cgi?product=libgxps">https://bugzilla.gnome.org/enter_bug.cgi?product=libgxps</a></code>m[].</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-xpstojpeg/">xpstojpeg</a></code>(1) <code><a href="/docs/linux/man/1-xpstopdf/">xpstopdf</a></code>(1) <code><a href="/docs/linux/man/1-xpstops/">xpstops</a></code>(1) <code><a href="/docs/linux/man/1-xpstosvg/">xpstosvg</a></code>(1) </p>
