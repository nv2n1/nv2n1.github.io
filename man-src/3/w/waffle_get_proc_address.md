---
title: "waffle_get_proc_address(3)"
name: "waffle_get_proc_address"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_get_proc_address/"
description: "waffle_get_proc_address – Query address of OpenGL functions"
---

<p>waffle_get_proc_address – Query address of OpenGL functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
      
void* waffle_get_proc_address(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>waffle_get_proc_address()</b></p>
<p>On GLX, this redirects to <b>glXGetProcAddress</b>(3). On EGL, this redirects to <b>eglGetProcAddress</b>(3). On CGL, this function returns <b>NULL</b> because there exists no <b>CGLGetProcAdress()</b>. On WGL, this redirects to <b>wglGetProcAddress</b>(3).</p><p>Some aspects of this function's behavior are platform-specific and non-intuitive. For example,</p>

<p>•If the queried function is not available, <b>waffle_get_proc_address()</b> may return a non-null pointer.</p>

<p>•If the queried function is statically exposed by the OpenGL library of a given API, then <b>waffle_get_proc_address()</b> may return a <b>NULL</b>.</p>

<p>•Under Windows (WGL) a current context must be available before executing the function. Otherwise <b>waffle_get_proc_address()</b> may return a <b>NULL</b>.</p>
<p>For details on this function's behavior, see the specification for the relevant platform: the <b>GLX 1.4 Specification</b>[1] the <b>EGL 1.4 Specification</b>[2] or the <b>MSDN article</b>[3].</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-waffle_error/">waffle_error</a></b>(3) for the complete list of waffle's error codes.</p>
<p>No errors are specific to any functions listed in this manual page.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7), <b><a href="/docs/linux/man/3-waffle_dl_sym/">waffle_dl_sym</a></b>(3)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>GLX 1.4 Specification</dd>
</dl>
<p>http://www.opengl.org/registry/doc/glx1.4.pdf</p>
<dl> 
<dt> 2.</dt> 
<dd>EGL 1.4 Specification</dd>
</dl>
<p>http://www.khronos.org/registry/egl/specs/eglspec.1.4.20110406.pdf</p>
<dl> 
<dt> 3.</dt> 
<dd>MSDN article</dd>
</dl>
<p>http://msdn.microsoft.com/en-gb/library/windows/desktop/dd374386(v=vs.85).aspx</p>
