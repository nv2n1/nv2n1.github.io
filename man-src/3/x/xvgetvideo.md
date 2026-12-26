---
title: "xvgetvideo(3)"
name: "xvgetvideo"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvgetvideo/"
description: "XvGetVideo – capture video from a drawable"
---

<p>XvGetVideo – capture video from a drawable</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvGetVideo(Display *dpy, XvPortID port, Drawable d, GC gc,
               int vx, int vy, unsigned int vw, unsigned int vh,
               int dx, int dy, unsigned int dw, unsigned int dh);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Defines the port to which video output is sent.</dd> 
<dt><i>d</i></dt> 
<dd>Defines the drawable (window) from which video output is to be obtained.</dd> 
<dt><i>gc</i></dt> 
<dd>Defines the graphical context. GC components are: <i>subwindow-mode</i>, <i>clip-x-origin</i>, <i>clip-y-origin</i>, and <i>clip-mask</i>.</dd> 
<dt><i>vx,vy,vw,vh</i></dt> 
<dd>Define the location and size of the video region is to be written. <i>vx</i> and <i>vy</i> define the <i>x</i>and <i>y</i> coordinates of the upper-left corner of the video region; <i>vw</i>and <i>vh</i> define the width and height, in pixels, of the video region.</dd> 
<dt><i>dx,dy,dw,dh</i></dt> 
<dd>Define the location of the source drawable from which the video image is to be taken. <i>dx</i>and <i>dy</i> define the <i>x</i>and <i>y</i> coordinates of the upper-left corner of the drawable region; <i>dw</i>and <i>dh</i> define the width and height, in pixels, of the drawable region.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>outputs video from a drawable. The position and size of the destination rectangle is specified by <i>vx</i>, <i>vy</i>, <i>vw</i>, and <i>vh</i>. The position and size of the source rectangle is specified by <i>dx</i>, <i>dy</i>, <i>dw</i>, and <i>dh</i>.</p>
<p>Drawable data is clipped to the bounds of the drawable, scaled to the requested video region size (or the closest size supported) and clipped to the bounds of the video encoding. The contents of any region not updated with drawable data is undefined.</p>
<p>If video is successfully initiated, an XvVideoNotify event with detail XvStarted is generated for the drawable. If the port is already in use, its video is preempted, and if the new drawable is different than the old, an XvVideoNotify event with detail XvPreempted is generated for the old drawable. If the port is grabbed by another client, this request is ignored, and an XvVideoNotify event with detail XvBusy is generated for the drawable.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvgetvideo/">XvGetVideo</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvgetvideo/">XvGetVideo</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd> 
<dt>[BadGC]</dt> 
<dd>Generated if the requested graphics context does not exist.</dd> 
<dt>[BadDrawable]</dt> 
<dd>Generated if the requested drawable does not exist.</dd> 
<dt>[BadAlloc]</dt> 
<dd>Generated if there were insufficient resources to process the request.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvgetstill/">XvGetStill</a></b>(3), <b><a href="/docs/linux/man/3-xvputvideo/">XvPutVideo</a></b>(3), <b><a href="/docs/linux/man/3-xvvideonotify/">XvVideoNotify</a></b>(3)</p>
