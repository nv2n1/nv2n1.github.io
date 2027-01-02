---
title: "s3dw_input_new(3)"
name: "s3dw_input_new"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3dw_input_new/"
description: "s3dw_input_new – create a new input in the surface"
---

<p>s3dw_input_new – create a new input in the surface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3dw.h&gt;
s3dw_input *s3dw_input_new(const s3dw_surface *surface, float width, float posx, float posy);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new input-box on the surface with a input width of &quot;width&quot;, the upper left corner at (posx,posy) on the surface. The input-box is empty on creation and can be change with s3dw_input_change_text, and received with s3dw_input_gettext</p>
<p>See s3dw_input for information about callbacks which may be defined.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
