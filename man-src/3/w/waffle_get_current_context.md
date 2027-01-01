---
title: "waffle_get_current_context(3)"
name: "waffle_get_current_context"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_get_current_context/"
description: "waffle_make_current, waffle_get_current_display, waffle_get_current_window, waffle_get_current_context – set and get resources current to the thread"
---

<p>waffle_make_current, waffle_get_current_display, waffle_get_current_window, waffle_get_current_context – set and get resources current to the thread</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
      
bool waffle_make_current(struct waffle_display *display, struct waffle_window *window, struct waffle_context *context);
struct waffle_display *waffle_get_current_display(void);
struct waffle_window *waffle_get_current_window(void);
struct waffle_context *waffle_get_current_context(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>waffle_make_current()</b></p>
<p>Bind the given <i>window</i> and <i>context</i> for rendering on the current thread. <i>window</i> and <i>context</i> must both have been created on the given <i>display</i>. To unbind the current context without binding a new one, set <i>window</i> and <i>context</i> to <b>NULL</b>.</p><p>This function is analogous to <b>glXMakeCurrent</b>(3), <b>eglMakeCurrent</b>(3), and <b>[NSOpenGLContext makeCurrentContext]</b>.</p> <p><b>waffle_get_current_display()</b></p>
<p>Get the display bound to the current thread, as previously bound by <b>waffle_make_current()</b>. If no display is bound, then return NULL.</p><p>This function is analogous to <b>glXGetCurrentDisplay</b>(3) and <b>eglGetCurrentDisplay</b>(3).</p> <p><b>waffle_get_current_window()</b></p>
<p>Get the window bound to the current thread, as previously bound by <b>waffle_make_current()</b>. If no window is bound, then return NULL.</p><p>This function is analogous to <b>glXGetCurrentDrawable</b>(3) and <b>eglGetCurrentSurface</b>(3).</p> <p><b>waffle_get_current_context()</b></p>
<p>Get the context bound to the current thread, as previously bound by <b>waffle_make_current()</b>. If no context is bound, then return NULL.</p><p>This function is analogous to <b>glXGetCurrentContext</b>(3) and <b>eglGetCurrentContext</b>(3).</p> <h2>RETURN VALUE</h2>
<p>Functions whose return type is <b>bool</b> return true on success and false on failure. Functions whose return type is a pointer return <b>NULL</b> on failure. Use <b><a href="/docs/linux/man/3-waffle_error_get_info/">waffle_error_get_info</a></b>(3) to get information about any errors.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-waffle_error/">waffle_error</a></b>(3) for the complete list of waffle's error codes.</p>
<p>No errors are specific to any functions listed in this manual page.</p> <h2>BUGS</h2>
<p>Mixing calls to <b>waffle_make_current()</b> and the native platform's <b>MakeCurrent()</b> on the same thread do not interact well. After calling the native platform's <b>MakeCurrent()</b>, future Waffle function calls on the same thread are likely to behave incorrectly.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
