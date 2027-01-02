---
title: "s3d_mainloop(3)"
name: "s3d_mainloop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_mainloop/"
description: "s3d_mainloop – set mainloop of program"
---

<p>s3d_mainloop – set mainloop of program</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_mainloop(void(*)(void) f);</code></pre><h2>DESCRIPTION</h2>
<p>Takes a function as argument. It will loop this function until a quit-event is received. You can pass NULL if you have no function to be looped, but its better to sleep some time if you have nothing to do anyway to save cpu-time.</p>
 <pre> void mainloop(void)
 {
         usleep(1000); // sleep 1 ms in every cycle
 }
 ...
 s3d_mainloop(mainloop());</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
