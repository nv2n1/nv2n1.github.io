---
title: "waffle_init(3)"
name: "waffle_init"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_init/"
description: "waffle_init – Initialize waffle's per-process global state"
---

<p>waffle_init – Initialize waffle's per-process global state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
bool waffle_init(const int32_t attrib_list[]);</code></pre><h2>DESCRIPTION</h2>
<p><b>waffle_init()</b> initializes the per-process global state of the waffle library with the attributes specified in <i>attrib_list</i>. The set of attributes is documented below. <i>attrib_list</i> consists of a zero-terminated sequence of name/value pairs.</p>
<p>Most waffle functions emit an error if called when waffle is unitialized. The small set of functions that can be successfully called before initialization are explicitly documented as such.</p>
<p>If a call to <b>waffle_init()</b> fails, no global state is initialized and the caller may safely attempt to call <b>waffle_init()</b> again. If waffle has already been initialized by a successful call to <b>waffle_init()</b> one has to call <b>waffle_teardown()</b> to clear the global state. Otherwise calling <b>waffle_init()</b> again emits the error <b>WAFFLE_ERROR_ALREADY_INITIALIZED</b>.</p> <h2>ATTRIBUTES</h2>
<p><b>WAFFLE_PLATFORM</b></p>
<p>This attribute is required. Possible values are:</p><p><b>WAFFLE_PLATFORM_ANDROID</b></p>
<p>[Android] Use EGL on Android.</p>
<p><b>WAFFLE_PLATFORM_GBM</b></p>
<p>[Linux] Use EGL with GBM, the &quot;Generic Buffer Manager&quot; provided by libgbm. This platform is capable of OpenGL rendering without a display manager.</p>
<p><b>WAFFLE_PLATFORM_CGL</b></p>
<p>[MacOS] Use CGL to create the <b><a href="/docs/linux/man/3-waffle_config/">waffle_config</a></b>(3) and <b><a href="/docs/linux/man/3-waffle_context/">waffle_context</a></b>(3). Use Cocoa to create the <b><a href="/docs/linux/man/3-waffle_window/">waffle_window</a></b>(3).</p>
<p><b>WAFFLE_PLATFORM_GLX</b></p>
<p>[Linux only, MacOS not yet supported]</p>
<p><b>WAFFLE_PLATFORM_SURFACELESS_EGL</b></p>
<p>[Linux] Use EGL's &quot;surfaceless&quot; platform, <b>EGL_MESA_platform_surfaceless</b>[1].</p>
<p><b>WAFFLE_PLATFORM_WAYLAND</b></p>
<p>[Linux] Use EGL with the Wayland display server.</p>
<p><b>WAFFLE_PLATFORM_WGL</b></p>
<p>[Windows] Use WGL on Windows.</p>
<p><b>WAFFLE_PLATFORM_X11_EGL</b></p>
<p>[Linux] Use EGL with the X11 display server.</p>
 <h2>RETURN VALUE</h2>
<p>Functions whose return type is <b>bool</b> return true on success and false on failure. Functions whose return type is a pointer return <b>NULL</b> on failure. Use <b><a href="/docs/linux/man/3-waffle_error_get_info/">waffle_error_get_info</a></b>(3) to get information about any errors.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-waffle_error/">waffle_error</a></b>(3) for the complete list of waffle's error codes.</p>
<p>Listed are the errors specific to <b>waffle_init()</b>.</p>
<p><b>WAFFLE_ERROR_ALREADY_INITIALIZED</b></p>
<p>Waffle has already been initialized with a successful call to <b>waffle_init()</b>.</p>
<p><b>WAFFLE_ERROR_BAD_ATTRIBUTE</b></p>
<p>An item in <i>attrib_list</i> is unrecognized or has an invalid value, or a required attribute is missing.</p>
<p><b>WAFFLE_ERROR_BUILT_WITHOUT_SUPPORT</b></p>
<p>Waffle was built without support for the requested attribute.</p> <h2>EXAMPLE</h2>
<p>Initialize waffle for X11/EGL.</p>
 <pre>#include &lt;waffle.h&gt;
static const int32_t init_attrib_list[] = {
    WAFFLE_PLATFORM, WAFFLE_PLATFORM_X11_EGL,
    0,
};
int
main()
{
    bool ok = waffle_init(init_attrib_list);
    if (ok)
        return EXIT_SUCCESS;
    else
        return EXIT_FAILURE;
}
    </pre> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>EGL_MESA_platform_surfaceless</dd>
</dl>
<p>https://www.khronos.org/registry/egl/extensions/MESA/EGL_MESA_platform_surfaceless.txt</p>
