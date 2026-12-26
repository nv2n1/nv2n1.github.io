---
title: "drmavailable(3)"
name: "drmavailable"
section: "3"
letter: "d"
url: "/docs/linux/man/3-drmavailable/"
description: "drmAvailable – determine whether a DRM kernel driver has been loaded"
---

<p>drmAvailable - determine whether a DRM kernel driver has been loaded</p> <h2>Synopsis</h2>
<pre><code>#include &lt;xf86drm.h&gt;
int drmAvailable(void);</code></pre><h2>Description</h2>
<p><b>drmAvailable</b> allows the caller to determine whether a kernel DRM driver is loaded.</p> <h2>Return Value</h2>
<p><b>drmAvailable</b> returns 1 if a DRM driver is currently loaded. Otherwise 0 is returned.</p> <h2>Reporting Bugs</h2>
<p>Bugs in this function should be reported to &lt;https://gitlab.freedesktop.org/mesa/libdrm/-/issues&gt;</p> <h2>See Also</h2>
<p><b><a href="/docs/linux/man/7-drm/">drm</a></b>(7), <b>drmOpen</b>(3)</p>
