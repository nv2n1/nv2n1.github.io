---
title: "waffle_x11_egl_display(3)"
name: "waffle_x11_egl_display"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_x11_egl_display/"
description: "waffle_x11_egl, waffle_x11_egl_display, waffle_x11_egl_config, waffle_x11_egl_context, waffle_x11_egl_window – Containers for underlying native X11/EGL objects"
---

<p>waffle_x11_egl, waffle_x11_egl_display, waffle_x11_egl_config, waffle_x11_egl_context, waffle_x11_egl_window – Containers for underlying native X11/EGL objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle_x11_egl.h&gt;
struct waffle_x11_egl_display {
    Display *xlib_display;
    EGLDisplay egl_display;
};
struct waffle_x11_egl_config {
    struct waffle_x11_egl_display display;
    EGLConfig egl_config;
};
struct waffle_x11_egl_context {
    struct waffle_x11_egl_display display;
    EGLContext egl_context;
};
struct waffle_x11_egl_window {
    struct waffle_x11_egl_display display;
    XID xlib_window;
    EGLSurface egl_surface;
};
    </code></pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7), <b><a href="/docs/linux/man/3-waffle_native/">waffle_native</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
