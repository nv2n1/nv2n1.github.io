---

title: "yuvplay(1)"
name: "yuvplay"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yuvplay/"
description: "yuvplay – Display YUV4MPEG2 streams (using SDL)"
---

<p>yuvplay – Display YUV4MPEG2 streams (using SDL)</p>
 <h2>SYNOPSIS</h2>
<pre><code>yuvplay [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>yuvplay</b> produces on-screen playback of a YUV4MPEG2 stream which is provided to stdin, typically through piping from the stdout of <b><a href="/docs/linux/man/1-lavpipe/">lavpipe</a></b>(1), <b><a href="/docs/linux/man/1-lav2yuv/">lav2yuv</a></b>(1), <b><a href="/docs/linux/man/1-mpeg2dec/">mpeg2dec</a></b>(1) or a similar program. It should be noted that for pure playback lavplay should be a superior option. yuvplay is intended primarily as a debugging or diagnostic utility when setting up video processing pipelines.</p>
 <h2>OPTIONS</h2>
<p><b>yuvplay</b> accepts the following options:</p>
<dl> 
<dt><b>-s</b><i> WxH</i></dt> 
<dd>The size of the SDL window. By default, it uses the size of the input video stream scaled to yield 1:1 pixels (using the sample aspect ratio encoded in the stream header). However, you can specify any size you want. WxH is the width x height of the scaled window.  </dd> 
<dt><b>-t</b><i>title</i></dt> 
<dd>Set the window title.  </dd> 
<dt><b>-f</b><i> num</i></dt> 
<dd>Override the framerate specified in the input stream header.  </dd> 
<dt><b>-c</b></dt> 
<dd>By default, yuvplay will try to play at the framerate of the input movie. With this option, yuvplay will just play all the frames as fast as it can.  </dd> 
<dt><b>-v</b><i> [0,</i><b>1,</b><i>2]</i></dt> 
<dd>Set the verbosity of user feedback. Default is &quot;1&quot;: errors, warnings, and info messages.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This man page was originally written by Ronald Bultje (and since edited by Matt Marjanovic). <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net/</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-lavpipe/">lavpipe</a></b>(1), <b><a href="/docs/linux/man/1-lav2yuv/">lav2yuv</a></b>(1) <b><a href="/docs/linux/man/1-lavplay/">lavplay</a></b>(1)</p>
