---
title: "xosd_set_pos(3)"
name: "xosd_set_pos"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_set_pos/"
description: "xosd_set_pos – Change the position of the XOSD window"
---

<p>xosd_set_pos – Change the position of the XOSD window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_set_pos (xosd* osd, xosd_pos pos);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_set_pos</b> changes the position of the XOSD window, which was initially set when <b>xosd_init</b>(3) was called.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The on-screen display object to act on.</dd> 
<dt><i>pos</i></dt> 
<dd>One of <b>XOSD_top</b> or <b>XOSD_bottom</b> (for the top or the bottom of the screen respectively).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a zero is returned. On error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>xosd_init</b>(3), <b>xosd_set_offset</b>(3).</p>
