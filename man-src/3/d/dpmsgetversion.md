---
title: "dpmsgetversion(3)"
name: "dpmsgetversion"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpmsgetversion/"
description: "DPMSGetVersion – returns the version of the DPMS extension implemented by the X server"
---

<p>DPMSGetVersion – returns the version of the DPMS extension implemented by the X server</p> <h2>SYNOPSIS</h2>
<pre><code>cc [ flag ... ] file ... -lXext [ library ... ]
#include &lt;X11/extensions/dpms.h&gt;
Status DPMSGetVersion
(
      Display *display,
      int *major_version,
      int *minor_version
);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server</dd> 
<dt><i>major_version</i></dt> 
<dd>Specifies the return location for the extension major version</dd> 
<dt><i>minor_version</i></dt> 
<dd>Specifies the return location for the extension minor version</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>DPMSGetVersion</i> function returns the version of the Display Power Management Signaling (DPMS) extension implemented by the X server. It returns a major and minor version number. The major version number will be incremented for protocol incompatible changes, and the minor version number will be incremented for small, upward compatible changes.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>TRUE</dt> 
<dd>The <i>DPMSGetVersion</i> function returns TRUE when the extension is supported and values are returned.</dd> 
<dt>FALSE</dt> 
<dd>The <i>DPMSGetVersion</i> function returns FALSE when the extension is not supported.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dpmscapable/">DPMSCapable</a></b>(3), <b><a href="/docs/linux/man/3-dpmsqueryextension/">DPMSQueryExtension</a></b>(3)</p>
