---
title: "xvselectportnotify(3)"
name: "xvselectportnotify"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvselectportnotify/"
description: "XvSelectPortNotify – enable or disable XvPortNotify events"
---

<p>XvSelectPortNotify – enable or disable XvPortNotify events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvSelectPortNotify(Display *dpy, XvPortID port, Bool onoff);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Specifies the port for which PortNotify events are to be generated when its attributes are changed using <b><a href="/docs/linux/man/3-xvsetportattribute/">XvSetPortAttribute</a></b>(3)</dd> 
<dt><i>onoff</i></dt> 
<dd>Specifies whether notification is to be enabled or disabled.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvselectportnotify/">XvSelectPortNotify</a></b>(3) enables or disables PortNotify event delivery to the requesting client. <b><a href="/docs/linux/man/3-xvportnotify/">XvPortNotify</a></b>(3) events are generated when port attributes are changed using <b><a href="/docs/linux/man/3-xvsetportattribute/">XvSetPortAttribute</a></b>(3).</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvselectportnotify/">XvSelectPortNotify</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvselectportnotify/">XvSelectPortNotify</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>XvSetPortNotify</b>(3), <b><a href="/docs/linux/man/3-xvsetportattribute/">XvSetPortAttribute</a></b>(3), <b><a href="/docs/linux/man/3-xvportnotify/">XvPortNotify</a></b>(3)</p>
