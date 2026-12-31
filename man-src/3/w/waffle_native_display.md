---
title: "waffle_native_display(3)"
name: "waffle_native_display"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_native_display/"
description: "waffle_native, waffle_native_display, waffle_native_config, waffle_native_context, waffle_native_window – Containers for underlying native objects"
---

<p>waffle_native, waffle_native_display, waffle_native_config, waffle_native_context, waffle_native_window – Containers for underlying native objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
union waffle_native_display {
    struct waffle_gbm_display *gbm;
    struct waffle_glx_display *glx;
    struct waffle_wayland_display *wayland;
    struct waffle_x11_egl_display *x11_egl;
};
union waffle_native_config {
    struct waffle_gbm_config *gbm;
    struct waffle_glx_config *glx;
    struct waffle_wayland_config *wayland;
    struct waffle_x11_egl_config *x11_egl;
};
union waffle_native_context {
    struct waffle_gbm_context *gbm;
    struct waffle_glx_context *glx;
    struct waffle_wayland_context *wayland;
    struct waffle_x11_egl_context *x11_egl;
};
union waffle_native_window {
    struct waffle_gbm_window *gbm;
    struct waffle_glx_window *glx;
    struct waffle_wayland_window *wayland;
    struct waffle_x11_egl_window *x11_egl;
};
    </code></pre><h2>DESCRIPTION</h2>
<p>Each of the <b>waffle_${obj}_get_native()</b> functions returns a correspondingly named <b>union waffle_native_${obj}*</b>. For example, <b>waffle_window_get_native()</b> returns <b>union waffle_native_window*</b></p>
<p>For each platform, the header &lt;waffle_${platform}.h&gt; defines the native container structs. For example, &lt;waffle_glx.h&gt; defines the structs <b>waffle_glx_${obj}</b>.</p>
<p>Observerve that native container structs are not defined for all platforms that waffle supports. In particular, waffle supports Android (<b>WAFFLE_PLATFORM_ANDROID</b>) and MacOS via CGL (<b>WAFFLE_PLATFORM_CGL</b>), but no container structs are defined for those platforms. Presently, waffle does not expose the native objects for those platforms due to implementation difficulties.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7), <b><a href="/docs/linux/man/3-waffle_gbm/">waffle_gbm</a></b>(3), <b><a href="/docs/linux/man/3-waffle_glx/">waffle_glx</a></b>(3), <b><a href="/docs/linux/man/3-waffle_wayland/">waffle_wayland</a></b>(3), <b><a href="/docs/linux/man/3-waffle_x11_egl/">waffle_x11_egl</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
