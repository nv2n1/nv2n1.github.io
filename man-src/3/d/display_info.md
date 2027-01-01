---
title: "display_info(3)"
name: "display_info"
section: "3"
letter: "d"
url: "/docs/linux/man/3-display_info/"
description: "display_info – displays information about the current display using the libxosd library"
---

<p>display_info – displays information about the current display using the libxosd library</p> <h2>SYNOPSIS</h2>
<pre><code>int display_info()</code></pre><h2>DESCRIPTION</h2>
<p><b>display_info</b> retrieves the specifications of the screens on the X11 connection and displays them on screen. Like <b><a href="/docs/linux/man/1-osd_cat/">osd_cat</a></b>(1xosd), <b>display_info</b> is a tool to be used on its own, and it will display the number of each monitor as well as the resolution of that monitor in the corner.</p> <h2>ARGUMENTS</h2>
<p>Takes no arguments</p> <h2>RETURN VALUE</h2>
<p>returns 0 on success, -1 otherwise</p> <h2>AUTHOR</h2>
<p>libXosd team at Western Washington University</p>
