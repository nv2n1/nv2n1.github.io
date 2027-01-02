---
title: "xosd_set_vertical_offset(3)"
name: "xosd_set_vertical_offset"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_set_vertical_offset/"
description: "xosd_set_vertical_offset – Change the offset of the XOSD window"
---

<p>xosd_set_vertical_offset – Change the offset of the XOSD window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_set_vertical_offset (xosd* osd, int offset);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_set_vertical_offset</b> changes the number of pixels the XOSD window is offset from the top or bottom of the screen. This is normally set to a value such as 48 to avoid desktop-panels, such as those provided by GNOME or KDE.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The on-screen display object to act on.</dd> 
<dt><i>offset</i></dt> 
<dd>Offset from the top or bottom of the screen, in pixels.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a zero is returned. On error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>xosd_init</b>(3), <b>xosd_set_pos</b>(3).</p>
