---
title: "xosd_set_horizontal_offset(3)"
name: "xosd_set_horizontal_offset"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_set_horizontal_offset/"
description: "xosd_set_horizontal_offset – Change the indent of the XOSD window"
---

<p>xosd_set_horizontal_offset – Change the indent of the XOSD window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_set_horizontal_offset (xosd* osd, int offset);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_set_horizontal_offset</b> changes the number of pixels the XOSD window is indent from the left of the screen.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The on-screen display object to act on.</dd> 
<dt><i>offset</i></dt> 
<dd>Indent from the left of the screen, in pixels.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a zero is returned. On error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>xosd_create</b>(3), <b>xosd_set_align</b>(3).</p>
