---
title: "s3d_select_font(3)"
name: "s3d_select_font"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_select_font/"
description: "s3d_select_font – select font"
---

<p>s3d_select_font – select font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_select_font(const char *mask);</code></pre><h2>DESCRIPTION</h2>
<p>This selects a font for the s3d_draw_string() function.</p>

<p><br/>
<b>Warning</b>
</p><p>Of course, you won't forget to toggle it visible, won't you?</p>
  <pre> s3d_select_font(&quot;vera&quot;); // will use the vera font face</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
