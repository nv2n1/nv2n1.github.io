---
title: "xvselectvideonotify(3)"
name: "xvselectvideonotify"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvselectvideonotify/"
description: "XvSelectVideoNotify – enable or disable VideoNotify events"
---

<p>XvSelectVideoNotify – enable or disable VideoNotify events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvSelectVideoNotify(Display *dpy, Drawable drawable, Bool onoff);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>drawable</i></dt> 
<dd>Defines the drawable in which video activity is to be reported.</dd> 
<dt><i>onoff</i></dt> 
<dd>Selects whether video notification is enabled or disabled.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvselectvideonotify/">XvSelectVideoNotify</a></b>(3) enables or disables <b><a href="/docs/linux/man/3-xvvideonotify/">XvVideoNotify</a></b>(3) events to be reported for video activity in a drawable.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvselectvideonotify/">XvSelectVideoNotify</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvselectvideonotify/">XvSelectVideoNotify</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[BadDrawable]</dt> 
<dd>Generated if the requested drawable does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvvideonotify/">XvVideoNotify</a></b>(3)</p>
