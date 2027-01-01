---
title: "get_rotation_quat(3)"
name: "get_rotation_quat"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_rotation_quat/"
description: "get_rotation_quat – Constructs a quaternion to rotate points around all three axes. Allegro game programming library."
---

<p>get_rotation_quat – Constructs a quaternion to rotate points around all three axes. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_rotation_quat(QUAT *q, float x, float y, float z);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a quaternion that will rotate points around all three axes by the specified amounts (given in binary, 256 degrees to a circle format).</p>
 <h2>SEE ALSO</h2>
<p><b>exquat</b>(3alleg4)</p>
