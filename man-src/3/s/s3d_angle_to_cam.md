---
title: "s3d_angle_to_cam(3)"
name: "s3d_angle_to_cam"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_angle_to_cam/"
description: "s3d_angle_to_cam – calculate angle between vector and cam"
---

<p>s3d_angle_to_cam – calculate angle between vector and cam</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
float s3d_angle_to_cam(const float obj_pos[], const float cam_pos[], float *angle_rad);</code></pre><h2>DESCRIPTION</h2>
<p>Given obj_pos and cam_pos in the format float[3], angle_rad about which angle the object should be rotated around the y-axis so that it faces the camera. This might become handy if you have some text floating in space and want it to face the camera. http://en.wikipedia.org/wiki/Vector_(spatial)</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
