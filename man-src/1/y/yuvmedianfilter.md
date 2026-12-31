---

title: "yuvmedianfilter(1)"
name: "yuvmedianfilter"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yuvmedianfilter/"
description: "yuvmedianfilter – A filter for yuv images produced by the mjpeg tools"
---

<p>yuvmedianfilter – A filter for yuv images produced by the mjpeg tools</p>
 <h2>SYNOPSIS</h2>
<pre><code>yuvmedianfilter [-r num] [-R num] [-t num] [-T num] [-I num] [-f] [-w num] [-s num] [-v num] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>yuvmedianfilter</b> is designed to enhance/filter images. It takes the input from STDIN and writes output to STDOUT. <br/> This filter looks around the current point for a radius and averages the values that fall inside a threshold. So the image is softened and the edges become more sharp. If the input material is noisy (it is always noisy but you do not always see it) the output images are improved and the encoder spends less bandwidth encoding noise. The more sophisticated version of image filtering is yuvdenoise. But you can use both programs in the encoding procces. It cannot process a recorded file and write the improved version to another file.</p>
 <h2>OPTIONS</h2>
<p><b>yuvmedianfilter</b> accepts the following options:</p>

<dl> 
<dt><b>-r</b><i> num</i></dt> 
<dd>Radius for luma median (default: 2 pixels)</dd> 
<dt><b>-R</b><i> num</i></dt> 
<dd>Radius for chroma median (default: 2 pixels)</dd> 
<dt><b>-t</b><i> num</i></dt> 
<dd>Trigger threshold for luma (default: 2 [0=disable])</dd> 
<dt><b>-T</b><i> num</i></dt> 
<dd>Trigger threshold for chroma (default: 2 [0=disable])</dd> 
<dt><b>-I</b><i> num</i></dt> 
<dd>Interlacing type (0=no, 1=yes, default: taken from yuv stream)</dd> 
<dt><b>-f</b></dt> 
<dd>Fast mode, i.e. the threshold is ignored, and a simple mean of the surrounding values is calculated.</dd> 
<dt><b>-w</b><i> num</i></dt> 
<dd>In fast mode, the weight given to the current value versus the surrounding values. Default is 8. <br/> Note that certain combinations of radii and weights have been optimized to be even faster -- radius 1 and weight 2.667, radius 1 and weight 8, and radius 2 and weight 8.</dd> 
<dt><b>-c</b><i> num</i></dt> 
<dd>In slow mode, more than this fraction of the pixels must be within the threshold; otherwise the pixel is simply the weighted mean of pixels within a radius of 1. Default is 0.33333.</dd> 
<dt><b>-s</b><i> num</i></dt> 
<dd>Number of beginning frames to skip. The first num frames are written to stdout unfiltered. This is useful for resuming an interrupted job without having to duplicate work.</dd> 
<dt><b>-v</b><i> num</i></dt> 
<dd>Verbosity level (0, 1 or 2)</dd> 
<dt><b>-h</b></dt> 
<dd>Print out a help message  </dd>
</dl> <h2>BUGS</h2>
<p>It is slow. Using a radius greater than the default of 2 is painfully slow.</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Bernhard Praschinger. <br/> The yuvmedianfilter program was written by Mike Bernson, and adapted to the yuv4mpeg2 stream header format by Steven M. Schultz.</p>
<p>If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-jpeg2yuv/">jpeg2yuv</a></b>(1), <b><a href="/docs/linux/man/1-lav2yuv/">lav2yuv</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-ppmtoy4m/">ppmtoy4m</a></b>(1), <b><a href="/docs/linux/man/1-yuv2lav/">yuv2lav</a></b>(1), <b><a href="/docs/linux/man/1-yuvdenoise/">yuvdenoise</a></b>(1), <b><a href="/docs/linux/man/1-yuvscaler/">yuvscaler</a></b>(1)</p>
