---
title: "get_z_rotate_quat(3)"
name: "get_z_rotate_quat"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_z_rotate_quat/"
description: "get_x_rotate_quat, get_y_rotate_quat, get_z_rotate_quat – Construct axis rotation quaternions. Allegro game programming library."
---

<p>get_x_rotate_quat, get_y_rotate_quat, get_z_rotate_quat – Construct axis rotation quaternions. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_x_rotate_quat(QUAT *q, float r);
void get_y_rotate_quat(QUAT *q, float r);
void get_z_rotate_quat(QUAT *q, float r);</code></pre><h2>DESCRIPTION</h2>
<p>Construct axis rotation quaternions, storing them in q. When applied to a point, these quaternions will rotate it about the relevant axis by the specified angle (given in binary, 256 degrees to a circle format).</p>
