---
title: "xosd_monitor(3)"
name: "xosd_monitor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_monitor/"
description: "xosd_monitor – Repositions an xosd object around a specific physical monitor"
---

<p>xosd_monitor – Repositions an xosd object around a specific physical monitor</p> <h2>SYNOPSIS</h2>
<pre><code>int xosd_monitor(xosd * osd, int monitor)</code></pre><h2>DESCRIPTION</h2>
<p>xosd_monitor uses the provided monitor to shift the osd objects position and alignment information</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The on-screen display object to modify the monitor assigned.</dd> 
<dt><i>monitor</i></dt> 
<dd>The monitor to display the on-screen display object on, starting at 1 up to the number of connected monitors.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, -1 otherwise</p> <h2>ERRORS</h2>
<p>If an error occurs, xosd_monitor updates xosd_error, the global error string</p> <h2>AUTHOR</h2>
<p>libXosd team at Western Washington University</p>
