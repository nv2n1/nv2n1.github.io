---

title: "pdftoppm(1)"
name: "pdftoppm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdftoppm/"
description: "pdftoppm – Portable Document Format (PDF) to Portable Pixmap (PPM) converter (version 3.03)"
---

<p>pdftoppm – Portable Document Format (PDF) to Portable Pixmap (PPM) converter (version 3.03)</p> <h2>SYNOPSIS</h2>
<pre><code>pdftoppm [options] PDF-file PPM-root</code></pre><h2>DESCRIPTION</h2>
<p><b>Pdftoppm</b> converts Portable Document Format (PDF) files to color image files in Portable Pixmap (PPM) format, grayscale image files in Portable Graymap (PGM) format, or monochrome image files in Portable Bitmap (PBM) format.</p>
<p>Pdftoppm reads the PDF file, <i>PDF-file</i>, and writes one PPM file for each page, <i>PPM-root</i>-<i>number</i>.ppm, where <i>number</i> is the page number. If <i>PDF-file</i> is ´-', it reads the PDF file from stdin.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> number</i></dt> 
<dd>Specifies the first page to convert.</dd> 
<dt><b>-l</b><i> number</i></dt> 
<dd>Specifies the last page to convert.</dd> 
<dt><b>-o</b></dt> 
<dd>Generates only the odd numbered pages.</dd> 
<dt><b>-e</b></dt> 
<dd>Generates only the even numbered pages.</dd> 
<dt><b>-singlefile</b></dt> 
<dd>Writes only the first page and does not add digits.</dd> 
<dt><b>-r</b><i> number</i></dt> 
<dd>Specifies the X and Y resolution, in DPI. The default is 150 DPI.</dd> 
<dt><b>-rx</b><i> number</i></dt> 
<dd>Specifies the X resolution, in DPI. The default is 150 DPI.</dd> 
<dt><b>-ry</b><i> number</i></dt> 
<dd>Specifies the Y resolution, in DPI. The default is 150 DPI.</dd> 
<dt><b>-scale-to</b><i> number</i></dt> 
<dd>Scales the long side of each page (width for landscape pages, height for portrait pages) to fit in scale-to pixels. The size of the short side will be determined by the aspect ratio of the page.</dd> 
<dt><b>-scale-to-x</b><i> number</i></dt> 
<dd>Scales each page horizontally to fit in scale-to-x pixels. If scale-to-y is set to -1, the vertical size will determined by the aspect ratio of the page.</dd> 
<dt><b>-scale-to-y</b><i> number</i></dt> 
<dd>Scales each page vertically to fit in scale-to-y pixels. If scale-to-x is set to -1, the horizontal size will determined by the aspect ratio of the page.</dd> 
<dt><b>-scale-dimension-before-rotation</b></dt> 
<dd>Swaps horizontal and vertical size for a rotated (landscape) pdf before scaling instead of after.</dd> 
<dt><b>-x</b><i> number</i></dt> 
<dd>Specifies the x-coordinate of the crop area top left corner</dd> 
<dt><b>-y</b><i> number</i></dt> 
<dd>Specifies the y-coordinate of the crop area top left corner</dd> 
<dt><b>-W</b><i> number</i></dt> 
<dd>Specifies the width of crop area in pixels (default is 0)</dd> 
<dt><b>-H</b><i> number</i></dt> 
<dd>Specifies the height of crop area in pixels (default is 0)</dd> 
<dt><b>-sz</b><i> number</i></dt> 
<dd>Specifies the size of crop square in pixels (sets W and H)</dd> 
<dt><b>-cropbox</b></dt> 
<dd>Uses the crop box rather than media box when generating the files</dd> 
<dt><b>-hide-annotations</b></dt> 
<dd>Do not show annotations</dd> 
<dt><b>-mono</b></dt> 
<dd>Generate a monochrome PBM file (instead of a color PPM file).</dd> 
<dt><b>-gray</b></dt> 
<dd>Generate a grayscale PGM file (instead of a color PPM file).</dd> 
<dt><b>-displayprofile</b><i> displayprofilefile</i></dt> 
<dd>If poppler is compiled with colour management support, this option sets the display profile to the ICC profile stored in displayprofilefile.</dd> 
<dt><b>-defaultgrayprofile</b><i> defaultgrayprofilefile</i></dt> 
<dd>If poppler is compiled with colour management support, this option sets the DefaultGray color space to the ICC profile stored in defaultgrayprofilefile.</dd> 
<dt><b>-defaultrgbprofile</b><i> defaultrgbprofilefile</i></dt> 
<dd>If poppler is compiled with colour management support, this option sets the DefaultRGB color space to the ICC profile stored in defaultrgbprofilefile.</dd> 
<dt><b>-defaultcmykprofile</b><i> defaultcmykprofilefile</i></dt> 
<dd>If poppler is compiled with colour management support, this option sets the DefaultCMYK color space to the ICC profile stored in defaultcmykprofilefile.</dd> 
<dt><b>-png</b></dt> 
<dd>Generates a PNG file instead a PPM file.</dd> 
<dt><b>-jpeg</b></dt> 
<dd>Generates a JPEG file instead a PPM file.</dd> 
<dt><b>-jpegopt</b><i> jpeg-options</i></dt> 
<dd>When used with -jpeg, takes a list of options to control the jpeg compression. See <b>JPEG OPTIONS</b> for the available options.</dd> 
<dt><b>-tiff</b></dt> 
<dd>Generates a TIFF file instead a PPM file.</dd> 
<dt><b>-tiffcompression</b><i> none | packbits | jpeg | lzw | deflate</i></dt> 
<dd>Specifies the TIFF compression type. This defaults to &quot;none&quot;.</dd> 
<dt><b>-freetype</b><i> yes | no</i></dt> 
<dd>Enable or disable FreeType (a TrueType / Type 1 font rasterizer). This defaults to &quot;yes&quot;.</dd> 
<dt><b>-thinlinemode</b><i> none | solid | shape</i></dt> 
<dd>Specifies the thin line mode. This defaults to &quot;none&quot;.</dd> 
<dt>&quot;solid&quot;:</dt> 
<dd>adjust lines with a width less than one pixel to pixel boundary and paint it with a width of one pixel.</dd> 
<dt>&quot;shape&quot;:</dt> 
<dd>adjust lines with a width less than one pixel to pixel boundary and paint it with a width of one pixel but with a shape in proportion to its width.</dd> 
<dt><b>-aa</b><i> yes | no</i></dt> 
<dd>Enable or disable font anti-aliasing. This defaults to &quot;yes&quot;.</dd> 
<dt><b>-aaVector</b><i> yes | no</i></dt> 
<dd>Enable or disable vector anti-aliasing. This defaults to &quot;yes&quot;.</dd> 
<dt><b>-opw</b><i> password</i></dt> 
<dd>Specify the owner password for the PDF file. Providing this will bypass all security restrictions.</dd> 
<dt><b>-upw</b><i> password</i></dt> 
<dd>Specify the user password for the PDF file.</dd> 
<dt><b>-q</b></dt> 
<dd>Don't print any messages or errors.</dd> 
<dt><b>-progress</b></dt> 
<dd>Print progress info as each page is generated. Three space-separated fields are printed to STDERR: the number of the current page, the number of the last page that will be generated, and the path to the file written to.</dd> 
<dt><b>-sep</b><i> char</i></dt> 
<dd>Specify single character separator between name and page number, default - .</dd> 
<dt><b>-forcenum</b></dt> 
<dd>Force page number even if there is only one page.</dd> 
<dt><b>-v</b></dt> 
<dd>Print copyright and version information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information. (<b>-help</b> and <b>--help</b> are equivalent.)</dd>
</dl> <h2>EXIT CODES</h2>
<p>The Xpdf tools use the following exit codes:</p>
<dl> 
<dt>0</dt> 
<dd>No error.</dd> 
<dt>1</dt> 
<dd>Error opening a PDF file.</dd> 
<dt>2</dt> 
<dd>Error opening an output file.</dd> 
<dt>3</dt> 
<dd>Error related to PDF permissions.</dd> 
<dt>99</dt> 
<dd>Other error.</dd>
</dl> <h2>JPEG OPTIONS</h2>
<p>When JPEG output is specified, the -jpegopt option can be used to control the JPEG compression parameters. It takes a string of the form &quot;&lt;opt&gt;=&lt;val&gt;[,&lt;opt&gt;=&lt;val&gt;]&quot;. Currently the available options are:</p>
<dl> 
<dt><b>quality</b></dt> 
<dd>Selects the JPEG quality value. The value must be an integer between 0 and 100.</dd> 
<dt><b>progressive</b></dt> 
<dd>Select progressive JPEG output. The possible values are &quot;y&quot;, &quot;n&quot;, indicating progressive (yes) or non-progressive (no), respectively.</dd> 
<dt><b>optimize</b></dt> 
<dd>Sets whether to compute optimal Huffman coding tables for the JPEG output, which will create smaller files but make an extra pass over the data. The value must be &quot;y&quot; or &quot;n&quot;, with &quot;y&quot; performing optimization, otherwise the default Huffman tables are used.</dd>
</dl> <h2>AUTHOR</h2>
<p>The pdftoppm software and documentation are copyright 1996-2011 Glyph &amp; Cog, LLC.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1) <b><a href="/docs/linux/man/1-pdfseparate/">pdfseparate</a></b>(1), <b><a href="/docs/linux/man/1-pdfsig/">pdfsig</a></b>(1), <b><a href="/docs/linux/man/1-pdfunite/">pdfunite</a></b>(1)</p>
