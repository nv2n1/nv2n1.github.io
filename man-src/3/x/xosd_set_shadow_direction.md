---
title: "xosd_set_shadow_direction(3)"
name: "xosd_set_shadow_direction"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_set_shadow_direction/"
description: "xosd_set_shadow_direction – Set the direction of the shadow of the XODS window"
---

<p>xosd_set_shadow_direction – Set the direction of the shadow of the XODS window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_set_pos (xosd* osd, shadow_direction int xosd_set_shadow_direction(xosd *osd, int shadow_direction)</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_set_shadow_direction</b> changes the direction of the XOSD shadow from 0 to 7, 0 being upwards and rotating clockwise. The default direction is 3.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The on-screen display object ot act on.</dd> 
<dt><i>shadow_direction</i></dt> 
<dd>Integer value from 0 to 7.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On a success, a zero is returned. On error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>xosd_set_shadow_offset</b>(3xosd)</p>
