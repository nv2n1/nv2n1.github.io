---

title: "pdftops(1)"
name: "pdftops"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdftops/"
description: "pdftops – Portable Document Format (PDF) to PostScript converter (version 3.03)"
---

<p>pdftops – Portable Document Format (PDF) to PostScript converter (version 3.03)</p> <h2>SYNOPSIS</h2>
<pre><code>pdftops [options] &lt;PDF-file&gt; [&lt;PS-file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>Pdftops</b> converts Portable Document Format (PDF) files to PostScript so they can be printed.</p>
<p>Pdftops reads the PDF file, <i>PDF-file</i>, and writes a PostScript file, <i>PS-file</i>. If <i>PS-file</i> is not specified, pdftops converts <i>file.pdf</i> to <i>file.ps</i> (or <i>file.eps</i> with the -eps option). If <i>PS-file</i> is ´-', the PostScript is sent to stdout. If <i>PDF-file</i> is ´-', Pdftops reads the PDF file from stdin.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> number</i></dt> 
<dd>Specifies the first page to print.</dd> 
<dt><b>-l</b><i> number</i></dt> 
<dd>Specifies the last page to print.</dd> 
<dt><b>-level1</b></dt> 
<dd>Generate Level 1 PostScript. The resulting PostScript files will be significantly larger (if they contain images), but will print on Level 1 printers. This also converts all images to black and white. No more than one of the PostScript level options (-level1, -level1sep, -level2, -level2sep, -level3, -level3sep) may be given.</dd> 
<dt><b>-level1sep</b></dt> 
<dd>Generate Level 1 separable PostScript. All colors are converted to CMYK. Images are written with separate stream data for the four components.</dd> 
<dt><b>-level2</b></dt> 
<dd>Generate Level 2 PostScript. Level 2 supports color images and image compression. This is the default setting.</dd> 
<dt><b>-level2sep</b></dt> 
<dd>Generate Level 2 separable PostScript. All colors are converted to CMYK. The PostScript separation convention operators are used to handle custom (spot) colors.</dd> 
<dt><b>-level3</b></dt> 
<dd>Generate Level 3 PostScript. This enables all Level 2 features plus CID font embedding.</dd> 
<dt><b>-level3sep</b></dt> 
<dd>Generate Level 3 separable PostScript. The separation handling is the same as for -level2sep.</dd> 
<dt><b>-eps</b></dt> 
<dd>Generate an Encapsulated PostScript (EPS) file. An EPS file contains a single image, so if you use this option with a multi-page PDF file, you must use -f and -l to specify a single page. No more than one of the mode options (-eps, -form) may be given.</dd> 
<dt><b>-form</b></dt> 
<dd>Generate a PostScript form which can be imported by software that understands forms. A form contains a single page, so if you use this option with a multi-page PDF file, you must use -f and -l to specify a single page. The -level1 option cannot be used with -form. No more than one of the mode options (-eps, -form) may be given.</dd> 
<dt><b>-opi</b></dt> 
<dd>Generate OPI comments for all images and forms which have OPI information. (This option is only available if pdftops was compiled with OPI support.)</dd> 
<dt><b>-binary</b></dt> 
<dd>Write binary data in Level 1 PostScript. By default, pdftops writes hex-encoded data in Level 1 PostScript. Binary data is non-standard in Level 1 PostScript but reduces the file size and can be useful when Level 1 PostScript is required only for its restricted use of PostScript operators.</dd> 
<dt><b>-r</b><i> number</i></dt> 
<dd>Set the resolution in DPI when pdftops rasterizes images with transparencies or, for Level 1 PostScript, when pdftops rasterizes images with color masks. By default, pdftops rasterizes images to 300 DPI.</dd> 
<dt><b>-noembt1</b></dt> 
<dd>By default, any Type 1 fonts which are embedded in the PDF file are copied into the PostScript file. This option causes pdftops to substitute base fonts instead. Embedded fonts make PostScript files larger, but may be necessary for readable output.</dd> 
<dt><b>-noembtt</b></dt> 
<dd>By default, any TrueType fonts which are embedded in the PDF file are copied into the PostScript file. This option causes pdftops to substitute base fonts instead. Embedded fonts make PostScript files larger, but may be necessary for readable output. Also, some PostScript interpreters do not have TrueType rasterizers.</dd> 
<dt><b>-noembcidps</b></dt> 
<dd>By default, any CID PostScript fonts which are embedded in the PDF file are copied into the PostScript file. This option disables that embedding. No attempt is made to substitute for non-embedded CID PostScript fonts.</dd> 
<dt><b>-noembcidtt</b></dt> 
<dd>By default, any CID TrueType fonts which are embedded in the PDF file are copied into the PostScript file. This option disables that embedding. No attempt is made to substitute for non-embedded CID TrueType fonts.</dd> 
<dt><b>-passfonts</b></dt> 
<dd>By default, references to non-embedded 8-bit fonts in the PDF file are substituted with the closest &quot;Helvetica&quot;, &quot;Times-Roman&quot;, or &quot;Courier&quot; font. This option passes references to non-embedded fonts through to the PostScript file.</dd> 
<dt><b>-aaRaster</b><i> yes | no</i></dt> 
<dd>Enable or disable raster anti-aliasing. This defaults to &quot;no&quot;. pdftops may need to rasterize transparencies and pattern image masks in the PDF. If the PostScript will be printed, leave -aaRaster disabled and set -r to the resolution of the printer. If the PostScript will be viewed, enabling -aaRaster may make rasterized text easier to read.</dd> 
<dt><b>-rasterize</b><i> always | never | whenneeded</i></dt> 
<dd>By default, pdftops rasterizes pages as needed, for example, if they contain transparencies. To force rasterization, set -rasterize to &quot;always&quot;. Use this to eliminate fonts. To prevent rasterization, set -rasterize to &quot;never&quot;. This may produce files that display incorrectly.</dd> 
<dt><b>-processcolorformat</b><i> MONO8 | CMYK8 | RGB8</i></dt> 
<dd>Sets the process color format as it is used during rasterization and transparency reduction. The default depends on the other settings: For -level1 the default is MONO8, for -level{1,2,3}sep or -overprint the default is CMYK8, and in all other cases RGB8 is the default. If -processcolorprofile is given then -processcolorformat is inferred from the specified ICC profile.</dd> 
<dt><b>-processcolorprofile</b><i> filename</i></dt> 
<dd>Sets the ICC profile that is assumed during rasterization and transparency reduction.</dd> 
<dt><b>-defaultgrayprofile</b><i> defaultgrayprofilefile</i></dt> 
<dd>If poppler is compiled with colour management support, this option sets the DefaultGray color space to the ICC profile stored in defaultgrayprofilefile.</dd> 
<dt><b>-defaultrgbprofile</b><i> defaultrgbprofilefile</i></dt> 
<dd>If poppler is compiled with colour management support, this option sets the DefaultRGB color space to the ICC profile stored in defaultrgbprofilefile.</dd> 
<dt><b>-defaultcmykprofile</b><i> defaultcmykprofilefile</i></dt> 
<dd>If poppler is compiled with colour management support, this option sets the DefaultCMYK color space to the ICC profile stored in defaultcmykprofilefile.</dd> 
<dt><b>-optimizecolorspace</b></dt> 
<dd>By default, bitmap images in the PDF pass through to the output PostScript in their original color space, which produces predictable results. This option converts RGB and CMYK images into Gray images if every pixel of the image has equal components. This can fix problems when doing color separations of PDFs that contain embedded black and white images encoded as RGB.</dd> 
<dt><b>-preload</b></dt> 
<dd>preload images and forms</dd> 
<dt><b>-paper</b><i> size</i></dt> 
<dd>Set the paper size to one of &quot;letter&quot;, &quot;legal&quot;, &quot;A4&quot;, or &quot;A3&quot;. This can also be set to &quot;match&quot;, which will set the paper size of each page to match the size specified in the PDF file. If none the -paper, -paperw, or -paperh options are specified the default is to match the paper size.</dd> 
<dt><b>-paperw</b><i> size</i></dt> 
<dd>Set the paper width, in points.</dd> 
<dt><b>-paperh</b><i> size</i></dt> 
<dd>Set the paper height, in points.</dd> 
<dt><b>-origpagesizes</b></dt> 
<dd>This option is the same as &quot;-paper match&quot;.</dd> 
<dt><b>-nocrop</b></dt> 
<dd>By default, output is cropped to the CropBox specified in the PDF file. This option disables cropping.</dd> 
<dt><b>-expand</b></dt> 
<dd>Expand PDF pages smaller than the paper to fill the paper. By default, these pages are not scaled.</dd> 
<dt><b>-noshrink</b></dt> 
<dd>Don't scale PDF pages which are larger than the paper. By default, pages larger than the paper are shrunk to fit.</dd> 
<dt><b>-nocenter</b></dt> 
<dd>By default, PDF pages smaller than the paper (after any scaling) are centered on the paper. This option causes them to be aligned to the lower-left corner of the paper instead.</dd> 
<dt><b>-duplex</b></dt> 
<dd>Set the Duplex pagedevice entry in the PostScript file. This tells duplex-capable printers to enable duplexing.</dd> 
<dt><b>-opw</b><i> password</i></dt> 
<dd>Specify the owner password for the PDF file. Providing this will bypass all security restrictions.</dd> 
<dt><b>-upw</b><i> password</i></dt> 
<dd>Specify the user password for the PDF file.</dd> 
<dt><b>-overprint</b></dt> 
<dd>Enable overprint emulation during rasterization. For -processcolorformat being CMYK8 and the language level being higher than 2, this option is set to true by default. Note: This option requires -processcolorformat to be CMYK8.</dd> 
<dt><b>-q</b></dt> 
<dd>Don't print any messages or errors.</dd> 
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
</dl> <h2>AUTHOR</h2>
<p>The pdftops software and documentation are copyright 1996-2011 Glyph &amp; Cog, LLC.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfimages/">pdfimages</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1) <b><a href="/docs/linux/man/1-pdfseparate/">pdfseparate</a></b>(1), <b><a href="/docs/linux/man/1-pdfsig/">pdfsig</a></b>(1), <b><a href="/docs/linux/man/1-pdfunite/">pdfunite</a></b>(1)</p>
