---

title: "dwebp(1)"
name: "dwebp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dwebp/"
description: "dwebp – decompress a WebP file to an image file"
---

<p>dwebp – decompress a WebP file to an image file</p> <h2>SYNOPSIS</h2>
<pre><code>dwebp [options] input_file.webp</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>dwebp</b> command.</p>
<p><b>dwebp</b> decompresses WebP files into PNG, PAM, PPM or PGM images. Note: Animated WebP files are not supported.</p> <h2>OPTIONS</h2>
<p>The basic options are:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print usage summary.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the version number (as major.minor.revision) and exit.</dd> 
<dt><b>-o</b><i> string</i></dt> 
<dd>Specify the name of the output file (as PNG format by default). Using &quot;-&quot; as output name will direct output to 'stdout'.</dd> 
<dt><b>--</b><i> string</i></dt> 
<dd>Explicitly specify the input file. This option is useful if the input file starts with an '-' for instance. This option must appear <b>last</b>. Any other options afterward will be ignored. If the input file is &quot;-&quot;, the data will be read from <i>stdin</i> instead of a file.</dd> 
<dt><b>-bmp</b></dt> 
<dd>Change the output format to uncompressed BMP.</dd> 
<dt><b>-tiff</b></dt> 
<dd>Change the output format to uncompressed TIFF.</dd> 
<dt><b>-pam</b></dt> 
<dd>Change the output format to PAM (retains alpha).</dd> 
<dt><b>-ppm</b></dt> 
<dd>Change the output format to PPM (discards alpha).</dd> 
<dt><b>-pgm</b></dt> 
<dd>Change the output format to PGM. The output consists of luma/chroma samples instead of RGB, using the IMC4 layout. This option is mainly for verification and debugging purposes.</dd> 
<dt><b>-yuv</b></dt> 
<dd>Change the output format to raw YUV. The output consists of luma/chroma-U/chroma-V samples instead of RGB, saved sequentially as individual planes. This option is mainly for verification and debugging purposes.</dd> 
<dt><b>-nofancy</b></dt> 
<dd>Don't use the fancy upscaler for YUV420. This may lead to jaggy edges (especially the red ones), but should be faster.</dd> 
<dt><b>-nofilter</b></dt> 
<dd>Don't use the in-loop filtering process even if it is required by the bitstream. This may produce visible blocks on the non-compliant output, but it will make the decoding faster.</dd> 
<dt><b>-dither</b><i> strength</i></dt> 
<dd>Specify a dithering <b>strength</b> between 0 and 100. Dithering is a post-processing effect applied to chroma components in lossy compression. It helps by smoothing gradients and avoiding banding artifacts.</dd> 
<dt><b>-alpha_dither</b></dt> 
<dd>If the compressed file contains a transparency plane that was quantized during compression, this flag will allow dithering the reconstructed plane in order to generate smoother transparency gradients.</dd> 
<dt><b>-nodither</b></dt> 
<dd>Disable all dithering (default).</dd> 
<dt><b>-mt</b></dt> 
<dd>Use multi-threading for decoding, if possible.</dd> 
<dt><b>-crop</b><i> x_position y_position width height</i></dt> 
<dd>Crop the decoded picture to a rectangle with top-left corner at coordinates (<b>x_position</b>, <b>y_position</b>) and size <b>width</b> x <b>height</b>. This cropping area must be fully contained within the source rectangle. The top-left corner will be snapped to even coordinates if needed. This option is meant to reduce the memory needed for cropping large images. Note: the cropping is applied <i>before</i> any scaling.</dd> 
<dt><b>-flip</b></dt> 
<dd>Flip decoded image vertically (can be useful for OpenGL textures for instance).</dd> 
<dt><b>-resize</b>, <b>-scale</b><i> width height</i></dt> 
<dd>Rescale the decoded picture to dimension <b>width</b> x <b>height</b>. This option is mostly intended to reducing the memory needed to decode large images, when only a small version is needed (thumbnail, preview, etc.). Note: scaling is applied <i>after</i> cropping. If either (but not both) of the <b>width</b> or <b>height</b> parameters is 0, the value will be calculated preserving the aspect-ratio.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not print anything.</dd> 
<dt><b>-v</b></dt> 
<dd>Print extra information (decoding time in particular).</dd> 
<dt><b>-noasm</b></dt> 
<dd>Disable all assembly optimizations.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>If there were no problems during execution, <b>dwebp</b> exits with the value of the C constant <b>EXIT_SUCCESS</b>. This is usually zero.</p>
<p>If an error occurs, <b>dwebp</b> exits with the value of the C constant <b>EXIT_FAILURE</b>. This is usually one.</p>
 <h2>EXAMPLES</h2>
<p>dwebp picture.webp -o output.png <br/> dwebp picture.webp -ppm -o output.ppm <br/> dwebp -o output.ppm -- ---picture.webp <br/> cat picture.webp | dwebp -o - -- - &gt; output.ppm</p>
 <h2>AUTHORS</h2>
<p><b>dwebp</b> is a part of libwebp and was written by the WebP team. <br/> The latest source tree is available at https://chromium.googlesource.com/webm/libwebp</p>
<p>This manual page was written by Pascal Massimino &lt;pascal.massimino@gmail.com&gt;, for the Debian project (and may be used by others).</p>
 <h2>REPORTING BUGS</h2>
<p>Please report all bugs to the issue tracker: https://issues.webmproject.org <br/> Patches welcome! See this page to get started: https://www.webmproject.org/code/contribute/submitting-patches/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cwebp/">cwebp</a></b>(1), <b><a href="/docs/linux/man/1-gif2webp/">gif2webp</a></b>(1), <b><a href="/docs/linux/man/1-webpmux/">webpmux</a></b>(1) <br/> Please refer to https://developers.google.com/speed/webp/ for additional information.</p> <h3>Output file format details</h3>
<p>PAM: http://netpbm.sourceforge.net/doc/pam.html <br/> PGM: http://netpbm.sourceforge.net/doc/pgm.html <br/> PPM: http://netpbm.sourceforge.net/doc/ppm.html <br/> PNG: http://www.libpng.org/pub/png/png-sitemap.html#info</p>
