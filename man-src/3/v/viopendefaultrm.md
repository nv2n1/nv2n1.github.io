---
title: "viOpenDefaultRM(3)"
name: "viopendefaultrm"
section: "3"
letter: "v"
url: "/docs/linux/man/3-viopendefaultrm/"
description: "viOpenDefaultRM – Create and return a handle to the default VISA resource manager"
---

<p>viOpenDefaultRM – Create and return a handle to the default VISA resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;visa.h&gt;
ViStatus viOpenDefaultRM(ViSession *resource_manager);</code></pre><h2>DESCRIPTION</h2>
<p>This function creates a new handle referencing the default VISA resource manager, and stores it at the address given by the <i>resource_manager</i> parameter. This handle can then be used to find and open instruments or instrument buses. This is typically the first function invoked by client applications.</p>
<p>When the handle is no longer needed, it should be closed using the <b>viClose()</b> function.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>VI_SUCCESS</b> is returned, and the new handle is stored at the given address.</p>
<p>On failure, an error code is returned, and the new handle initialized to <b>VI_NULL.</b></p> <h2>SEE ALSO</h2>
<p><b>viClose(3visa)</b>, <b>viFindRsrc(3visa)</b>, <b>viOpen(3visa)</b>, <b>visa(7visa)</b></p>
