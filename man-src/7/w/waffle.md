---
title: "waffle(7)"
name: "waffle"
section: "7"
letter: "w"
url: "/docs/linux/man/7-waffle/"
description: "waffle – a library for selecting an OpenGL API and window system at runtime"
---

<p>waffle – a library for selecting an OpenGL API and window system at runtime</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
Link with -lwaffle-1.
    </code></pre><h2>DESCRIPTION</h2>
<p>Waffle is a cross-platform library that allows one to defer selection of an OpenGL API and of window system until runtime. For example, on Linux, Waffle enables an application to select X11/EGL with an OpenGL 3.3 core profile, Wayland with OpenGL ES2, and other window system / API combinations.</p>
<p>Waffle's immediate goal is to enable <b>Piglit</b>[1], <b>Mesa</b>[2]'s OpenGL test suite, to test multiple OpenGL flavors in a cross-platform way, and to allow each Piglit test to choose its OpenGL API and window system at runtime. A future goal is to enable the ability to record, with another tool such as <b>APITrace</b>[3], an application's OpenGL calls on one operating system or window system, and then replay that trace on a different system.</p>
<p><b>waffle</b>[4]'s website.</p> <h2>EXAMPLES</h2>
<p>Your distribution should have installed example source code that demonstrates how to use waffle at /usr/share/doc/waffle-${version}/examples. You can also find <b>examples</b>[5] in Waffle's source repository.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p>Website: https://waffle.freedesktop.org/</p>
<p>Source: https://gitlab.freedesktop.org/mesa/waffle</p>

<p><b><a href="/docs/linux/man/7-waffle_feature_test_macros/">waffle_feature_test_macros</a></b>(7)</p>

<p><b><a href="/docs/linux/man/3-waffle_attrib_list/">waffle_attrib_list</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_config/">waffle_config</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_context/">waffle_context</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_display/">waffle_display</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_dl/">waffle_dl</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_enum/">waffle_enum</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_error/">waffle_error</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_gbm/">waffle_gbm</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_get_proc_address/">waffle_get_proc_address</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_glx/">waffle_glx</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_init/">waffle_init</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_is_extension_in_string/">waffle_is_extension_in_string</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_make_current/">waffle_make_current</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_native/">waffle_native</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_wayland/">waffle_wayland</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_window/">waffle_window</a></b>(3),</p>
<p><b><a href="/docs/linux/man/3-waffle_x11_egl/">waffle_x11_egl</a></b>(3)</p>
<p><b><a href="/docs/linux/man/1-wflinfo/">wflinfo</a></b>(1),</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Piglit</dd>
</dl>
<p>http://piglit.freedesktop.org</p>
<dl> 
<dt> 2.</dt> 
<dd>Mesa</dd>
</dl>
<p>http://mesa3d.org</p>
<dl> 
<dt> 3.</dt> 
<dd>APITrace</dd>
</dl>
<p>http://github.com/apitrace/apitrace#readme</p>
<dl> 
<dt> 4.</dt> 
<dd>waffle</dd>
</dl>
<p>https://waffle.freedesktop.org</p>
<dl> 
<dt> 5.</dt> 
<dd>examples</dd>
</dl>
<p>https://gitlab.freedesktop.org/mesa/waffle/tree/master/examples</p>
