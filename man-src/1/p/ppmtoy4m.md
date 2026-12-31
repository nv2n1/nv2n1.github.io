---

title: "ppmtoy4m(1)"
name: "ppmtoy4m"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppmtoy4m/"
description: "ppmtoy4m – Convert PPM images to YUV4MPEG2 stream"
---

<p>ppmtoy4m – Convert PPM images to YUV4MPEG2 stream</p>
 <h2>SYNOPSIS</h2>
<pre><code>ppmtoy4m [options] [ filename ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ppmtoy4m</b> converts one or more raw PPM images into a YUV4MPEG2 stream ready for further processing by other video tools.</p>
<p>Output is to stdout to facilitate piping to other MJPEG tools. The size of the output frame(s) is determined from the (first) input image.</p>
<p>Input is a 'raw' format PPM image, read from stdin or from the optional filename. The input may contain multiple PPM images concatenated together; <b>ppmtoy4m</b> will read and process them sequentially. All images must have identical size and format. Input images can be interpreted as whole progressive frames, interleaved fields, or (in pairs) as sequential fields. The input images must have 8 bits per channel (i.e. 'maxval' must be 255).</p>
<p>Input images should be in the usual R'G'B' colorspace. They are converted to the Y'CbCr colorspace (ITU-R BT.601) (and chroma subsampled, if desired) before output.</p>
<p><b>ppmtoy4m</b> and <b>y4mtoppm</b> are inverses of each other; you can pipe the output of one into the other, and vice-versa. Note that the subsampling and colorspace operations are lossy in both directions. And, when converting to PPM, information on interlacing and sample aspect ratio is lost (but can be reconstructed by supplying command-line arguments to <b>ppmtoy4m</b>).</p>

 <h2>OPTIONS</h2>
<p><b>ppmtoy4m</b> accepts the following options:</p>

<dl> 
<dt><b>-o</b><i> num</i></dt> 
<dd>Frame offset: skip output of the first 'num' frames. (default: 0)</dd> 
<dt><b>-n</b><i> num</i></dt> 
<dd>Output a total of 'num' output frames. Use '0' to specify all frames. (default: 0)</dd> 
<dt><b>-F</b><i> n:d</i></dt> 
<dd>Set framerate encoded in output stream, as an exact integer ratio. (default: 30000:1001) Common rates are: <br/> 24000:1001 - NTSC 3:2 pulldown converted film <br/> 24:1 - native film <br/> 25:1 - PAL/SECAM <br/> 30000:1001 - NTSC video <br/> 50:1 - PAL field rate <br/> 60000:1001 - NTSC field rate</dd> 
<dt><b>-A</b><i> n:d</i></dt> 
<dd>Set pixel aspect ratio encoded in output stream, as an exact integer ratio. (default: 1:1) Common ratios are: <br/> 1:1 - square pixels (computer graphics) <br/> 10:11 - CCIR-601 NTSC <br/> 59:54 - CCIR-601 PAL</dd> 
<dt><b>-B</b></dt> 
<dd>Interpret data as being BGR rather than RGB.</dd> 
<dt><b>-I</b><i> x</i></dt> 
<dd>Set interlacing mode, used to interpret the PPM image(s), and also encoded in output stream. (default: 'p') <br/> p - progressive, non-interlaced <br/> t - top/upper-field-first interlaced <br/> b - bottom/lower-field-first interlaced</dd> 
<dt><b>-L</b></dt> 
<dd>For interlaced streams, treat each PPM image as two interleaved fields. (Otherwise, two PPM images will be read for each frame; one per field.)</dd> 
<dt><b>-r</b></dt> 
<dd>Repeat last input frame until output is complete. If '-n 0' is also specified, last input frame will be repeated forever.</dd> 
<dt><b>-S</b><i> mode</i></dt> 
<dd>Set chroma subsampling mode. (default: 444) <br/> 444 - 4:4:4 (no subsampling) <br/> 420jpeg - 4:2:0 JPEG/MPEG-1, interstitial cositing <br/> 420mpeg2 - 4:2:0 MPEG-2, horizontal cositing <p>The subsampled modes use a lousy subsampling filter; better results will be achieved by passing the default 4:4:4 output to a scaler which supports subsampling, such as <b><a href="/docs/linux/man/1-y4mscaler/">y4mscaler</a></b>(1).</p> </dd> 
<dt><b>-v</b><i> [0,1,2]</i></dt> 
<dd>Set verbosity level. <br/> 0 = warnings and errors only. <br/> 1 = add informative messages, too. <br/> 2 = add chatty debugging message, too.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To convert a file containing a single PPM file into a stream of 15 (identical) frames:</p>

<p>ppmtoy4m -n 15 -r some-image.ppm</p>
<p>To convert a series of Targa format images (in the current directory) to a YUV4MPEG2 stream displayed by yuvplay:</p>

<p>ls *.tga | xargs -n1 tgatoppm | ppmtoy4m | yuvplay</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Matt Marjanovic. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net/</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-ppm/">ppm</a></b>(5), <b><a href="/docs/linux/man/1-y4mtoppm/">y4mtoppm</a></b>(1), <b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-y4mscaler/">y4mscaler</a></b>(1), <b><a href="/docs/linux/man/1-yuv2lav/">yuv2lav</a></b>(1), <b><a href="/docs/linux/man/1-yuvplay/">yuvplay</a></b>(1)</p>
