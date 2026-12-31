---
title: "waffle_gbm_display(3)"
name: "waffle_gbm_display"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_gbm_display/"
description: "waffle_gbm, waffle_gbm_display, waffle_gbm_config, waffle_gbm_context, waffle_gbm_window – Containers for underlying native GBM objects"
---

<p>waffle_gbm, waffle_gbm_display, waffle_gbm_config, waffle_gbm_context, waffle_gbm_window – Containers for underlying native GBM objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle_gbm.h&gt;
struct waffle_gbm_display {
    struct gbm_device *gbm_device;
    EGLDisplay egl_display;
};
struct waffle_gbm_config {
    struct waffle_gbm_display display;
    EGLConfig egl_config;
};
struct waffle_gbm_context {
    struct waffle_gbm_display display;
    EGLContext egl_context;
};
struct waffle_gbm_window {
    struct waffle_gbm_display display;
    struct gbm_surface *gbm_surface;
    EGLSurface egl_surface;
};
    </code></pre><h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7), <b><a href="/docs/linux/man/3-waffle_native/">waffle_native</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
