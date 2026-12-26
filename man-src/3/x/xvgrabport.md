---
title: "xvgrabport(3)"
name: "xvgrabport"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvgrabport/"
description: "XvGrabPort – lock port for exclusive use by client"
---

<p>XvGrabPort – lock port for exclusive use by client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvGrabPort(Display *dpy, XvPortID port, Time time);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Defines the port to be grabbed.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the request timestamp.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvgrabport/">XvGrabPort</a></b>(3) grabs a port. Once a client grabs a port, only that client can make video requests to that port.</p>
<p>If the time is before the current port time, the XvGrabPort request is ignored and XvInvalidTime is returned. If the port is already grabbed by another client, XvAlreadyGrabbed is returned. Otherwise it returns a status of <i>Success</i>. The port time is updated when the following requests are processed: <b><a href="/docs/linux/man/3-xvgrabport/">XvGrabPort</a></b>(3), <b><a href="/docs/linux/man/3-xvungrabport/">XvUngrabPort</a></b>(3), <b><a href="/docs/linux/man/3-xvputvideo/">XvPutVideo</a></b>(3), <b><a href="/docs/linux/man/3-xvputstill/">XvPutStill</a></b>(3), <b><a href="/docs/linux/man/3-xvgetvideo/">XvGetVideo</a></b>(3), <b><a href="/docs/linux/man/3-xvgetstill/">XvGetStill</a></b>(3).</p>
<p>If the port is actively processing video for another client, the video is preempted, and an XvVideoNotify event with detail XvPreempted is generated for its drawable.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvgrabport/">XvGrabPort</a></b>(3) completed successfully.</dd> 
<dt>[XvInvalidTime]</dt> 
<dd>Returned if requested time is older than the current port time.</dd> 
<dt>[XvAlreadyGrabbed]</dt> 
<dd>Returned if the port is already grabbed by another client.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvgrabport/">XvGrabPort</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvungrabport/">XvUngrabPort</a></b>(3), <b><a href="/docs/linux/man/3-xvvideonotify/">XvVideoNotify</a></b>(3)</p>
