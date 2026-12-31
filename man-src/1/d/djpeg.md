---

title: "djpeg(1)"
name: "djpeg"
section: "1"
letter: "d"
url: "/docs/linux/man/1-djpeg/"
description: "djpeg – decompress a JPEG file to an image file"
---

<p>djpeg – decompress a JPEG file to an image file</p> <h2>SYNOPSIS</h2>
<pre><code>djpeg [ options ] [ filename ]</code></pre><h2>DESCRIPTION</h2>
<p><b>djpeg</b> decompresses the named JPEG file, or the standard input if no file is named, and produces an image file on the standard output. PBMPLUS (PPM/PGM), BMP, GIF, or Targa output format can be selected.</p> <h2>OPTIONS</h2>
<p>All switch names may be abbreviated; for example, <b>-grayscale</b> may be written <b>-gray</b> or <b>-gr</b>. Most of the &quot;basic&quot; switches can be abbreviated to as little as one letter. Upper and lower case are equivalent (thus <b>-BMP</b> is the same as <b>-bmp</b>). British spellings are also accepted (e.g. <b>-greyscale</b>), though for brevity these are not mentioned below.</p>
<p>The basic switches are:</p>
<dl> 
<dt><b>-colors</b><i> N</i></dt> 
<dd>Reduce image to at most N colors [legacy feature]. This reduces the number of colors used in the output image so that it can be stored in a colormapped file format. This feature cannot be used when decompressing lossless JPEG images.</dd> 
<dt><b>-quantize</b><i> N</i></dt> 
<dd>Same as <b>-colors</b>. <b>-colors</b> is the recommended name. <b>-quantize</b> is provided only for backward compatibility.</dd> 
<dt><b>-fast</b></dt> 
<dd>Select recommended processing options for low-quality output [legacy feature]. (The default options are chosen for highest-quality output.) Currently, this is equivalent to <b>-dct fast -nosmooth -onepass -dither ordered</b>. On modern CPUs, these settings have little or no performance benefit and are retained solely for backward compatibility.</dd> 
<dt><b>-grayscale</b></dt> 
<dd>Force grayscale output even if JPEG file is full-color. This feature cannot be used when decompressing full-color lossless JPEG images.</dd> 
<dt><b>-rgb</b></dt> 
<dd>Force RGB output even if JPEG file is grayscale. This feature cannot be used when decompressing grayscale lossless JPEG images.</dd> 
<dt><b>-scale</b><i> M/N</i></dt> 
<dd>Scale the output image by a factor M/N. Currently the scale factor must be M/8, where M is an integer between 1 and 16 inclusive, or any reduced fraction thereof (such as 1/2, 3/4, etc.) Scaling is handy if the image is larger than your screen. This feature cannot be used when decompressing lossless JPEG images.</dd> 
<dt><b>-bmp</b></dt> 
<dd>Select BMP output format (Windows flavor). 8-bit colormapped format is emitted if <b>-colors</b> or <b>-grayscale</b> is specified, or if the JPEG file is grayscale; otherwise, 24-bit full-color format is emitted. This format can only be used when decompressing 8-bit-per-sample JPEG images.</dd> 
<dt><b>-gif</b></dt> 
<dd>Select GIF output format (LZW-compressed) [legacy feature]. Since GIF does not support more than 256 colors, <b>-colors 256</b> is assumed (unless you specify a smaller number of colors). If you specify <b>-fast,</b> the default number of colors is 216. This format can only be used when decompressing 8-bit-per-sample or 12-bit-per-sample lossy JPEG images.</dd> 
<dt><b>-gif0</b></dt> 
<dd>Select GIF output format (uncompressed) [legacy feature]. Since GIF does not support more than 256 colors, <b>-colors 256</b> is assumed (unless you specify a smaller number of colors). If you specify <b>-fast,</b> the default number of colors is 216. This format can only be used when decompressing 8-bit-per-sample or 12-bit-per-sample lossy JPEG images.</dd> 
<dt><b>-os2</b></dt> 
<dd>Select BMP output format (OS/2 1.x flavor) [legacy feature]. 8-bit colormapped format is emitted if <b>-colors</b> or <b>-grayscale</b> is specified, or if the JPEG file is grayscale; otherwise, 24-bit full-color format is emitted. This format can only be used when decompressing 8-bit-per-sample JPEG images.</dd> 
<dt><b>-pnm</b></dt> 
<dd>Select PBMPLUS (PPM/PGM) output format (this is the default format). PGM is emitted if the JPEG file is grayscale or if <b>-grayscale</b> is specified; otherwise PPM is emitted.</dd> 
<dt><b>-targa</b></dt> 
<dd>Select Targa output format [legacy feature]. Grayscale format is emitted if the JPEG file is grayscale or if <b>-grayscale</b> is specified; otherwise, colormapped format is emitted if <b>-colors</b> is specified; otherwise, 24-bit full-color format is emitted. This format can only be used when decompressing 8-bit-per-sample JPEG images.</dd>
</dl>
<p>Switches for advanced users:</p>
<dl> 
<dt><b>-dct int</b></dt> 
<dd>Use accurate integer DCT method (default).</dd> 
<dt><b>-dct fast</b></dt> 
<dd>Use less accurate integer DCT method [legacy feature]. When the Independent JPEG Group's software was first released in 1991, the decompression time for a 1-megapixel JPEG image on a mainstream PC was measured in minutes. Thus, the <b>fast</b> integer DCT algorithm provided noticeable performance benefits. On modern CPUs running libjpeg-turbo, however, the decompression time for a 1-megapixel JPEG image is measured in milliseconds, and thus the performance benefits of the <b>fast</b> algorithm are much less noticeable. On modern x86/x86-64 CPUs that support AVX2 instructions, the <b>fast</b> and <b>int</b> methods have similar performance. On other types of CPUs, the <b>fast</b> method is generally about 5-15% faster than the <b>int</b> method. <p>If the JPEG image was compressed using a quality level of 85 or below, then there should be little or no perceptible quality difference between the two algorithms. When decompressing images that were compressed using quality levels above 85, however, the difference between the <b>fast</b> and <b>int</b> methods becomes more pronounced. With images compressed using quality=97, for instance, the <b>fast</b> method incurs generally about a 4-6 dB loss in PSNR relative to the <b>int</b> method, but this can be larger for some images. If you can avoid it, do not use the <b>fast</b> method when decompressing images that were compressed using quality levels above 97. The algorithm often degenerates for such images and can actually produce a more lossy output image than if the JPEG image had been compressed using lower quality levels.</p> </dd> 
<dt><b>-dct float</b></dt> 
<dd>Use floating-point DCT method [legacy feature]. The <b>float</b> method does not produce significantly more accurate results than the <b>int</b> method, and it is much slower. The <b>float</b> method may also give different results on different machines due to varying roundoff behavior, whereas the integer methods should give the same results on all machines.</dd> 
<dt><b>-dither fs</b></dt> 
<dd>Use Floyd-Steinberg dithering when quantizing colors [legacy feature].</dd> 
<dt><b>-dither ordered</b></dt> 
<dd>Use ordered dithering when quantizing colors [legacy feature].</dd> 
<dt><b>-dither none</b></dt> 
<dd>Do not use dithering when quantizing colors [legacy feature]. By default, Floyd-Steinberg dithering is applied when quantizing colors. This is slower but usually produces the best results. Ordered dithering is a compromise between speed and quality. No dithering is faster but usually looks awful. Note that these switches have no effect unless color quantization is being done. Ordered dithering is only available in <b>-onepass</b> mode.</dd> 
<dt><b>-icc</b><i> file</i></dt> 
<dd>Extract ICC color management profile to the specified file.</dd> 
<dt><b>-map</b><i> file</i></dt> 
<dd>Quantize to the colors used in the specified image file [legacy feature]. This is useful for producing multiple files with identical color maps, or for forcing a predefined set of colors to be used. The <i>file</i> must be a GIF or PPM file. This option overrides <b>-colors</b> and <b>-onepass</b>.</dd> 
<dt><b>-nosmooth</b></dt> 
<dd>Use a faster, lower-quality upsampling routine.</dd> 
<dt><b>-onepass</b></dt> 
<dd>Use one-pass instead of two-pass color quantization [legacy feature]. The one-pass method needs less memory, but it produces a lower-quality image. <b>-onepass</b> is ignored unless you also specify <b>-colors</b> <i>N</i>. Also, the one-pass method is always used for grayscale output. (The two-pass method has no improvement in that case.)</dd> 
<dt><b>-maxmemory</b><i> N</i></dt> 
<dd>Set limit for amount of memory to use in processing large images. Value is in thousands of bytes, or millions of bytes if &quot;M&quot; is attached to the number. For example, <b>-max 4m</b> selects 4000000 bytes. If more space is needed, an error will occur.</dd> 
<dt><b>-maxscans</b><i> N</i></dt> 
<dd>Abort if the JPEG image contains more than <i>N</i> scans. This feature demonstrates a method by which applications can guard against denial-of-service attacks instigated by specially-crafted malformed JPEG images containing numerous scans with missing image data or image data consisting only of &quot;EOB runs&quot; (a feature of progressive JPEG images that allows potentially hundreds of thousands of adjoining zero-value pixels to be represented using only a few bytes.) Attempting to decompress such malformed JPEG images can cause excessive CPU activity, since the decompressor must fully process each scan (even if the scan is corrupt) before it can proceed to the next scan.</dd> 
<dt><b>-outfile</b><i> name</i></dt> 
<dd>Send output image to the named file, not to standard output.</dd> 
<dt><b>-memsrc</b></dt> 
<dd>Load input file into memory before decompressing. This feature was implemented mainly as a way of testing the in-memory source manager (jpeg_mem_src().)</dd> 
<dt><b>-report</b></dt> 
<dd>Report decompression progress.</dd> 
<dt><b>-skip</b><i> Y0,Y1</i></dt> 
<dd>Decompress all rows of the JPEG image except those between Y0 and Y1 (inclusive.) Note that if decompression scaling is being used, then Y0 and Y1 are relative to the scaled image dimensions.</dd> 
<dt><b>-crop</b><i> WxH+X+Y</i></dt> 
<dd>Decompress only a rectangular subregion of the image, starting at point X,Y with width W and height H. If necessary, X will be shifted left to the nearest iMCU boundary, and the width will be increased accordingly. Note that if decompression scaling is being used, then X, Y, W, and H are relative to the scaled image dimensions. Currently this option only works with the PBMPLUS (PPM/PGM), GIF, and Targa output formats.</dd> 
<dt><b>-strict</b></dt> 
<dd>Treat all warnings as fatal. This feature also demonstrates a method by which applications can guard against attacks instigated by specially-crafted malformed JPEG images. Enabling this option will cause the decompressor to abort if the JPEG image contains incomplete or corrupt image data.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Enable debug printout. More <b>-v</b>'s give more output. Also, version information is printed at startup.</dd> 
<dt><b>-debug</b></dt> 
<dd>Same as <b>-verbose</b>.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version information and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This example decompresses the JPEG file foo.jpg and saves the output in 8-bit BMP format in foo.bmp:</p>
<dl> 
 
<dd><b>djpeg -bmp</b> <i>foo.jpg</i> <b>&gt;</b> <i>foo.bmp</i></dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>JPEGMEM</b></dt> 
<dd>If this environment variable is set, its value is the default memory limit. The value is specified as described for the <b>-maxmemory</b> switch. <b>JPEGMEM</b> overrides the default value specified when the program was compiled, and itself is overridden by an explicit <b>-maxmemory</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cjpeg/">cjpeg</a></b>(1), <b><a href="/docs/linux/man/1-jpegtran/">jpegtran</a></b>(1), <b><a href="/docs/linux/man/1-rdjpgcom/">rdjpgcom</a></b>(1), <b><a href="/docs/linux/man/1-wrjpgcom/">wrjpgcom</a></b>(1) <br/> <b><a href="/docs/linux/man/5-ppm/">ppm</a></b>(5), <b><a href="/docs/linux/man/5-pgm/">pgm</a></b>(5) <br/> Wallace, Gregory K. &quot;The JPEG Still Picture Compression Standard&quot;, Communications of the ACM, April 1991 (vol. 34, no. 4), pp. 30-44.</p> <h2>AUTHOR</h2>
<p>Independent JPEG Group</p>
<p>This file was modified by The libjpeg-turbo Project to include only information relevant to libjpeg-turbo, to wordsmith certain sections, and to describe features not present in libjpeg.</p>
