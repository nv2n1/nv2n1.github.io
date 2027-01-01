---
title: "allegro_icon(3)"
name: "allegro_icon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_icon/"
description: "allegro_icon – Pointer to the Allegro X11 icon."
---

<p>allegro_icon – Pointer to the Allegro X11 icon.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern void *allegro_icon;</code></pre><h2>DESCRIPTION</h2>
<p>This is a pointer to the Allegro X11 icon, which is in the format of standard .xpm bitmap data. You do not normally have to bother with this at all: you can use the xfixicon.sh utility from the tools/x11 directory to convert a true colour bitmap to a C file that you only need to link with your own code to set the icon.</p>
