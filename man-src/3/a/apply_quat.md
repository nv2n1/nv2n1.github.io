---
title: "apply_quat(3)"
name: "apply_quat"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apply_quat/"
description: "apply_quat – Multiplies a point by a quaternion. Allegro game programming library."
---

<p>apply_quat – Multiplies a point by a quaternion. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void apply_quat(const QUAT *q, float x, y, z, *xout, *yout, *zout);</code></pre><h2>DESCRIPTION</h2>
<p>Multiplies the point (x, y, z) by the quaternion q, storing the result in (*xout, *yout, *zout). This is quite a bit slower than apply_matrix_f(), so only use it to translate a few points. If you have many points, it is much more efficient to call quat_to_matrix() and then use apply_matrix_f().</p>
