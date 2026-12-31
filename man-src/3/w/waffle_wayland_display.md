---
title: "waffle_wayland_display(3)"
name: "waffle_wayland_display"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_wayland_display/"
description: "waffle_wayland, waffle_wayland_display, waffle_wayland_config, waffle_wayland_context, waffle_wayland_window – Containers for underlying native Wayland objects"
---

<p>waffle_wayland, waffle_wayland_display, waffle_wayland_config, waffle_wayland_context, waffle_wayland_window – Containers for underlying native Wayland objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle_wayland.h&gt;
struct waffle_wayland_display {
    struct wl_display *wl_display;
    struct wl_compositor *wl_compositor;
    // DEPRECATED: wl_shell will be NULL when compositor does not support the
    // old wl_shell protocol
    struct wl_shell *wl_shell;
    EGLDisplay egl_display;
    // xdg_shell introduced with 1.7. Will be NULL when compositor does not
    // support the new xdg-shell protocol
    struct xdg_wm_base *xdg_shell;
};
struct waffle_wayland_config {
    struct waffle_wayland_display display;
    EGLConfig egl_config;
};
struct waffle_wayland_context {
    struct waffle_wayland_display display;
    EGLContext egl_context;
};
struct waffle_wayland_window {
    struct waffle_wayland_display display;
    struct wl_surface *wl_surface;
    // DEPRECATED: wl_shell_surface will be NULL when compositor does not
    // support the old wl_shell protocol
    struct wl_shell_surface *wl_shell_surface;
    struct wl_egl_window *wl_window;
    EGLSurface egl_surface;
    // xdg_surface and xdg_toplevel introduced with 1.7. Will be NULL when
    // compositor does not support the new xdg-shell protocol
    struct xdg_surface *xdg_surface;
    struct xdg_toplevel *xdg_toplevel;
};
    </code></pre><h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7), <b><a href="/docs/linux/man/3-waffle_native/">waffle_native</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
