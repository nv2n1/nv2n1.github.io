---
title: "s3dw_surface_new(3)"
name: "s3dw_surface_new"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3dw_surface_new/"
description: "s3dw_surface_new – create a new surface"
---

<p>s3dw_surface_new – create a new surface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3dw.h&gt;
s3dw_surface *s3dw_surface_new(const char *title, float width, float height);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new surface (a new window) with title &quot;title&quot; and dimension &quot;width&quot; x &quot;height&quot;.</p>
<p>See s3dw_surface for information about callbacks which may be defined.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
