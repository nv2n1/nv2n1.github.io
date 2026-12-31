---

title: "y4mcolorbars(1)"
name: "y4mcolorbars"
section: "1"
letter: "y"
url: "/docs/linux/man/1-y4mcolorbars/"
description: "y4mcolorbars – Create a YUV4MPEG2 stream containing a colorbar test pattern"
---

<p>y4mcolorbars – Create a YUV4MPEG2 stream containing a colorbar test pattern</p>
 <h2>SYNOPSIS</h2>
<pre><code>y4mcolorbars [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>y4mcolorbars</b> creates a YUV4MPEG2 stream consisting entirely of frames containing a colorbar test pattern. The pattern attempts to reproduce the standard SMPTE EG-1-1990 colorbar test signal as faithfully as possible, given the constraints of the Y'CbCr colorspace.</p>
<p>Output is to stdout to facilitate piping to other MJPEG tools.</p>
 <h2>OPTIONS</h2>
<p><b>y4mcolorbars</b> accepts the following options:</p>

<dl> 
<dt><b>-n</b><i> num</i></dt> 
<dd>Output a total of 'num' output frames. [default: 1]</dd> 
<dt><b>-F</b><i> n:d</i></dt> 
<dd>Set framerate encoded in output stream, as an exact integer ratio. Common rates are: <br/> 24000:1001 - NTSC 3:2 pulldown converted film <br/> 24:1 - native film <br/> 25:1 - PAL/SECAM <br/> 30000:1001 - NTSC video [default] <br/> 50:1 - PAL field rate <br/> 60000:1001 - NTSC field rate</dd> 
<dt><b>-W</b><i> w</i></dt> 
<dd>Set frame width. [default: 720]</dd> 
<dt><b>-H</b><i> h</i></dt> 
<dd>Set frame height. [default: 480]</dd> 
<dt><b>-A</b><i> n:d</i></dt> 
<dd>Set pixel aspect ratio encoded in output stream, as an exact integer ratio. Common ratios are: <br/> 1:1 - square pixels (e.g. computer graphics) <br/> 10:11 - CCIR-601 NTSC [default] <br/> 59:54 - CCIR-601 PAL</dd> 
<dt><b>-I</b><i> x</i></dt> 
<dd>Set interlacing mode, used to interpret the PPM image(s), and also encoded in output stream. <br/> p - progressive, non-interlaced [default] <br/> t - top/upper-field-first interlaced <br/> b - bottom/lower-field-first interlaced</dd> 
<dt><b>-Q</b><i> n</i></dt> 
<dd>Data to place in the &quot;-I/+Q&quot; patches in the bottom row of the pattern: <br/> 0 - -I and +Q at 20% (20IRE) [default] <br/> 1 - -I and +Q at 50% (50IRE) <br/> 2 - +Cb and +Cr at 100%  </dd> 
<dt><b>-S</b><i> mode</i></dt> 
<dd>Set chroma subsampling mode. <br/> 444 - 4:4:4 (no subsampling) [default] <br/> 420jpeg - 4:2:0 JPEG/MPEG-1, interstitial cositing <br/> 420mpeg2 - 4:2:0 MPEG-2, horizontal cositing <p>The supported subsampled modes use a lousy subsampling filter; better results will be achieved by passing the default 4:4:4 output to a scaler which supports subsampling, such as <b><a href="/docs/linux/man/1-y4mscaler/">y4mscaler</a></b>(1).</p> </dd> 
<dt><b>-v</b><i> [0,1,2]</i></dt> 
<dd>Set verbosity level. <br/> 0 - warnings and errors only. <br/> 1 - add informative messages, too. [default] <br/> 2 - add chatty debugging message, too.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To create and display 200 frames of colorbars corresponding to a top-field-first interlaced 4:3 NTSC source:</p>

<p>y4mcolorbars -n 200 -It -S 420jpeg | yuvplay</p>
<p>To create and display 200 frames of colorbars corresponding to a bottom-field-first interlaced 4:3 PAL source:</p>

<p>y4mcolorbars -n 200 -H 576 -F 25:1 -A 59:54 -Ib | yuvplay</p>
 <h2>BUGS</h2>
<p>First, it's not clear to the author (who hasn't actually ever seen the SMPTE EG-1-1990 document itself) what the absolute excursion of the -I and +Q regions is supposed to be; however, the phase is correct, and that should be the critical feature. Second, the PLUGE bars, of -4 and +4 IRE, can never be precisely synthesized --- the Y' digital space maps [16,235] over the full luma excursion, but the full luma excursion in analog space depends on whether or not 7.5 IRE NTSC setup is being used by whatever device eventually produces the analog output. However, the difference is within 1-bit of Y' accuracy anyway.</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Matt Marjanovic. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1), <b><a href="/docs/linux/man/1-y4mscaler/">y4mscaler</a></b>(1), <b><a href="/docs/linux/man/1-yuv2lav/">yuv2lav</a></b>(1), <b><a href="/docs/linux/man/1-yuvplay/">yuvplay</a></b>(1)</p>
