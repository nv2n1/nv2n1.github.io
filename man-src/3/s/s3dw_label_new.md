---
title: "s3dw_label_new(3)"
name: "s3dw_label_new"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3dw_label_new/"
description: "s3dw_label_new – create a new label in the surface"
---

<p>s3dw_label_new – create a new label in the surface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3dw.h&gt;
s3dw_label *s3dw_label_new(const s3dw_surface *surface, const char *text, float posx, float posy);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new label on the surface, with &quot;text&quot; written on it and the upper left corner at (posx,posy) on the surface.</p>
<p>See s3dw_label for information about callbacks which may be defined.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
