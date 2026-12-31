---

title: "ddjvu(1)"
name: "ddjvu"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddjvu/"
description: "ddjvu – Command line DjVu decoder."
---

<p>ddjvu – Command line DjVu decoder.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ddjvu -format=fmt [options] [djvufile] [outputfile]</code></pre><h2>DESCRIPTION</h2>
<p>Decode the DjVu file <i>djvufile</i>, produces the image file <i>outputfile</i>.</p>
<p>The DjVu data is read from the standard input when argument <i>djvufile</i> is not specified or when it is equal to a single dash. Similarly, the output data is written to the standard output when argument <i>outputfile</i> is not specified or equal to a single dash. However a valid output file name is always required when producing a TIFF or PDF file.</p>
 <h2>MAIN OPTIONS</h2>
<dl> 
<dt><b>-format=</b><i>fmt</i></dt> 
<dd>Specify the output file formats. The recognized file formats are <b>pbm</b>, <b>pgm</b>, <b>ppm</b>, <b>pnm</b>, <b>rle</b>, <b>tiff</b>, and <b>pdf</b>.</dd>
</dl> <ul> <li>Formats <b>pbm</b>, <b>pgm</b>, and <b>ppm</b> respectively produce a Portable Bitmap (PBM), Portable Graymap (PGM), or Portable Pixmap (PPM) file. Format <b>pnm</b> produces a PBM, PGM, or PPM output file according to the color content of the output image.</li> <li>Format <b>rle</b> produces a compact run length encoded bitonal file that is understood by the DjVuLibre commands <b>cjb2</b> and <b>csepdjvu</b>.</li> <li>Format <b>tiff</b> produces a Tagged Image Format (TIFF) file using lossless compression. Enabling lossy JPEG compression (see option <b>-quality</b> below) often produces much smaller files. Commands <b><a href="/docs/linux/man/1-tiffcp/">tiffcp</a></b>(1) and <b><a href="/docs/linux/man/1-tiffsplit/">tiffsplit</a></b>(1) are useful for manipulating the resulting TIFF files.</li> <li>Format <b>pdf</b> produces a Portable Document Format (PDF) file. Each page in the resulting file is represented by an image at the specified resolution, using lossless compression. Enabling lossy JPEG compression (see option <b>-quality</b> below) often produces much smaller files. An alternate way to produce PDF file consists in first using <b><a href="/docs/linux/man/1-djvups/">djvups</a></b>(1) and convert the resulting PostScript file to PDF. Which method gives better results depends on the contents of the DJVU file and on the capabilities of the PS to PDF converter.</li>
</ul> <dl> 
<dt><b> </b></dt> 
<dd>When option <b>-format</b> is not specified, the extension of argument <i>outputfile</i> has no influence on the default output format. Instead the program behavior is modified to ensure backward compatibility with previous versions of <b>ddjvu</b>. We recommend to always specify the output format using this option.</dd> 
<dt><b>-page=</b><i>pagespec</i></dt> 
<dd>Specify which pages should be decoded. When this option is not specified, all pages of the documents are decoded and concatenated into the output file. The page specification <i>pagespec</i> contains one or more comma-separated page ranges. A page range is either a page number, or two page numbers separated by a dash. For instance, specification <b>1-10</b> outputs pages 1 to 10, and specification <b>1,3,99999-4</b> outputs pages 1 and 3, followed by all the document pages in reverse order up to page 4.</dd> 
<dt><b>-eachpage</b></dt> 
<dd>When this option is specified, program <b>ddjvu</b> generates one separate file per page named by replacing the <b>%d</b> specification in <i>outputfilename</i> by the page number in a manner simular to the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) function.</dd> 
<dt><b>-mode=</b><i>mod</i></dt> 
<dd>Selects which layers of the DjVu image should be rendered. Valid rendering modes are <b>color</b>, <b>black</b>, <b>mask</b>, <b>foreground</b>, and <b>background</b>.</dd>
</dl> <ul> <li>Rendering mode <b>color</b> is the default mode. When the DjVu file is bitonal, bitonal or gray-level output is produced depending on the subsampling factor. Otherwise a color image is produced.</li> <li>Rendering mode <b>black</b> is useful to extract a meaningful black and white image. bitonal or gray-level output is produced depending on the subsampling factor.</li> <li>Rendering modes <b>mask</b>, <b>foreground</b>, and <b>background</b> select specific layers of a DjVu image. These modes can fail if the DjVu image does not contain the selected layer.</li>
</ul> <dl> 
<dt><b>-skip</b></dt> 
<dd>Instead of aborting when encountering a corrupted page, this option causes <b>ddjvu</b> to simply skip the corrupted page and continue with the next. This is useful for processing certain damaged files.  </dd>
</dl> <h2>RESOLUTION OPTIONS</h2>
<p>The following options control the resolution of the output image. The default resolution is the native resolution of the DjVu file, equivalent to selecting <b>-1</b>.</p>
<dl> 
<dt><b>-</b><i>n</i></dt> 
<dd>Specify an integer sub-sampling factor. The dimensions of the full output image will be <i>n</i> times smaller than the DjVu image size. The legal values for argument <i>n</i> range from 1 to 12. Option <b>-1</b>, for instance, produces an output image whose resolution is equal to the resolution of the input DjVu image file.</dd> 
<dt><b>-subsample=</b><i>n</i></dt> 
<dd>This is equivalent to option <i>-n</i>.</dd> 
<dt><b>-scale=</b><i>mag</i></dt> 
<dd>Specify a magnification factor relative to the resolution stored in the DjVu image. Specifying magnification of 100 produces an image suitable for displaying on a 100 dpi device such as a computer screen. The magnification factor <i>mag</i> can also be interpreted as the resolution of the output image expressed in dot per inch.</dd> 
<dt><b>-size=</b><i>w</i><b>x</b><i>h</i></dt> 
<dd>Specify the size of the full output image. Rendering the full DjVu image would create an output image whose width and height would not exceed <i>w</i> and <i>h</i>. To change the aspect ratio, you must also use option <b>-aspect=no</b>.</dd> 
<dt><b>-aspect=</b><i>yesno</i></dt> 
<dd>This option indicates whether the image aspect ratio should be preserved. The defaults is to preserve the aspect ration. This option permits changes in the aspect ratio when used in combination with option <b>-size</b>.  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-verbose</b></dt> 
<dd>Display informational messages describing the structure of the DjVu image and the format of the output file.</dd> 
<dt><b>-segment=</b><i>w</i><b>x</b><i>h</i><b>+</b><i>x</i><b>+</b><i>y</i></dt> 
<dd>Specify an image segment to render. Program <b>ddjvu</b> conceptually renders the full page using the specified resolution, and then extracts a sub-image of width <i>w</i> and height <i>h</i>, starting at position <i></i>(<i>x</i>,<i>y</i>) relative to the bottom left corner of the page. Both operations of course happen simultaneously. Rendering a small sub-image is much faster than rendering the complete image. The output file will always have size <i>w</i>x<i>h</i> when this option is specified.</dd> 
<dt><b>-quality=</b><i>factor</i></dt> 
<dd>Enables lossy JPEG compression for TIFF and PDF files. This option only affects images that cannot be encoded using the preferred TIFF/G4 compression. Argument <i>factor</i> is a quantization factor ranging from 25 to 150. See command <b><a href="/docs/linux/man/1-cjpeg/">cjpeg</a></b>(1) for more information on JPEG quantization factors. Value 80 is a good starting point.</dd> 
<dt><b>-quality=uncompressed</b></dt> 
<dd>Completely disables compression in TIFF and PDF files. Although the resulting files are often huge, this is sometimes useful for maximal compatibility with hastily written software.</dd> 
<dt><b>-quality=deflate</b></dt> 
<dd>Enables DEFLATE compression for TIFF files. Images that cannot be encoded using the preferred TIFF/G4 compression will be encoded with DEFLATE compression if available. Otherwise the more portable PACKBITS compression is used. Specifying this option is not necessary for PDF files because this is the default behavior.  </dd>
</dl> <h2>DEPRECATED OPTIONS</h2>
<p>Various options have been maintained to ensure backward compatibility with previous versions of <b>ddjvu.</b> When option <b>-format</b> is not specified, the program only decodes the first page of the document and the default resolution becomes <b>-scale=100</b>. Options <b>-size</b>, <b>-scale</b>, <b>-segment</b>, and <b>-page</b> accept an argument separated by a space. Options <b>-foreground</b>, <b>-background</b>, and <b>-black</b> are shorthands for the <b>-mode=</b><i>mod</i> option. Please do not rely on these features.</p>

 <h2>EXAMPLES</h2>
<p>Command</p>
<dl> 
 
<dd><b>ddjvu -format=tiff </b><i>myfile.djvu</i><b> </b><i>myfile.tif</i></dd>
</dl>
<p>decodes all pages and produces a multipage TIFF file.</p>
<p>Command</p>
<dl> 
 
<dd><b>ddjvu -format=ppm -page=1-10 -eachpage -size=100x100 </b><i>myfile.djvu</i><b> thumb%03d.ppm</b></dd>
</dl>
<p>produces 100x100 thumbnails for the first ten page of a document and outputs them as PPM files named <b>thumb001.ppm</b> to <b>thumb010.ppm</b>.</p>
 <h2>CREDITS</h2>
<p>The new version of this program was written by Léon Bottou &lt;leonb@users.sourceforge.net&gt;.</p>
<p>This program includes code derived from program <b>tiff2pdf</b>, written by Ross Finlayson and released under a BSD license.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-djvu/">djvu</a></b>(1), <b><a href="/docs/linux/man/1-djview/">djview</a></b>(1), <b><a href="/docs/linux/man/5-pnm/">pnm</a></b>(5), <b><a href="/docs/linux/man/5-pbm/">pbm</a></b>(5), <b><a href="/docs/linux/man/5-pgm/">pgm</a></b>(5), <b><a href="/docs/linux/man/5-ppm/">ppm</a></b>(5), <b><a href="/docs/linux/man/1-cjpeg/">cjpeg</a></b>(1), <b><a href="/docs/linux/man/1-tiffsplit/">tiffsplit</a></b>(1), <b><a href="/docs/linux/man/1-tiffcp/">tiffcp</a></b>(1), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)</p>
