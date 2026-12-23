---

title: "pdfimages(1)"
name: "pdfimages"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdfimages/"
description: "pdfimages – Portable Document Format (PDF) image extractor (version 3.03)"
---

<p>pdfimages – Portable Document Format (PDF) image extractor (version 3.03)</p> <h2>SYNOPSIS</h2>
<pre><code>pdfimages [options] PDF-file image-root</code></pre><h2>DESCRIPTION</h2>
<p><b>Pdfimages</b> saves images from a Portable Document Format (PDF) file as Portable Pixmap (PPM), Portable Bitmap (PBM), Portable Network Graphics (PNG), Tagged Image File Format (TIFF), JPEG, JPEG2000, or JBIG2 files.</p>
<p>Pdfimages reads the PDF file <i>PDF-file</i>, scans one or more pages, and writes one file for each image, <i>image-root</i>-<i>nnn</i>.<i>xxx</i>, where <i>nnn</i> is the image number and <i>xxx</i> is the image type (.ppm, .pbm, .png, .tif, .jpg, jp2, jb2e, or jb2g). If <i>PDF-file</i> is ´-', it reads the PDF file from stdin.</p>
<p>The default output format is PBM (for monochrome images) or PPM for non-monochrome. The -png or -tiff options change to default output to PNG or TIFF respectively. If both -png and -tiff are specified, CMYK images will be written as TIFF and all other images will be written as PNG. In addition the -j, -jp2, and -jbig2 options will cause JPEG, JPEG2000, and JBIG2, respectively, images in the PDF file to be written in their native format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> number</i></dt> 
<dd>Specifies the first page to scan.</dd> 
<dt><b>-l</b><i> number</i></dt> 
<dd>Specifies the last page to scan.</dd> 
<dt><b>-png</b></dt> 
<dd>Change the default output format to PNG.</dd> 
<dt><b>-tiff</b></dt> 
<dd>Change the default output format to TIFF.</dd> 
<dt><b>-j</b></dt> 
<dd>Write images in JPEG format as JPEG files instead of the default format. The JPEG file is identical to the JPEG data stored in the PDF.</dd> 
<dt><b>-jp2</b></dt> 
<dd>Write images in JPEG2000 format as JP2 files instead of the default format. The JP2 file is identical to the JPEG2000 data stored in the PDF.</dd> 
<dt><b>-jbig2</b></dt> 
<dd>Write images in JBIG2 format as JBIG2 files instead of the default format. JBIG2 data in PDF is of the embedded type. The embedded type of JBIG2 has an optional separate file containing global data. The embedded data is written with the extension .jb2e and the global data (if available) will be written to the same image number with the extension .jb2g. The content of both these files is identical to the JBIG2 data in the PDF.</dd> 
<dt><b>-ccitt</b></dt> 
<dd>Write images in CCITT format as CCITT files instead of the default format. The CCITT file is identical to the CCITT data stored in the PDF. PDF files contain additional parameters specifying how to decode the CCITT data. These parameters are translated to fax2tiff input options and written to a .params file with the same image number. The parameters are:</dd>
</dl> <dl> 
<dt><b>-1</b></dt> 
<dd>1D Group 3 encoding</dd> 
<dt><b>-2</b></dt> 
<dd>2D Group 3 encoding</dd> 
<dt><b>-4</b></dt> 
<dd>Group 4 encoding</dd> 
<dt><b>-A</b></dt> 
<dd>Beginning of line is aligned on a byte boundary</dd> 
<dt><b>-P</b></dt> 
<dd>Beginning of line is not aligned on a byte boundary</dd> 
<dt><b>-X n</b></dt> 
<dd>The image width in pixels</dd> 
<dt><b>-W</b></dt> 
<dd>Encoding uses 1 for black and 0 for white</dd> 
<dt><b>-B</b></dt> 
<dd>Encoding uses 0 for black and 1 for white</dd> 
<dt><b>-M</b></dt> 
<dd>Input data fills from most significant bit to least significant bit.</dd>
</dl> <dl> 
<dt><b>-all</b></dt> 
<dd>Write JPEG, JPEG2000, JBIG2, and CCITT images in their native format. CMYK files are written as TIFF files. All other images are written as PNG files. This is equivalent to specifying the options -png -tiff -j -jp2 -jbig2 -ccitt.</dd> 
<dt><b>-list</b></dt> 
<dd>Instead of writing the images, list the images along with various information for each image. Do not specify an <i>image-root</i> with this option.</dd>
<dd>The following information is listed for each image:</dd></dl> <dl> 
<dt><b>page</b></dt> 
<dd>the page number containing the image</dd> 
<dt><b>num</b></dt> 
<dd>the image number</dd> 
<dt><b>type</b></dt> 
<dd>the image type:</dd>
</dl>

<p>image - an opaque image</p>
<p>mask - a monochrome mask image</p>
<p>smask - a soft-mask image</p>
<p>stencil - a monochrome mask image used for painting a color or pattern</p>
<p>Note: Tranparency in images is represented in PDF using a separate image for the image and the mask/smask. The mask/smask used as part of a transparent image always immediately follows the image in the image list.</p>
<dl> 
<dt><b>width</b></dt> 
<dd>image width (in pixels)</dd> 
<dt><b>height</b></dt> 
<dd>image height (in pixels)</dd>
</dl>
<p>Note: the image width/height is the size of the embedded image, not the size the image will be rendered at.</p>
<dl> 
<dt><b>color</b></dt> 
<dd>image color space:</dd>
</dl>

<p>gray - Gray</p>
<p>rgb - RGB</p>
<p>cmyk - CMYK</p>
<p>lab - L*a*b</p>
<p>icc - ICC Based</p>
<p>index - Indexed Color</p>
<p>sep - Separation</p>
<p>devn - DeviceN</p>
<dl> 
<dt><b>comp</b></dt> 
<dd>number of color components</dd> 
<dt><b>bpc</b></dt> 
<dd>bits per component</dd> 
<dt><b>enc</b></dt> 
<dd>encoding:</dd>
</dl>

<p>image - raster image (may be Flate or LZW compressed but does not use an image encoding)</p>
<p>jpeg - Joint Photographic Experts Group</p>
<p>jp2 - JPEG2000</p>
<p>jbig2 - Joint Bi-Level Image Experts Group</p>
<p>ccitt - CCITT Group 3 or Group 4 Fax</p>
<dl> 
<dt><b>interp</b></dt> 
<dd>&quot;yes&quot; if the interpolation is to be performed when scaling up the image</dd> 
<dt><b>object ID</b></dt> 
<dd>the image dictionary object ID (number and generation)</dd> 
<dt><b>x-ppi</b></dt> 
<dd>The horizontal resolution of the image (in pixels per inch) when rendered on the pdf page.</dd> 
<dt><b>y-ppi</b></dt> 
<dd>The vertical resolution of the image (in pixels per inch) when rendered on the pdf page.</dd> 
<dt><b>size</b></dt> 
<dd>The size of the embedded image in the pdf file. The following suffixes are used: 'B' bytes, 'K' kilobytes, 'M' megabytes, and 'G' gigabytes.</dd> 
<dt><b>ratio</b></dt> 
<dd>The compression ratio of the embedded image.</dd>
</dl> <dl> 
<dt><b>-opw</b><i> password</i></dt> 
<dd>Specify the owner password for the PDF file. Providing this will bypass all security restrictions.</dd> 
<dt><b>-upw</b><i> password</i></dt> 
<dd>Specify the user password for the PDF file.</dd> 
<dt><b>-p</b></dt> 
<dd>Include page numbers in output file names.</dd> 
<dt><b>-print-filenames</b></dt> 
<dd>Print image filenames to stdout.</dd> 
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
<p>The pdfimages software and documentation are copyright 1998-2011 Glyph &amp; Cog, LLC.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pdfdetach/">pdfdetach</a></b>(1), <b><a href="/docs/linux/man/1-pdffonts/">pdffonts</a></b>(1), <b><a href="/docs/linux/man/1-pdfinfo/">pdfinfo</a></b>(1), <b><a href="/docs/linux/man/1-pdftocairo/">pdftocairo</a></b>(1), <b><a href="/docs/linux/man/1-pdftohtml/">pdftohtml</a></b>(1), <b><a href="/docs/linux/man/1-pdftoppm/">pdftoppm</a></b>(1), <b><a href="/docs/linux/man/1-pdftops/">pdftops</a></b>(1), <b><a href="/docs/linux/man/1-pdftotext/">pdftotext</a></b>(1) <b><a href="/docs/linux/man/1-pdfseparate/">pdfseparate</a></b>(1), <b><a href="/docs/linux/man/1-pdfsig/">pdfsig</a></b>(1), <b><a href="/docs/linux/man/1-pdfunite/">pdfunite</a></b>(1)</p>
