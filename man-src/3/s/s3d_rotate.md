---
title: "s3d_rotate(3)"
name: "s3d_rotate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_rotate/"
description: "s3d_rotate – rotate object"
---

<p>s3d_rotate – rotate object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_rotate(int object, float x, float y, float z);</code></pre><h2>DESCRIPTION</h2>
<p>Rotate an object around the x, y and z-axis respectively. x,y,z may have values between [0,360] degrees.</p>
<p>You will usually only rotate around one axis, leaving the unused fields on 0, I guess. If you want to rotate around more than one axis, please note: The order of the rotation applies is y-axis, x-axis, and then z-axis. You can think of it as the earth position coordinates: x is the longitude, y is the latitude, and z is the rotation at this point of the earth around your bodies axis. (I wonder if that makes it any clearer ;)</p>

<p><br/>
<b>Warning</b>
</p><p>Rotate is absolute, not relative!</p>
  <pre> s3d_rotate(object, 90,  0, 0);
 s3d_rotate(object, 180, 0, 0);
 // object will be rotated 180 degrees around the x-axis, not 270 degress!</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
