---

title: "xpstops(1)"
name: "xpstops"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpstops/"
description: "xpstops – XPS to PostScript converter"
---

<p> xpstops &#8211; XPS to PostScript converter </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>xpstops</code> [<i>OPTION</i>&#8230;] FILE [<i>OUTPUT FILE</i>]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>xpstops</code></p>
<dd>converts XPS documents to PostScript format. <code>xpstops</code> reads the XPS file, <i>FILE</i>, and writes a PostScript file, <i>OUTPUT FILE</i>. If <i>OUTPUT FILE</i> is not specified the output filename will be derived from the <i>OUTPUT FILE</i> filename.</dd>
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
<p> <code>--level2</code></p>
<dl>
<dd> Generate Level 2 PostScript. Level 2 supports color images and image compression.</dd></dl>
<p> <code>--level3</code></p>
<dl>
<dd> Generate Level 3 PostScript. This enables all Level 2 features plus shading patterns and masked images. This is the default setting.</dd></dl>
<p> <code>--eps</code></p>
<dl>
<dd> Generate an Encapsulated PostScript (EPS) file.</dd></dl>
<p> <code>--paper</code>=<i>PAPER</i></p>
<dl>
<dd> Set the paper size to one of &quot;A0&quot;, &quot;A1&quot;, &quot;A2&quot;, &quot;A3&quot;, &quot;A4&quot;, &quot;A5&quot;, &quot;B4&quot;, &quot;B5&quot;, &quot;Letter&quot;, &quot;Tabloid&quot;, &quot;Ledger&quot;, &quot;Legal&quot;, &quot;Statement&quot;, &quot;Executive&quot;, &quot;Folio&quot;, &quot;Quarto&quot;, &quot;10&#215;14&quot;.</dd></dl>
<p> <code>--duplex</code></p>
<dl>
<dd> Adds the %%IncludeFeature: *Duplex DuplexNoTumble DSC comment to the PostScript file. This tells the print manager to enable duplexing.</dd></dl>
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
<p> <code><a href="/docs/linux/man/1-xpstojpeg/">xpstojpeg</a></code>(1) <code><a href="/docs/linux/man/1-xpstopng/">xpstopng</a></code>(1) <code><a href="/docs/linux/man/1-xpstopdf/">xpstopdf</a></code>(1) <code><a href="/docs/linux/man/1-xpstosvg/">xpstosvg</a></code>(1) </p>
