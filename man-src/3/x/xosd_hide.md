---
title: "xosd_hide(3)"
name: "xosd_hide"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_hide/"
description: "xosd_hide – hide the XOSD window"
---

<p>xosd_hide – hide the XOSD window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_hide (xosd* osd);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_hide</b> hides (unmaps) the <i>xosd</i> window. Call <b>xosd_show</b>(3) to make the window visible again.</p>
<p>When <b>xosd_display</b><i>(3)</i> is called data will be shown until the pre-set time has elapsed. By calling <b>xosd_hide</b> the window is prematurely removed from the display.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The on-screen display object to act on.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a zero is returned. On error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>xosd_init</b>(3), <b>xosd_display</b>(3), <b>xosd_show</b>(3).</p>
