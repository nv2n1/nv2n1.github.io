---
title: "s3dw_handle_key(3)"
name: "s3dw_handle_key"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3dw_handle_key/"
description: "s3dw_handle_key – handle key input on widget"
---

<p>s3dw_handle_key – handle key input on widget</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3dw.h&gt;
int s3dw_handle_key(const struct s3d_evt *event);</code></pre><h2>DESCRIPTION</h2>
<p>This is somehow useful to call in your keyhandler functions if you want to have input-boxes work. ;)</p>
 <pre> // way 1:
 s3d_set_callback(S3D_EVENT_KEY,s3dw_handle_key);
 // way 2:
 ...
 void key(struct s3d_evt *evt)
 {
         s3dw_handle_key(evt);
         ....
         // your own keyhandler code
         ...
 }
 ....
 s3d_set_callback(S3D_EVENT_KEY,key);</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
