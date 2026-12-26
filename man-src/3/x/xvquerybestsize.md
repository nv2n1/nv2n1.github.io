---
title: "xvquerybestsize(3)"
name: "xvquerybestsize"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvquerybestsize/"
description: "XvQueryBestSize – determine the optimum drawable region size"
---

<p>XvQueryBestSize – determine the optimum drawable region size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvQueryBestSize(Display *dpy, XvPort port, Bool motion,
                    unsigned int vw, unsigned int vh,
                    unsigned int dw, unsigned int dh,
                    unsigned int *p_dw, unsigned int *p_dh);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Defines the port associated with the display and adaptor for which the optimum size is to be calculated.</dd> 
<dt><i>motion</i></dt> 
<dd>Specifies <i>True</i> if the destination size needs to support full motion, and <i>False</i> if the destination size need only support still images.</dd> 
<dt><i>vw,vh</i></dt> 
<dd>Specifies the size of the source video region desired.</dd> 
<dt><i>dw,dh</i></dt> 
<dd>Specifies the size of the destination drawable region desired.</dd> 
<dt><i>p_dw,p_dh</i></dt> 
<dd>Pointers to where the closest destination sizes supported by the server are returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Some ports may be able to scale incoming or outgoing video. <b><a href="/docs/linux/man/3-xvquerybestsize/">XvQueryBestSize</a></b>(3) returns the size of the closest destination region that is supported by the adaptor. The returned size is guaranteed to be smaller than the requested size if a smaller size is supported.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvquerybestsize/">XvQueryBestSize</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvquerybestsize/">XvQueryBestSize</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd>
</dl>
