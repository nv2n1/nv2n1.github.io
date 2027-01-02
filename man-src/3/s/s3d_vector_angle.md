---
title: "s3d_vector_angle(3)"
name: "s3d_vector_angle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_vector_angle/"
description: "s3d_vector_angle – calculate angle between two vectors"
---

<p>s3d_vector_angle – calculate angle between two vectors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
float s3d_vector_angle(const float vector1[], const float vector2[]);</code></pre><h2>DESCRIPTION</h2>
<p>Calculates and returns the angle between vector1 and vector2. Please note that the resulting angle is between 0 and PI, therefore not covering the whole period! To convert in degrees just do result*180/M_PI. All vectors should have the format float[3]. More info on wikipedia. http://en.wikipedia.org/wiki/Vector_(spatial)</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
