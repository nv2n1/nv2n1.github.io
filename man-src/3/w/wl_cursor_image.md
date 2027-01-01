---
title: "wl_cursor_image(3)"
name: "wl_cursor_image"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_cursor_image/"
description: "wl_cursor_image"
---

<p>wl_cursor_image</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-cursor.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t width uint32_t height uint32_t hotspot_x uint32_t hotspot_y uint32_t delay</p><h2>Detailed Description</h2>
<p>A still image part of a cursor</p>

<p>Use <b>wl_cursor_image_get_buffer()</b><b> to get the corresponding </b>struct wl_buffer<b> to attach to your </b>struct wl_surface<b>.</b></p> <h2>Field Documentation</h2> <h3>uint32_t wl_cursor_image::delay</h3>
<p>Animation delay to next frame (ms)</p> <h3>uint32_t wl_cursor_image::height</h3>
<p>Actual height</p> <h3>uint32_t wl_cursor_image::hotspot_x</h3>
<p>Hot spot x (must be inside image)</p> <h3>uint32_t wl_cursor_image::hotspot_y</h3>
<p>Hot spot y (must be inside image)</p> <h3>uint32_t wl_cursor_image::width</h3>
<p>Actual width</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
