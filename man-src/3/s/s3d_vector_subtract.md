---
title: "s3d_vector_subtract(3)"
name: "s3d_vector_subtract"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_vector_subtract/"
description: "s3d_vector_subtract – subtract two vectors"
---

<p>s3d_vector_subtract – subtract two vectors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
void s3d_vector_subtract(const float vector1[], const float vector2[], float result_vector[]);</code></pre><h2>DESCRIPTION</h2>
<p>Subtracts vector1 from vector2, writing result into result_vector. All vectors should have the format float[3]. More info on wikipedia. http://en.wikipedia.org/wiki/Vector_(spatial)</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
