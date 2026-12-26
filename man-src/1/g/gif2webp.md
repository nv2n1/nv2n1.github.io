---

title: "gif2webp(1)"
name: "gif2webp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gif2webp/"
description: "gif2webp – Convert a GIF image to WebP"
---

<p>gif2webp – Convert a GIF image to WebP</p> <h2>SYNOPSIS</h2>
<pre><code>gif2webp [options] input_file.gif -o
    output_file.webp</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>gif2webp</b> command.</p>
<p><b>gif2webp</b> converts a GIF image to a WebP image.</p> <h2>OPTIONS</h2>
<p>The basic options are:</p>
<dl> 
<dt><b>-o</b><i> string</i></dt> 
<dd>Specify the name of the output WebP file. If omitted, <b>gif2webp</b> will perform conversion but only report statistics. Using &quot;-&quot; as output name will direct output to 'stdout'.</dd> 
<dt><b>--</b><i> string</i></dt> 
<dd>Explicitly specify the input file. This option is useful if the input file starts with an '-' for instance. This option must appear <b>last</b>. Any other options afterward will be ignored. If the input file is &quot;-&quot;, the data will be read from <i>stdin</i> instead of a file.</dd> 
<dt><b>-h, -help</b></dt> 
<dd>Usage information.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the version number (as major.minor.revision) and exit.</dd> 
<dt><b>-lossy</b></dt> 
<dd>Encode the image using lossy compression.</dd> 
<dt><b>-mixed</b></dt> 
<dd>Mixed compression mode: optimize compression of the image by picking either lossy or lossless compression for each frame heuristically.</dd> 
<dt><b>-near_lossless</b><i> int</i></dt> 
<dd>Specify the level of near-lossless image preprocessing. This option adjusts pixel values to help compressibility, but has minimal impact on the visual quality. It triggers lossless compression mode automatically. The range is 0 (maximum preprocessing) to 100 (no preprocessing, the default). The typical value is around 60. Note that lossy with <b>-q 100</b> can at times yield better results.</dd> 
<dt><b>-sharp_yuv</b></dt> 
<dd>Use more accurate and sharper RGB-&gt;YUV conversion. Note that this process is slower than the default 'fast' RGB-&gt;YUV conversion.</dd> 
<dt><b>-q</b><i> float</i></dt> 
<dd>Specify the compression factor for RGB channels between 0 and 100. The default is 75. <br/> In case of lossless compression (default), a small factor enables faster compression speed, but produces a larger file. Maximum compression is achieved by using a value of 100. <br/> In case of lossy compression (specified by the -lossy option), a small factor produces a smaller file with lower quality. Best quality is achieved by using a value of 100.</dd> 
<dt><b>-m</b><i> int</i></dt> 
<dd>Specify the compression method to use. This parameter controls the trade off between encoding speed and the compressed file size and quality. Possible values range from 0 to 6. Default value is 4. When higher values are used, the encoder will spend more time inspecting additional encoding possibilities and decide on the quality gain. Lower value can result is faster processing time at the expense of larger file size and lower compression quality.</dd> 
<dt><b>-min_size</b></dt> 
<dd>Encode image to achieve smallest size. This disables key frame insertion and picks the dispose method resulting in the smallest output for each frame. It uses lossless compression by default, but can be combined with -q, -m, -lossy or -mixed options.</dd> 
<dt><b>-kmin</b><i> int</i></dt> 
 
<dt><b>-kmax</b><i> int</i></dt> 
<dd>Specify the minimum and maximum distance between consecutive key frames (independently decodable frames) in the output animation. The tool will insert some key frames into the output animation as needed so that this criteria is satisfied. <br/> A 'kmax' value of 0 will turn off insertion of key frames. A 'kmax' value of 1 will result in all frames being key frames. 'kmin' value is not taken into account in both these special cases. Typical values are in the range 3 to 30. Default values are kmin = 9, kmax = 17 for lossless compression and kmin = 3, kmax = 5 for lossy compression. <br/> These two options are relevant only for animated images with large number of frames (&gt;50). <br/> When lower values are used, more frames will be converted to key frames. This may lead to smaller number of frames required to decode a frame on average, thereby improving the decoding performance. But this may lead to slightly bigger file sizes. Higher values may lead to worse decoding performance, but smaller file sizes. <br/> Some restrictions: <br/> (i) kmin &lt; kmax, <br/> (ii) kmin &gt;= kmax / 2 + 1 and <br/> (iii) kmax - kmin &lt;= 30. <br/> If any of these restrictions are not met, they will be enforced automatically.</dd> 
<dt><b>-metadata</b><i> string</i></dt> 
<dd>A comma separated list of metadata to copy from the input to the output if present. Valid values: <b>all</b>, <b>none</b>, <b>icc</b>, <b>xmp</b>. The default is <b>xmp</b>.</dd> 
<dt><b>-f</b><i> int</i></dt> 
<dd>For lossy encoding only (specified by the -lossy option). Specify the strength of the deblocking filter, between 0 (no filtering) and 100 (maximum filtering). A value of 0 will turn off any filtering. Higher value will increase the strength of the filtering process applied after decoding the picture. The higher the value the smoother the picture will appear. Typical values are usually in the range of 20 to 50.</dd> 
<dt><b>-mt</b></dt> 
<dd>Use multi-threading for encoding, if possible.</dd> 
<dt><b>-loop_compatibility</b></dt> 
<dd>If enabled, handle the loop information in a compatible fashion for Chrome version prior to M62 (inclusive) and Firefox.</dd> 
<dt><b>-v</b></dt> 
<dd>Print extra information.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not print anything.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>If there were no problems during execution, <b>gif2webp</b> exits with the value of the C constant <b>EXIT_SUCCESS</b>. This is usually zero.</p>
<p>If an error occurs, <b>gif2webp</b> exits with the value of the C constant <b>EXIT_FAILURE</b>. This is usually one.</p>
 <h2>EXAMPLES</h2>
<p>gif2webp picture.gif -o picture.webp <br/> gif2webp -q 70 picture.gif -o picture.webp <br/> gif2webp -lossy -m 3 picture.gif -o picture_lossy.webp <br/> gif2webp -lossy -f 50 picture.gif -o picture.webp <br/> gif2webp -q 70 -o picture.webp -- ---picture.gif <br/> cat picture.gif | gif2webp -o - -- - &gt; output.webp</p>
 <h2>AUTHORS</h2>
<p><b>gif2webp</b> is a part of libwebp and was written by the WebP team. <br/> The latest source tree is available at https://chromium.googlesource.com/webm/libwebp</p>
<p>This manual page was written by Urvang Joshi &lt;urvang@google.com&gt;, for the Debian project (and may be used by others).</p>
 <h2>REPORTING BUGS</h2>
<p>Please report all bugs to the issue tracker: https://issues.webmproject.org <br/> Patches welcome! See this page to get started: https://www.webmproject.org/code/contribute/submitting-patches/</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cwebp/">cwebp</a></b>(1), <b><a href="/docs/linux/man/1-dwebp/">dwebp</a></b>(1), <b><a href="/docs/linux/man/1-webpmux/">webpmux</a></b>(1) <br/> Please refer to https://developers.google.com/speed/webp/ for additional information.</p>
