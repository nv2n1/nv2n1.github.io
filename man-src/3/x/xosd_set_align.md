---
title: "xosd_set_align(3)"
name: "xosd_set_align"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_set_align/"
description: "xosd_set_align – Change the alignment of the XOSD window"
---

<p>xosd_set_align – Change the alignment of the XOSD window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_set_align (xosd* osd, xosd_align align);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_set_align</b> changes the alignment of the XOSD window, which is left aligned by default.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The on-screen display object to act on.</dd> 
<dt><i>pos</i></dt> 
<dd>One of <b>XOSD_left</b> , <b>XOSD_center</b> or <b>XOSD_right</b> (for the left, center or right of the screen respectively).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a zero is returned. On error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>xosd_init</b>(3), <b>xosd_set_offset</b>(3), <b>xosd_set_pos</b>(3), <b>xosd</b>(3).</p>
