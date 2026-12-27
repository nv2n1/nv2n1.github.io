---
title: "closefrom(3)"
name: "closefrom"
section: "3"
letter: "c"
url: "/docs/linux/man/3-closefrom/"
description: "closefrom – delete open file descriptors"
---

<p><code>closefrom</code> – delete open file descriptors</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt; (See libbsd(7) for include usage.)
void
closefrom(int lowfd);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>closefrom</code>() system call deletes all open file descriptors greater than or equal to <var>lowfd</var> from the per-process object reference table. Any errors encountered while closing file descriptors are ignored.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-close/">close</a>(2)</p> <h2>STANDARDS</h2>
<p><code>closefrom</code>() is a BSD and Solaris extension.</p> <h2>HISTORY</h2>
<p>The <code>closefrom</code>() function first appeared in Solaris 9, OpenBSD 3.5, DragonFly 1.2, NetBSD 3.0, FreeBSD 8.0 and glibc 2.34.</p>
