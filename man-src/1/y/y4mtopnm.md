---

title: "y4mtopnm(1)"
name: "y4mtopnm"
section: "1"
letter: "y"
url: "/docs/linux/man/1-y4mtopnm/"
description: "y4mtopnm – Convert a YUV4MPEG2 stream to PNM images"
---

<p>y4mtopnm – Convert a YUV4MPEG2 stream to PNM images</p>
 <h2>SYNOPSIS</h2>
<pre><code>y4mtopnm [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>y4mtopnm</b> converts a YUV4MPEG2 stream into a sequence of raw PPM, PGM, or PAM images. (Technically, &quot;pnm&quot; comprises the PPM, PGM and PBM formats. PAM is a fourth format, which can effectively contain any of the other three, and more.)</p>
<p>Output is to stdout (but feel free to have the shell redirect to a file).</p>
<p>Input is read from stdin, like all other YUV4MPEG2 filters and tools. YUV4MPEG2 streams contain frames using the Y'CbCr colorspace (ITU-R BT.601). For 4:4:4 (color) streams, <b>y4mtopnm</b> will convert each pixel to the usual R'G'B' colorspace used for computer graphics, and produce PPM images. &quot;MONO&quot; (luma-only) streams will be converted to full-range [0,255] grayscale and output as PGM images.</p>
<p>YUV4MPEG2 streams may (often!) have subsampled chroma planes, but <b>y4mtopnm</b> will not process them (except in the special 'flatten' mode; see below). Subsampled streams will need to be converted to 4:4:4 using a tool such as <b>y4mscaler</b>.</p>
<p>If <b>y4mtopnm</b> is given a &quot;444ALPHA&quot; stream (4:4:4 video with an 8-bit alpha channel), the results depend on whether or not the &quot;-P&quot; option is specified. With &quot;-P&quot;, it will produce PAM images with a TUPLTYPE of RGB_ALPHA, containing both color and alpha channel data. Without &quot;-P&quot;, it will produce pairs of PPM and PGM images: a PPM for the color pixels followed by a PGM for the alpha channel data. (Such a sequence of interspersed PPM and PGM images cannot be later re-processed by <b>pnmtoy4m</b>. This feature is mostly for quick and easy stream debugging.)</p>
<p>If multiple output images are generated, they are simply output one after another. If you want to turn such a &quot;multi-image&quot; stream/file into individual files, use <b>pnmsplit</b>. (Some PNM filters can process multi-image files/streams; however, many written before June 2000 will only process the first image.)</p>
<p><b>y4mtopnm</b> and <b>pnmtoy4m</b> are inverses of each other; you can typically pipe the output of one into the other, and vice-versa (except for the &quot;444ALPHA&quot; case noted above and the &quot;mixed-mode&quot; case noted below). Note that the colorspace operations can be lossy in both directions (due to range-compression and/or quantization). And, when converting to PNM, information on interlacing and sample aspect ratio of a stream is lost (but can be reconstructed by supplying command-line arguments to <b>pnmtoy4m</b>).</p>

 <h2>OPTIONS</h2>
<p><b>y4mtopnm</b> accepts the following options:</p>

<dl> 
<dt><b>-P</b></dt> 
<dd>Produce PAM format output, instead of PPM and/or PGM. PAM can encode a superset of PNM, but is not yet understood by as many graphics programs. (Indeed, surprisingly few of the NetPBM tools seem to understand it.)</dd> 
<dt><b>-D</b></dt> 
<dd>Produce a separate output image for each field of each frame. (Otherwise, a single image per frame, containing two interleaved fields, is created.) <p>If the input stream is interlaced, the field-images are output in temporal order, i.e. the first image of a bottom-field-first stream will be the bottom-field. If the stream is progressive or has &quot;mixed-mode&quot; interlacing, then the temporal order is ambiguous, and the top-field will always be output first.</p> <p>Note that it will <i>not</i> be possible to later use <b>pnmtoy4m</b> to reconstruct a &quot;mixed-mode&quot; stream from a sequence of PNM/PAM images.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>Produce a special 'flattened' output, most useful for analyzing and debugging streams. All the planes of a frame/field are tiled together into an enlarged PGM (or grayscale PAM) output image as follows: <pre>               +-----+                    +-----+
       4:4:4   |  Y  |    4:4:4 w/alpha   |  Y  |
               +-----+                    +-----+
               |  Cb |                    |  Cb |
               +-----+                    +-----+
               |  Cr |                    |  Cr |
               +-----+                    +-----+
                                          |  A  |
               +-----+                    +-----+
       4:2:2,  |  Y  |
       4:2:0   +--+--+                    +-----+--+--+
               |Cb|Cr|            4:1:1   |  Y  |Cb|Cr|
               +--+--+                    +-----+--+--+
                            +-----+
                     MONO   |  Y  |
                            +-----+</pre> In this mode, any YUV4MPEG2 chroma format is accepted, but no upsampling or colorspace conversion is performed. This is essentially just a reformatting/permutation of the original data from the input stream into a PGM image container. All the other command-line flags continue to have the same effect on output.</dd> 
<dt><b>-v</b><i> [0,1,2]</i></dt> 
<dd>Set verbosity level. <br/> 0 = warnings and errors only. <br/> 1 = add informative messages, too. <br/> 2 = add chatty debugging message, too.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To turn the first 15 frames of an (MJPEG or DV) AVI file into individual PPM files:</p>

<p>lav2yuv -f 15 your-video.avi | y4mscaler -O chromass=444 | y4mtopnm | pnmsplit - &quot;your-video-%d.ppm&quot;</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Matt Marjanovic. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net/</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-pam/">pam</a></b>(5), <b><a href="/docs/linux/man/5-pgm/">pgm</a></b>(5), <b><a href="/docs/linux/man/5-pnm/">pnm</a></b>(5), <b><a href="/docs/linux/man/5-ppm/">ppm</a></b>(5), <b><a href="/docs/linux/man/1-pnmtoy4m/">pnmtoy4m</a></b>(1), <b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-lav2yuv/">lav2yuv</a></b>(1), <b><a href="/docs/linux/man/1-pnmsplit/">pnmsplit</a></b>(1), <b><a href="/docs/linux/man/1-y4mscaler/">y4mscaler</a></b>(1)</p>
