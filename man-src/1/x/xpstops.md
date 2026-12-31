---

title: "xpstops(1)"
name: "xpstops"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpstops/"
description: "xpstops – XPS to PostScript converter"
---

<p>xpstops – XPS to PostScript converter</p> <h2>SYNOPSIS</h2>
<pre><code>xpstops [OPTION...] FILE [OUTPUT FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>xpstops</b> converts XPS documents to PostScript format. <b>xpstops</b> reads the XPS file, <i>FILE</i>, and writes a PostScript file, <i>OUTPUT FILE</i>. If <i>OUTPUT FILE</i> is not specified the output filename will be derived from the <i>FILE</i> filename.</p> <h2>OPTIONS</h2>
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
<p><b>--level2</b></p>
<p>Generate Level 2 PostScript. Level 2 supports color images and image compression.</p>
<p><b>--level3</b></p>
<p>Generate Level 3 PostScript. This enables all Level 2 features plus shading patterns and masked images. This is the default setting.</p>
<p><b>--eps</b></p>
<p>Generate an Encapsulated PostScript (EPS) file.</p>
<p><b>--paper</b>=<i>PAPER</i></p>
<p>Set the paper size to one of &quot;A0&quot;, &quot;A1&quot;, &quot;A2&quot;, &quot;A3&quot;, &quot;A4&quot;, &quot;A5&quot;, &quot;B4&quot;, &quot;B5&quot;, &quot;Letter&quot;, &quot;Tabloid&quot;, &quot;Ledger&quot;, &quot;Legal&quot;, &quot;Statement&quot;, &quot;Executive&quot;, &quot;Folio&quot;, &quot;Quarto&quot;, &quot;10x14&quot;.</p>
<p><b>--duplex</b></p>
<p>Adds the %%IncludeFeature: *Duplex DuplexNoTumble DSC comment to the PostScript file. This tells the print manager to enable duplexing.</p>
<p><b>--paper-width</b>=<i>WIDTH</i></p>
<p>The paper width.</p>
<p><b>--paper-height</b>=<i>HEIGHT</i></p>
<p>The paper height.</p>
<p><b>--expand</b></p>
<p>Expand pages smaller than the paper to fill the paper. By default, pages are not scaled.</p>
<p><b>--no-shrink</b></p>
<p>Don't scale pages which are larger than the paper. By default, pages larger than the paper are shrunk to fit.</p>
<p><b>--no-center</b></p>
<p>Don't center on the paper pages smaller than the paper (after any scaling). By default, pages smaller than the paper are aligned to the lower-left corner.</p> <h2>BUGS</h2>
<p>Please send bug reports to <b>https://bugzilla.gnome.org/enter_bug.cgi?product=libgxps</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xpstojpeg/">xpstojpeg</a></b>(1) <b><a href="/docs/linux/man/1-xpstopng/">xpstopng</a></b>(1) <b><a href="/docs/linux/man/1-xpstopdf/">xpstopdf</a></b>(1) <b><a href="/docs/linux/man/1-xpstosvg/">xpstosvg</a></b>(1)</p>
