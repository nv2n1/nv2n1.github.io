---
title: "s3d_translate(3)"
name: "s3d_translate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_translate/"
description: "s3d_translate – move object to absolute position"
---

<p>s3d_translate – move object to absolute position</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_translate(int object, float x, float y, float z);</code></pre><h2>DESCRIPTION</h2>
<p>Move the object to some position in space. when you create an object, it's always located at 0.0 , 0.0, 0.0.</p>

<p><br/>
<b>Warning</b>
</p><p>Translation is absolute, not relative!</p>
  <pre> s3d_translate(object, 2, 0, 0);
 s3d_translate(object, 4, 0, 0);
 // object will end up at 4,0,0 and not 6,0,0!!</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
