---
title: "s3dw_handle_click(3)"
name: "s3dw_handle_click"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3dw_handle_click/"
description: "s3dw_handle_click – handle click on widget"
---

<p>s3dw_handle_click – handle click on widget</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3dw.h&gt;
int s3dw_handle_click(const struct s3d_evt *event);</code></pre><h2>DESCRIPTION</h2>
<p>If you want your widgets on mouseclicks (believe me, you want that), you have to call this either in your clickhandler-function or specify it itself as the clickhandler.</p>
 <pre> // way 1:
 s3d_set_callback(S3D_EVENT_OBJ_CLICK,s3dw_handle_click);
 // way 2:
 ...
 void click(struct s3d_evt *evt)
 {
         s3dw_handle_click(evt);
         ....
         // your own clickhandler code
         ...
 }
 ....
 s3d_set_callback(S3D_EVENT_OBJ_CLICK,click);</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
