---
title: "wayland_egl_window_t(3)"
name: "wayland_egl_window_t"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland_egl_window_t/"
description: "wayland::egl_window_t – Native EGL window."
---

<p>wayland::egl_window_t – Native EGL window.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-egl.hpp&gt;</code></pre><p>Inherits wayland::detail::refcounted_wrapper&lt; wl_egl_window &gt;.</p><h3>Public Member Functions</h3><p>egl_window_t (surface_t const &amp;surface, int width, int height) Create a native egl window for use with eglCreateWindowSurface.</p><h2>Detailed Description</h2>
<p>Native EGL window.</p>
<p><b>Examples</b> <br/> <b>egl.cpp</b>.</p>
<p>Definition at line <b>42</b> of file <b>wayland-egl.hpp</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>wayland::egl_window_t::egl_window_t (<b>surface_t</b> const &amp; surface, int width, int height)</h3>
<p>Create a native egl window for use with eglCreateWindowSurface.</p>
<p><b>Parameters</b></p>
<p><i>surface</i> The Wayland surface to use
<br/>
<i>width</i> Width of the EGL buffer
<br/>
<i>height</i> height of the EGL buffer</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
