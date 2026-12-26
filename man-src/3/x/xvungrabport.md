---
title: "xvungrabport(3)"
name: "xvungrabport"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvungrabport/"
description: "XvUngrabPort – release port grabbed for video operation"
---

<p>XvUngrabPort – release port grabbed for video operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvUngrabPort(Display *dpy, XvPortID port, Time time);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Specifies the port to be released. If the port had not been previously grabbed, the request is ignored.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the request timestamp.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvungrabport/">XvUngrabPort</a></b>(3) <br/> releases a grabbed port. If <i>time</i> specifies a time before the last <b><a href="/docs/linux/man/3-xvgrabport/">XvGrabPort</a></b>(3) was executed, the request is ignored.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvungrabport/">XvUngrabPort</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvungrabport/">XvUngrabPort</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvgrabport/">XvGrabPort</a></b>(3)</p>
