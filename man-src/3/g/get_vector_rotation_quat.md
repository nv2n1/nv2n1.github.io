---
title: "get_vector_rotation_quat(3)"
name: "get_vector_rotation_quat"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_vector_rotation_quat/"
description: "get_vector_rotation_quat – Constructs a quaternion to rotate points around a vector. Allegro game programming library."
---

<p>get_vector_rotation_quat – Constructs a quaternion to rotate points around a vector. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_vector_rotation_quat(QUAT *q, float x, y, z, float a);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a quaternion that will rotate points around the specified x,y,z vector by the specified angle (given in binary, 256 degrees to a circle format).</p>
