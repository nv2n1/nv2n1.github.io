---

title: "tiff2pdf(1)"
name: "tiff2pdf"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tiff2pdf/"
description: "tiff2pdf – convert a TIFF image to a PDF document"
---

<p>tiff2pdf – convert a TIFF image to a PDF document</p> <h2>SYNOPSIS</h2>
<pre><code>tiff2pdf [ options ] input.tiff</code></pre><h2>DESCRIPTION</h2>
<p><b>tiff2pdf</b> opens a TIFF image and writes a PDF document to standard output.</p>
<p>The program converts one TIFF file to one PDF file, including multiple page TIFF files, tiled TIFF files, black and white. grayscale, and color TIFF files that contain data of TIFF photometric interpretations of bilevel, grayscale, RGB, YCbCr, CMYK separation, and ICC L*a*b* as supported by <b>libtiff</b> and PDF.</p>
<p>If you have multiple TIFF files to convert into one PDF file then use <b>tiffcp</b> or other program to concatenate the files into a multiple page TIFF file. If the input TIFF file is of huge dimensions (greater than 10000 pixels height or width) convert the input image to a tiled TIFF if it is not already.</p>
<p>The standard output is standard output. Set the output file name with the <b>-o</b> option.</p>
<p>All black and white files are compressed into a single strip CCITT G4 Fax compressed PDF, unless tiled, where tiled black and white images are compressed into tiled CCITT G4 Fax compressed PDF, <b>libtiff</b> CCITT support is assumed.</p>
<p>Color and grayscale data can be compressed using either JPEG compression, ITU-T T.81, or Zip/Deflate LZ77 compression. Set the compression type using the <b>-j</b> or <b>-z</b> options. JPEG compression support requires that <b>libtiff</b> be configured with JPEG support, and Zip/Deflate compression support requires that <b>libtiff</b> be configured with Zip support. Use only one or the other of <b>-j</b> and <b>-z</b>.</p>
<p>If the input TIFF contains single strip CCITT G4 Fax compressed information, then that is written to the PDF file without transcoding, unless the options of no compression and no passthrough are set, <b>-d</b> and <b>-n</b>.</p>
<p>If the input TIFF contains JPEG or single strip Zip/Deflate compressed information, and they are configured, then that is written to the PDF file without transcoding, unless the options of no compression and no passthrough are set.</p>
<p>The default page size upon which the TIFF image is placed is determined by the resolution and extent of the image data. Default values for the TIFF image resolution can be set using the <b>-x</b> and <b>-y</b> options. The page size can be set using the <b>-p</b> option for paper size, or <b>-w</b> and <b>-l</b> for paper width and length, then each page of the TIFF image is centered on its page. The distance unit for default resolution and page width and length can be set by the <b>-u</b> option, the default unit is inch.</p>
<p>Various items of the output document information can be set with the <b>-e</b>, <b>-c</b>, <b>-a</b>, <b>-t</b>, <b>-s</b>, and <b>-k</b> options. Setting the argument of the option to <b>&quot;&quot;</b> for these tags causes the relevant document information field to be not written. Some of the document information values otherwise get their information from the input TIFF image, the software, author, document name, and image description.</p>
<p>The Portable Document Format (PDF) specification is copyrighted by Adobe Systems, Incorporated.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-o output-file</b></dt> 
<dd>Set the output to go to file <i>output-file</i></dd>
</dl><dl> 
<dt><b>-j</b></dt> 
<dd>Compress with JPEG (requires <b>libjpeg</b> configured with <b>libtiff</b>).</dd>
</dl><dl> 
<dt><b>-z</b></dt> 
<dd>Compress with Zip/Deflate (requires :program`zlib` configured with <b>libtiff</b>).</dd>
</dl><dl> 
<dt><b>-q quality</b></dt> 
<dd>Set the compression quality, 1-100 for JPEG.</dd>
</dl><dl> 
<dt><b>-n</b></dt> 
<dd>Do not allow data to be converted without uncompressing, no compressed data passthrough.</dd>
</dl><dl> 
<dt><b>-b</b></dt> 
<dd>Set PDF <b>Interpolate</b> user preference.</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>Do not compress (decompress) - except monochrome to CCITT Group 4.</dd>
</dl><dl> 
<dt><b>-i</b></dt> 
<dd>Invert colors.</dd>
</dl><dl> 
<dt><b>-p paper-size</b></dt> 
<dd>Set paper size, e.g., <b>letter</b>, <b>legal</b>, <b>A4</b>.</dd>
</dl><dl> 
<dt><b>-F</b></dt> 
<dd>Cause the tiff to fill the PDF page.</dd>
</dl><dl> 
<dt><b>-u [ i | m ]</b></dt> 
<dd>Set distance unit, <b>i</b> for inch, <b>m</b> for centimeter.</dd>
</dl><dl> 
<dt><b>-w width</b></dt> 
<dd>Set width in units.</dd>
</dl><dl> 
<dt><b>-l length</b></dt> 
<dd>Set length in units.</dd>
</dl><dl> 
<dt><b>-x xres</b></dt> 
<dd>Set x/width resolution default.</dd>
</dl><dl> 
<dt><b>-y yres</b></dt> 
<dd>Set y/length resolution default.</dd>
</dl><dl> 
<dt><b>-r [ d | o ]</b></dt> 
<dd>Set <b>d</b> for resolution default for images without resolution, <b>o</b> for resolution override for all images.</dd>
</dl><dl> 
<dt><b>-f</b></dt> 
<dd>Set PDF <b>Fit Window</b> user preference.</dd>
</dl><dl> 
<dt><b>-e YYYYMMDDHHMMSS</b></dt> 
<dd>Set document information date, overrides image or current date/time default, <b>YYYYMMDDHHMMSS</b>.</dd>
</dl><dl> 
<dt><b>-c creator</b></dt> 
<dd>Set document information creator, overrides image software default.</dd>
</dl><dl> 
<dt><b>-a author</b></dt> 
<dd>Set document information author, overrides image artist default.</dd>
</dl><dl> 
<dt><b>-t title</b></dt> 
<dd>Set document information title, overrides image document name default.</dd>
</dl><dl> 
<dt><b>-s subject</b></dt> 
<dd>Set document information subject, overrides image image description default.</dd>
</dl><dl> 
<dt><b>-k keywords</b></dt> 
<dd>Set document information keywords.</dd>
</dl><dl> 
<dt><b>-m size</b></dt> 
<dd>Set memory allocation limit (in MiB). Default is 256MiB. Set to 0 to disable the limit.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>List usage reminder to stderr and exit.</dd>
</dl><h2>EXAMPLES</h2>
<p>The following example would generate the file output.pdf from input.tiff:</p> 
<pre>tiff2pdf -o output.pdf input.tiff
</pre>
<p>The following example would generate PDF output from input.tiff and write it to standard output:</p> 
<pre>tiff2pdf input.tiff
</pre>
<p>The following example would generate the file output.pdf from input.tiff, putting the image pages on a letter sized page, compressing the output with JPEG, with JPEG quality 75, setting the title to <b>Document</b>, and setting the <b>Fit Window</b> option:</p> 
<pre>tiff2pdf -p letter -j -q 75 -t &quot;Document&quot; -f -o output.pdf input.tiff
</pre>
<h2>SEE ALSO</h2>
<p>tiffcp (1), tiff2ps (1), libtiff (3tiff),</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
