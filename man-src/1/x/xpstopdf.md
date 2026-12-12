---

title: "xpstopdf(1)"
name: "xpstopdf"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpstopdf/"
description: "xpstopdf – XPS to PDF converter"
---

<p> xpstopdf &#8211; XPS to PDF converter </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>xpstopdf</code> [<i>OPTION</i>&#8230;] FILE [<i>OUTPUT FILE</i>]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>xpstopdf</code></p>
<dd>converts XPS documents to PDF format. <code>xpstopdf</code> reads the XPS file, <i>FILE</i>, and writes a PDF file, <i>OUTPUT FILE</i>. If <i>OUTPUT FILE</i> is not specified the output filename will be derived from the <i>OUTPUT FILE</i> filename.</dd>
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
<p> <code>--paper-width</code>=<i>WIDTH</i></p>
<dl>
<dd> The paper width.</dd></dl>
<p> <code>--paper-height</code>=<i>HEIGHT</i></p>
<dl>
<dd> The paper height.</dd></dl>
<p> <code>--expand</code></p>
<dl>
<dd> Expand pages smaller than the paper to fill the paper. By default, pages are not scaled.</dd></dl>
<p> <code>--no-shrink</code></p>
<dl>
<dd> Don&#8217;t scale pages which are larger than the paper. By default, pages larger than the paper are shrunk to fit.</dd></dl>
<p> <code>--no-center</code></p>
<dl>
<dd> Don&#8217;t center on the paper pages smaller than the paper (after any scaling). By default, pages smaller than the paper are aligned to the lower-left corner.</dd></dl>
<h2>BUGS</h2>
<p> Please send bug reports to m[blue]<code><a rel="nofollow" href="https://bugzilla.gnome.org/enter_bug.cgi?product=libgxps">https://bugzilla.gnome.org/enter_bug.cgi?product=libgxps</a></code>m[].</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-xpstojpeg/">xpstojpeg</a></code>(1) <code><a href="/docs/linux/man/1-xpstopng/">xpstopng</a></code>(1) <code><a href="/docs/linux/man/1-xpstops/">xpstops</a></code>(1) <code><a href="/docs/linux/man/1-xpstosvg/">xpstosvg</a></code>(1) </p>
