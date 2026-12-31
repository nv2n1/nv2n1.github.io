---
title: "waffle_display_supports_context_api(3)"
name: "waffle_display_supports_context_api"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_display_supports_context_api/"
description: "waffle_display, waffle_display_connect, waffle_display_disconnect, waffle_display_supports_context_api, waffle_display_get_native – class waffle_display"
---

<p>waffle_display, waffle_display_connect, waffle_display_disconnect, waffle_display_supports_context_api, waffle_display_get_native – class waffle_display</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
struct waffle_display;
      
struct waffle_display* waffle_display_connect(const char* name);
bool waffle_display_disconnect(struct waffle_display *self);
bool waffle_display_supports_context_api(struct waffle_display *self, int32_t context_api);
union waffle_native_display* waffle_display_get_native(struct waffle_display *self);</code></pre><h2>DESCRIPTION</h2>
<p><b>struct waffle_display</b></p>
<p>An opaque type.</p>
<p><b>waffle_display_connect()</b></p>
<p>Connect to a display. The interpretation of <i>name</i> differs according to the platform given to <b><a href="/docs/linux/man/3-waffle_init/">waffle_init</a></b>(3).</p><p>On Android, CGL and WGL <i>name</i> is ignored.</p>
<p>On the X11 platforms, GLX and X11/EGL, the function connects to the X11 display with the given <i>name</i>. If <i>name</i> is null, then it uses the value of the environment variable <b>DISPLAY</b>.</p>
<p>On Wayland, the function connects to the Wayland display with the given name. If <i>name</i> is null, then it uses the value of the environment variable <b>WAYLAND_DISPLAY</b>.</p>
<p>On GBM, the function opens the device at the filepath <i>name</i>. If <i>name</i> is NULL, then the function uses the value of environment variable <b>WAFFLE_GBM_DEVICE</b>. If <i>name</i> is null and <b>WAFFLE_GBM_DEVICE</b> is unset, then the function iterates using libdrm through the set of card devices in the drm subsystem, which are usually located in /dev/dri, and attempts to open each in turn with open(O_RDWR | O_CLOEXEC) until successful.</p> <p><b>waffle_display_disconnect()</b></p>
<p>Disconnect from the <b>waffle_display</b> and release it's memory. All pointers to waffle objects that were created with the display become invalid.</p>
<p><b>waffle_display_supports_context_api()</b></p>
<p>Check if the display is capable of creating a <b><a href="/docs/linux/man/3-waffle_context/">waffle_context</a></b>(3) with the given <i>context_api</i>. See <b><a href="/docs/linux/man/3-waffle_config/">waffle_config</a></b>(3) for choices of <i>context_api</i> and expectations for each platform.</p>
<p><b>waffle_display_get_native()</b></p>
<p>Get the display's underlying native objects. Use <b><a href="/docs/linux/man/3-free/">free</a></b>(3) to deallocate the returned pointer. See <b><a href="/docs/linux/man/3-waffle_native/">waffle_native</a></b>(3) for the definition of <b>union waffle_native_display</b>.</p> <h2>RETURN VALUE</h2>
<p>Functions whose return type is <b>bool</b> return true on success and false on failure. Functions whose return type is a pointer return <b>NULL</b> on failure. Use <b><a href="/docs/linux/man/3-waffle_error_get_info/">waffle_error_get_info</a></b>(3) to get information about any errors.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-waffle_error/">waffle_error</a></b>(3) for the complete list of waffle's error codes.</p>
<p>No errors are specific to any of the <b>waffle_display</b> functions.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
