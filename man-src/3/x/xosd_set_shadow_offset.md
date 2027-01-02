---
title: "xosd_set_shadow_offset(3)"
name: "xosd_set_shadow_offset"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_set_shadow_offset/"
description: "xosd_set_shadow_offset – Change the shadow-offset of the XOSD window"
---

<p>xosd_set_shadow_offset – Change the shadow-offset of the XOSD window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_set_shadow_offset (xosd* osd, int shadow_offset);</code></pre><h2>DESCRIPTION</h2>
<p>To increase readability (and 'cos it looks cool) a black shadow is drawn beneath the main XOSD window. <b>xosd_set_shadow_offset</b> changes the size of this shadow by altering how many pixels the shadow is offset (to the bottom-right) from the main display. One to four pixels usually is sufficient to get a good effect.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The on-screen display object to act on.</dd> 
<dt><i>shadow_offset</i></dt> 
<dd>Offset of black shadow from main text, in pixels.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a zero is returned. On error, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b>xosd_init</b>(3), <b>xosd_display</b>(3).</p>
