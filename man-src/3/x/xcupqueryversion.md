---
title: "xcupqueryversion(3)"
name: "xcupqueryversion"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcupqueryversion/"
description: "XcupQueryVersion – Returns TOG-CUP protocol version supported by the X server"
---

<p>XcupQueryVersion – Returns TOG-CUP protocol version supported by the X server</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXext [ library ... ]
#include &lt;X11/extensions/Xcup.h&gt;
Status XcupQueryVersion(Display *display,
int *major_version_return, int *minor_version_return);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd> 
<dt><i>major_version_return</i></dt> 
<dd>Returns the major version supported by the server</dd> 
<dt><i>minor_version_return</i></dt> 
<dd>Returns the minor version supported by the server</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XcupQueryVersion</i> sets <i>major_version_return</i> and <i>minor_version_return</i> to the major and minor TOG-CUP protocol version supported by the server. If the TOG-CUP library is compatible with the version returned by the server, it returns nonzero. If the server does not support the TOG-CUP extension, or if there was an error during communications with the server, or if the server and library protocol versions are incompatible, it returns zero. No other Xcup functions may be called before this function. If a client violates this rule, the effects of all subsequent Xcup calls that it makes are undefined.</p>
<p>To get the list of reserved colormap entries, use <i>XcupGetReservedColormapEntries.</i></p>
<p>To allocate one or more read-only color cells with RGB values, use <i>XcupStoreColors.</i></p> <h2>SEE ALSO</h2>
<p><b>XcupGetReservedColormapEntries</b>(3Xext), <b>XcupStoreColors</b>(3Xext), <br/> <i>Colormap Utilization Policy and Extension</i></p>
