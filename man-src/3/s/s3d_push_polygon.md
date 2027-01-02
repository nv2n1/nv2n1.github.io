---
title: "s3d_push_polygon(3)"
name: "s3d_push_polygon"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_push_polygon/"
description: "s3d_push_polygon – push polygon"
---

<p>s3d_push_polygon – push polygon</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_push_polygon(int object, uint32_t v1, uint32_t v2, uint32_t v3, uint32_t material);</code></pre><h2>DESCRIPTION</h2>
<p>Push one polygon on the polygon stack of the object. It takes 3 vertex-index numbers and one material material-index-no. as argument.</p>
 <pre> int oid = s3d_new_object();   // create a new object
 s3d_push_vertex(oid, 0.0, 0.0, 0.0);
 s3d_push_vertex(oid, 0.0, 1.0, 0.0);
 s3d_push_vertex(oid, 1.0, 0.0, 0.0);
 s3d_push_material(oid, 0.3, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0);
 s3d_push_polygon(oid, 0, 1, 2, 0);
 // this will create a red polygon</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
