---
title: "xosd_uninit(3)"
name: "xosd_uninit"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_uninit/"
description: "xosd_uninit – Destroy a XOSD window"
---

<p>xosd_uninit – Destroy a XOSD window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_uninit (xosd* osd);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_uninit</b> destroys an existing <i>xosd</i> window, freeing the memory.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The on-screen display object to act on.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a zero is returned. On error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>xosd_init</b>(3).</p>
