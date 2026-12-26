---
title: "xvsetportattribute(3)"
name: "xvsetportattribute"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvsetportattribute/"
description: "XvSetPortAttribute – sets an attribute of a video port"
---

<p>XvSetPortAttribute – sets an attribute of a video port</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/Xvlib.h&gt;
int XvSetPortAttribute(Display *dpy, XvPortID port,
                       Atom attribute, int value);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>port</i></dt> 
<dd>Specifies the port for which the attribute is to be used.</dd> 
<dt><i>attribute</i></dt> 
<dd>Identifies the port attribute to be set by this request. Can be one of the table entries under the column &quot;String,&quot; below.</dd> 
<dt><i>value</i></dt> 
<dd>Identifies the value to which <i>attribute</i> is to be set. Can be one of the table entries under the column &quot;Type,&quot; below.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/3-xvsetportattribute/">XvSetPortAttribute</a></b>(3) <br/> permits a client to set the port attribute to specified values. This request supports the following values:</p>

<table style="border-top-style: solid;"> <tr> </tr> <tr style="border-bottom-style: solid;"> <td>Attribute String</td> <td>Type</td> <td>Default</td> </tr> <tr> <td>&quot;XV_ENCODING&quot;</td> <td>XvEncodingID</td> <td>Server dependent</td> </tr> <tr> <td>&quot;XV_HUE&quot;</td> <td>[-1000...1000]</td> <td>0</td> </tr> <tr> <td>&quot;XV_SATURATION&quot;</td> <td>[-1000...1000]</td> <td>0</td> </tr> <tr> <td>&quot;XV_BRIGHTNESS&quot;</td> <td>[-1000...1000]</td> <td>0</td> </tr> <tr> <td>&quot;XV_CONTRAST&quot;</td> <td>[-1000...1000]</td> <td>0</td> </tr>
</table>
<p>The supplied encoding must be one of the encodings listed for the adaptor, otherwise an Encoding error results.</p>
<p>If the adaptor does not support the exact hue, saturation, brightness, and contrast levels supplied, the closest levels supported are assumed. Use <b><a href="/docs/linux/man/3-xvgetportattribute/">XvGetPortAttribute</a></b>(3) to query the resulting levels.</p>
<p>When an <b><a href="/docs/linux/man/3-xvsetportattribute/">XvSetPortAttribute</a></b>(3) request is processed, a <b><a href="/docs/linux/man/3-xvportnotify/">XvPortNotify</a></b>(3) event is generated for all clients that have requested notification of port changes using <b><a href="/docs/linux/man/3-xvselectportnotify/">XvSelectPortNotify</a></b>(3).</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>[Success]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvsetportattribute/">XvSetPortAttribute</a></b>(3) completed successfully.</dd> 
<dt>[XvBadExtension]</dt> 
<dd>Returned if the Xv extension is unavailable.</dd> 
<dt>[XvBadAlloc]</dt> 
<dd>Returned if <b><a href="/docs/linux/man/3-xvselectvideonotify/">XvSelectVideoNotify</a></b>(3) failed to allocate memory to process the request.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>[XvBadPort]</dt> 
<dd>Generated if the requested port does not exist.</dd> 
<dt>[XvBadEncoding]</dt> 
<dd>Generated if an encoding is specified that does not exist.</dd> 
<dt>[BadMatch]</dt> 
<dd>Generated if the requested attribute atom does not specify an attribute supported by the adaptor.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xvgetportattribute/">XvGetPortAttribute</a></b>(3), <b><a href="/docs/linux/man/3-xvqueryportattributes/">XvQueryPortAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xvselectportnotify/">XvSelectPortNotify</a></b>(3), <b><a href="/docs/linux/man/3-xvportnotify/">XvPortNotify</a></b>(3)</p>
