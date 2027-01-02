---
title: "s3d_draw_string(3)"
name: "s3d_draw_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_draw_string/"
description: "s3d_draw_string – draw a simple string"
---

<p>s3d_draw_string – draw a simple string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_draw_string(const char *str, float *xlen);</code></pre><h2>DESCRIPTION</h2>
<p>Renders the string str with in Truetype format with the height 1, returns the length of the rendered string in *xlen (or set len=NULL to disable this).</p>
 <pre> char str=&quot;hello world!&quot;;
 float len;
 s3d_select_font(&quot;vera&quot;);
 s3d_draw_string(str, len);
 // not interested in the length? do that: s3d_draw_string(str, NULL);</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
