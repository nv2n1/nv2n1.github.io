---
title: "xvgetportattribute(3)"
name: "xvgetportattribute"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvgetportattribute/"
description: "XvGetPortAttribute – return current port attribute value"
---

<p>XvGetPortAttribute – return current port attribute value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvGetPortAttribute(Display *dpy, XvPortID port,
                       Atom attribute, int p_value);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Specifies the port, associated with the given display, for which the attribute values are to be returned.</dd> 
<dt><i>attribute</i></dt> 
<dd>An atom that identifies the attribute to be queried by this request. Control atoms are obtained using the XInternAtom request with a string from the following table.</dd> 
<dt><i>p_value</i></dt> 
<dd>Pointer to the location where the attribute value is written on return.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvgetportattribute/">XvGetPortAttribute</a></b>(3) returns the current value of the requested port attribute in the integer pointed to by <i>p_value</i>. The attribute is identified using an Atom that equates to the attribute name. The XInternAtom request can be used with one of the strings below to return a matching Atom.</p>

<table style="border-top-style: solid;"> <tr> </tr> <tr style="border-bottom-style: solid;"> <td>Attribute String</td> <td>Type</td> <td>Default</td> </tr> <tr> <td>&quot;XV_ENCODING&quot;</td> <td>XvEncodingID</td> <td>Server dependent</td> </tr> <tr> <td>&quot;XV_HUE&quot;</td> <td>[-1000...1000]</td> <td>0</td> </tr> <tr> <td>&quot;XV_SATURATION&quot;</td> <td>[-1000...1000]</td> <td>0</td> </tr> <tr> <td>&quot;XV_BRIGHTNESS&quot;</td> <td>[-1000...1000]</td> <td>0</td> </tr> <tr> <td>&quot;XV_CONTRAST&quot;</td> <td>[-1000...1000]</td> <td>0</td> </tr>
</table> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvgetportattribute/">XvGetPortAttribute</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvgetportattribute/">XvGetPortAttribute</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd> 
<dt>[BadMatch]</dt> 
<dd>Generated if the requested attribute atom does not specify an attribute supported by the adaptor.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvsetportattribute/">XvSetPortAttribute</a></b>(3), <b><a href="/docs/linux/man/3-xvportnotify/">XvPortNotify</a></b>(3)</p>
