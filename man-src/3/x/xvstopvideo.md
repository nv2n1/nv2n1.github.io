---
title: "xvstopvideo(3)"
name: "xvstopvideo"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvstopvideo/"
description: "XvStopVideo – stop active video"
---

<p>XvStopVideo – stop active video</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvStopVideo(Display *dpy, XvPortID port, Drawable draw);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Specifies the port for which video is to be stopped.</dd> 
<dt><i>draw</i></dt> 
<dd>Specifies the drawable associated with the named port.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvstopvideo/">XvStopVideo</a></b>(3) stops active video for the specified port and drawable. If the port is not processing video, or if it is processing video in a different drawable, the request is ignored. When video is stopped a <b><a href="/docs/linux/man/3-xvvideonotify/">XvVideoNotify</a></b>(3) event with detail XvStopped is generated for the associated drawable.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvstopvideo/">XvStopVideo</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvstopvideo/">XvStopVideo</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd> 
<dt>[BadDrawable]</dt> 
<dd>Generated if the requested drawable does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvgetvideo/">XvGetVideo</a></b>(3), <b><a href="/docs/linux/man/3-xvputvideo/">XvPutVideo</a></b>(3), <b><a href="/docs/linux/man/3-xvvideonotify/">XvVideoNotify</a></b>(3)</p>
