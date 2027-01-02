---
title: "s3d_clone(3)"
name: "s3d_clone"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_clone/"
description: "s3d_clone – clone object"
---

<p>s3d_clone – clone object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_clone(int oid);</code></pre><h2>DESCRIPTION</h2>
<p>Clones an already existing object. They get just look the same as the parent-object and will change when the parent-object changes. Cloning especially makes sense if you want to use the same object a lot of times. Move and transform is independent from the parent. The function returns the children object id.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
