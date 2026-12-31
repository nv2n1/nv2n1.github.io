---

title: "y4mtoppm(1)"
name: "y4mtoppm"
section: "1"
letter: "y"
url: "/docs/linux/man/1-y4mtoppm/"
description: "y4mtoppm – Convert YUV4MPEG2 stream to PPM images"
---

<p>y4mtoppm – Convert YUV4MPEG2 stream to PPM images</p>
 <h2>SYNOPSIS</h2>
<pre><code>y4mtoppm [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>y4mtoppm</b> converts a YUV4MPEG2 stream into a sequence of raw PPM images.</p>
<p>Output is to stdout (but feel free to have the shell redirect to a file).</p>
<p>Input is read from stdin, like all other YUV4MPEG2 filters and tools. YUV4MPEG2 streams contain frames using the Y'CbCr colorspace (ITU-R BT.601). <b>y4mtoppm</b> will convert each pixel to the usual R'G'B' colorspace used for computer graphics.</p>
<p>YUV4MPEG2 streams may (often!) have subsampled chroma planes. <b>y4mtoppm</b> can upsample &quot;4:2:0 JPEG&quot; streams using a simple, lousy algorithm. Better results will be obtained using a filters such as <b><a href="/docs/linux/man/1-y4mscaler/">y4mscaler</a></b>(1) which are capable of general-purpose subsampling operations. <b>y4mtoppm</b> will fail on streams which have chroma subsampling modes other than 4:4:4 or 4:2:0-JPEG.</p>
<p>For interlaced streams, these operations are performed on each field individually. Fields can be output as separate PPM images in time-order (default), or interleaved into full-frame images.</p>
<p>If multiple PPM images are generated, they are simply output one after another. If you want to turn such a &quot;multi-image&quot; PPM stream/file into individual files, use <b>pnmsplit</b>. (Some PNM filters can process multi-image files/streams; however, many written before June 2000 will only process the first image.)</p>
<p><b>y4mtoppm</b> and <b>ppmtoy4m</b> are inverses of each other; you can pipe the output of one into the other, and vice-versa. Note that the colorspace (and subsampling) operations are lossy in both directions. And, when converting to PPM, information on interlacing and sample aspect ratio is lost (but can be reconstructed by supplying command-line arguments to <b>ppmtoy4m</b>).</p>

 <h2>OPTIONS</h2>
<p><b>y4mtoppm</b> accepts the following options:</p>

<dl> 
<dt><b>-L</b></dt> 
<dd>For interlaced streams, output a single PPM image for each frame, containing two interleaved fields. (Otherwise, two PPM images will be generated for each frame; one per field.)</dd> 
<dt><b>-v</b><i> [0,1,2]</i></dt> 
<dd>Set verbosity level. <br/> 0 = warnings and errors only. <br/> 1 = add informative messages, too. <br/> 2 = add chatty debugging message, too.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To turn the first 15 frames of an (MJPEG or DV) AVI file into individual PPM files:</p>

<p>lav2yuv -f 15 your-video.avi | y4mtoppm | pnmsplit - &quot;your-video-%d.ppm&quot;</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Matt Marjanovic. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net/</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-ppm/">ppm</a></b>(5), <b><a href="/docs/linux/man/5-pnm/">pnm</a></b>(5), <b><a href="/docs/linux/man/1-ppmtoy4m/">ppmtoy4m</a></b>(1), <b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-lav2yuv/">lav2yuv</a></b>(1), <b><a href="/docs/linux/man/1-pnmsplit/">pnmsplit</a></b>(1), <b><a href="/docs/linux/man/1-y4mscaler/">y4mscaler</a></b>(1)</p>
