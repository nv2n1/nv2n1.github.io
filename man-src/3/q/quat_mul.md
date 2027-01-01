---
title: "quat_mul(3)"
name: "quat_mul"
section: "3"
letter: "q"
url: "/docs/linux/man/3-quat_mul/"
description: "quat_mul – Multiplies two quaternions. Allegro game programming library."
---

<p>quat_mul – Multiplies two quaternions. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void quat_mul(const QUAT *p, const QUAT *q, QUAT *out);</code></pre><h2>DESCRIPTION</h2>
<p>Multiplies two quaternions, storing the result in out. The resulting quaternion will have the same effect as the combination of p and q, ie. when applied to a point, (point * out) = ((point * p) * q). Any number of rotations can be concatenated in this way. Note that quaternion multiplication is not commutative, ie. quat_mul(p, q) != quat_mul(q, p).</p>
