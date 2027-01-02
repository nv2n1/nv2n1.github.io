---
title: "s3d_push_textures(3)"
name: "s3d_push_textures"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_push_textures/"
description: "s3d_push_textures – push many textures"
---

<p>s3d_push_textures – push many textures</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_push_textures(int object, const uint16_t *tbuf, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>As for vertices, you can push arrays of textures on the texture stack to have greater performance. The tbuf should contain n texture sizes which consist of 2 uint16_t values for width and height for each texture.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
