---
title: "s3dw_getroot(3)"
name: "s3dw_getroot"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3dw_getroot/"
description: "s3dw_getroot – get the root"
---

<p>s3dw_getroot – get the root</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3dw.h&gt;
s3dw_widget *s3dw_getroot(void);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the root-widget, which holds all the surfaces. E.g. if you want to move all widgets at once, adjust the root-widgets x,y,z and use s3dw_moveit()</p>
 <pre> s3dw_widget *root = s3dw_getroot();
 // move widget center to (0,5,0). upon creation, it's centered at (0,0,0),
 // so this might move it up
 root-&gt;x=0;
 root-&gt;y=5;
 root-&gt;z=0;
 s3dw_moveit(root);</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
