---

title: "yuvfps(1)"
name: "yuvfps"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yuvfps/"
description: "yuvfps – Converts to a different frame rate"
---

<p>yuvfps – Converts to a different frame rate</p>
 <h2>SYNOPSIS</h2>
<pre><code>yuvfps [-r Num:Den] [-s Num:Den] [-i Interlacing] [-I Interlacing] [-c] [-n] [-w] [-v 0-2] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>yuvfps</b> is a general (UP or DOWN) resampling utility that is provided to allow the generation of video streams with the frame rates required for each standard video format. <b>yuvfps</b> reads a YUV4MPEG stream from the standard input and outputs a YUV4MPEG stream to the standard output in which frames from the original ones are skipped (downsampling) or duplicated (upsampling). This allows for other mjpegtools that require a specific frame rate to process the stream.</p>
<p><b>yuvfps</b> uses by default Bresenham's algorithm to do the resampling so that the new video stream is similar to the original one. Note, however, that downscaling is a non-reversible operation because frames are dropped. Moreover, the resulting video stream may not have the exact same duration as the original one if the new frame rate is not a whole multiple of the original rate.</p>
<p>As an alternative to simply dropping or duplicating frames each output frame/field can be produced as a weighted average of the two temporally closest input frames/fields. In this mode, <b>yuvfps</b> can also change the interlacing mode of the stream.</p>
<p><b>yuvfps</b> also can &quot;fix&quot; the framerate specified in the YUV4MPEG header. This allows for the generation of effects (fast-forwarding, slow motion) and also when the source stream has some framerate that is very close, but not exactly, the rate required for some standard video (for example, 24.9 vs 25).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-r <b>Num:Den</b></b></dt> 

<dd>Specifies the resulting stream frame rate.</dd></dl>
<dl> 
<dt><b>-s <b>Num:Den</b></b></dt> 

<dd>Ignores the frame rate in the input stream and assumes this frame rate for the input stream.</dd></dl>
<dl> 
<dt><b>-i <b>Interlacing</b></b></dt> 

<dd>Specifies the interlacing mode of the resulting stream. The interlacing mode can be changed only when using the weighted average resampling mode (the -w option).</dd> 
 
<dd>p - progressive (non-interlaced) <br/> t - top-field first <br/> b - bottom-field first</dd></dl>
<dl> 
<dt><b>-I <b>Interlacing</b></b></dt> 

<dd>Ignores the interlacing mode information in the input stream and assumes this interlacing mode for the input stream. The possible values are the same as for the -i option.</dd></dl>
<dl> 
<dt><b>-c</b></dt> 

<dd>Changes the stream header frame rate and interlacing mode in the output stream but copies frames from the original stream without changes. The -r and -i options specify the frame rate and interlacing mode for the output stream header.</dd></dl>
<dl> 
<dt><b>-n</b></dt> 

<dd>By default yuvfps tries to find a normalized framerate. Some programs create framerates like: 29969909:1000000 which is actually th typical NTSC framerate of 30000:1001. yuvfps prints out the normalizes values and the original when it starts. If you think the normalized value is not correct and want yuvfps to use the original given number you have to add that option. So yuvfps does not try to normalize the values.</dd></dl>
<dl> 
<dt><b>-w</b></dt> 

<dd>Produce each output frame/field as a weighted average of the two temporally closest input frames/fields instead of simply dropping or duplicating frames. The blending of two adjacent frames/fields reduces visible stepping compared to the default drop/duplicate algorithm but as a drawback it makes fast moving objects appear blurred and is much slower.</dd></dl>
<dl> 
<dt><b>-v [0,1,2]</b></dt> 

<dd>Set verbosity level. <br/> 0 = warnings and error messages only. <br/> 1 = add informative messages, like the framerate conversation information. <br/> 2 = add chatty debugging message, too.  </dd></dl> <h2>AUTHOR</h2>
<p>This man page was written by Alfonso García-Patiño Barbolani. <br/> Johannes Lehtinen added information about the weighted average resampling mode and the related options. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net/</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-yuvscaler/">yuvscaler</a></b>(1), <b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-lavpipe/">lavpipe</a></b>(1), <b><a href="/docs/linux/man/1-lav2yuv/">lav2yuv</a></b>(1) <b><a href="/docs/linux/man/1-mpeg2enc/">mpeg2enc</a></b>(1)</p>
