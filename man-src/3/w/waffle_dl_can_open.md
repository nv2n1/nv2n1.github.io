---
title: "waffle_dl_can_open(3)"
name: "waffle_dl_can_open"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_dl_can_open/"
description: "waffle_dl, waffle_dl_can_open, waffle_dl_sym – platform-independent interface to dynamic libraries"
---

<p>waffle_dl, waffle_dl_can_open, waffle_dl_sym – platform-independent interface to dynamic libraries</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
bool waffle_dl_can_open(int32_t dl);
void* waffle_dl_sym(int32_t dl, const char* symbol);</code></pre><h2>DESCRIPTION</h2>
<p>The waffle_dl functions provide a platform-independent interface for dynamic OpenGL libraries. For each function, the parameter <i>dl</i> must be one of:</p>
<p><b>WAFFLE_DL_OPENGL</b></p>
<p><b>WAFFLE_DL_OPENGL_ES1</b></p>
<p><b>WAFFLE_DL_OPENGL_ES2</b></p>
<p><b>WAFFLE_DL_OPENGL_ES3</b></p>
<p>For example, on Linux, the <b>WAFFLE_DL_*</b> enums map to libGL.so.1, libGLESv1_CM.so.1, libGLESv2.so.2, and libGLESv2.so.2, respectively.</p>
<p><b>waffle_dl_can_open()</b></p>
<p>Test if a dynamic library can be opened.</p>
<p><b>waffle_dl_sym()</b></p>
<p>Get a <i>symbol</i> from a dynamic library.</p> <h2>RETURN VALUE</h2>
<p>Functions whose return type is <b>bool</b> return true on success and false on failure. Functions whose return type is a pointer return <b>NULL</b> on failure. Use <b><a href="/docs/linux/man/3-waffle_error_get_info/">waffle_error_get_info</a></b>(3) to get information about any errors.</p> <h2>ERRORS</h2>
<p>If waffle fails to find the requested library on the system, then <b>WAFFLE_ERROR_UNSUPPORTED_ON_PLATFORM</b> is emitted.</p>
<p>See <b><a href="/docs/linux/man/3-waffle_error/">waffle_error</a></b>(3) for the complete list of waffle's error codes.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7), <b><a href="/docs/linux/man/3-waffle_get_proc_address/">waffle_get_proc_address</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
