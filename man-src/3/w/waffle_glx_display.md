---
title: "waffle_glx_display(3)"
name: "waffle_glx_display"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_glx_display/"
description: "waffle_glx, waffle_glx_display, waffle_glx_config, waffle_glx_context, waffle_glx_window – Containers for underlying native GLX objects"
---

<p>waffle_glx, waffle_glx_display, waffle_glx_config, waffle_glx_context, waffle_glx_window – Containers for underlying native GLX objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle_glx.h&gt;
struct waffle_glx_display {
    Display *xlib_display;
};
struct waffle_glx_config {
    Display *xlib_display;
    GLXFBConfig glx_fbconfig;
};
struct waffle_glx_context {
    Display *xlib_display;
    GLXContext glx_context;
};
struct waffle_glx_window {
    Display *xlib_display;
    XID xlib_window;
};
    </code></pre><h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7), <b><a href="/docs/linux/man/3-waffle_native/">waffle_native</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
