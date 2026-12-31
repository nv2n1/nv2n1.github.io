---
title: "waffle_is_extension_in_string(3)"
name: "waffle_is_extension_in_string"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_is_extension_in_string/"
description: "waffle_is_extension_in_string – Check if a name appears in an OpenGL-style extension string"
---

<p>waffle_is_extension_in_string – Check if a name appears in an OpenGL-style extension string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
      
bool waffle_is_extension_in_string(const char * extension_string, const char * extension_name);</code></pre><h2>DESCRIPTION</h2>
<p><b>waffle_is_extension_in_string()</b></p>
<p>Check if an extension name appears in an OpenGL-style extension string.</p><p>The <i>extension_string</i> must be in the format returned by glGetString(GL_EXTENSIONS). Note that this function is not restricted to the OpenGL extension string; it can also be used on the WGL, GLX and EGL extension strings.</p>
<p>This function can be called before waffle has been successfully initialized with <b><a href="/docs/linux/man/3-waffle_init/">waffle_init</a></b>(3).</p> <h2>ERRORS</h2>
<p>This function sets the error code to <b>WAFFLE_NO_ERROR</b>.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
