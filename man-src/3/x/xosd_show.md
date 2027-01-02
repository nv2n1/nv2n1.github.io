---
title: "xosd_show(3)"
name: "xosd_show"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_show/"
description: "xosd_show – make the XOSD window visible"
---

<p>xosd_show – make the XOSD window visible</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_show (xosd* osd);</code></pre><h2>DESCRIPTION</h2>
<p>Call <b>xosd_show</b> to redisplay the data that has been previously displayed using <b>xosd_display</b><i>(3).</i></p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The on-screen display object to act on.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a zero is returned. On error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>xosd_init</b>(3), <b>xosd_display</b>(3), <b>xosd_hide</b>(3).</p>
