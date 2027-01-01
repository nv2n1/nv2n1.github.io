---
title: "wl_cursor(3)"
name: "wl_cursor"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_cursor/"
description: "wl_cursor"
---

<p>wl_cursor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-cursor.h&gt;</code></pre><h3>Data Fields</h3><p>unsigned int image_count struct wl_cursor_image ** images char * name</p><h2>Detailed Description</h2>
<p>A cursor, as returned by <b>wl_cursor_theme_get_cursor()</b><b></b></p> <h2>Field Documentation</h2> <h3>unsigned int wl_cursor::image_count</h3>
<p>How many images there are in this cursor’s animation</p> <h3>struct <b>wl_cursor_image</b>** wl_cursor::images</h3>
<p>The array of still images composing this animation</p> <h3>char* wl_cursor::name</h3>
<p>The name of this cursor</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
