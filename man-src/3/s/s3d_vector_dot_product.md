---
title: "s3d_vector_dot_product(3)"
name: "s3d_vector_dot_product"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_vector_dot_product/"
description: "s3d_vector_dot_product – calculate dot product of two vectors"
---

<p>s3d_vector_dot_product – calculate dot product of two vectors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
float s3d_vector_dot_product(const float vector1[], const float vector2[]);</code></pre><h2>DESCRIPTION</h2>
<p>Calculates and returns the dot product of vector1 and vector2. All vectors should have the format float[3]. More info on wikipedia. http://en.wikipedia.org/wiki/Vector_(spatial)</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
