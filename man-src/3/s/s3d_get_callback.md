---
title: "s3d_get_callback(3)"
name: "s3d_get_callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_get_callback/"
description: "s3d_get_callback – get callback of event"
---

<p>s3d_get_callback – get callback of event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
s3d_cb s3d_get_callback(uint8_t event);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the Callback-function of the event.</p>
 <pre> struct s3d_evt e;
 ...
 s3d_get_callback(S3D_EVENT_KEY)(e);
 // will call the key-handling function with argument e.</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
