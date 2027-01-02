---
title: "s3dw_object_info(3)"
name: "s3dw_object_info"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3dw_object_info/"
description: "s3dw_object_info – handle object info events"
---

<p>s3dw_object_info – handle object info events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3dw.h&gt;
int s3dw_object_info(struct s3d_evt *event);</code></pre><h2>DESCRIPTION</h2>
<p>This can be used to let s3dw handle S3D_EVENT_OBJ_INFO-events. With this, s3dw can consider the camera position and makes things like following the camera possible.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
