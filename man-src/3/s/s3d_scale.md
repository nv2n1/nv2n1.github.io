---
title: "s3d_scale(3)"
name: "s3d_scale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_scale/"
description: "s3d_scale – scale object"
---

<p>s3d_scale – scale object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_scale(int object, float s);</code></pre><h2>DESCRIPTION</h2>
<p>Scales the object. about factor s. s=1 will be the original size, -1 will mirror it.</p>

<p><br/>
<b>Warning</b>
</p><p>s=0 is forbidden and will be ignored! s3d_scale is also absolute, not relative!</p>
 <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
