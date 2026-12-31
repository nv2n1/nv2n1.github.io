---
title: "waffle_context_get_native(3)"
name: "waffle_context_get_native"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_context_get_native/"
description: "waffle_context, waffle_context_create, waffle_context_destroy, waffle_context_get_native – class waffle_context"
---

<p>waffle_context, waffle_context_create, waffle_context_destroy, waffle_context_get_native – class waffle_context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
struct waffle_context;
      
struct waffle_context* waffle_context_create(struct waffle_config *config, struct waffle_context *shared_ctx);
bool waffle_context_destroy(struct waffle_context *self);
union waffle_native_context* waffle_context_get_native(struct waffle_context *self);</code></pre><h2>DESCRIPTION</h2>
<p><b>struct waffle_context</b></p>
<p>An opaque type.</p>
<p><b>waffle_context_create()</b></p>
<p>Create a context for OpenGL rendering with the properties specified by <i>config</i>.</p><p>The returned context's actual properties may differ from, but are guaranteed to be compatible with, the properties specified by <i>config</i>. See the section called “VERSION PROMOTION” below for details.</p>
<p>If <i>share_ctx</i> is not null, then the newly created context is added to the share group of <i>share_ctx</i>. Some data, such as display lists, are shared among all contexts that belong to the same share group. For details on what data is shared, see the specification for the relevant native platform: the <b>GLX 1.4 Specification</b>[1], the <b>EGL 1.4 Specification</b>[2], or the <b>CGL Reference</b>[3].</p> <p><b>waffle_context_destroy()</b></p>
<p>Destroy the context and release its memory.</p>
<p><b>waffle_context_get_native()</b></p>
<p>Get the context's underlying native objects. Use <b><a href="/docs/linux/man/3-free/">free</a></b>(3) to deallocate the returned pointer. See <b><a href="/docs/linux/man/3-waffle_native/">waffle_native</a></b>(3) for the definition of <b>union waffle_native_context</b>.</p> <h2>VERSION PROMOTION</h2>
<p>The context's requested version and profile is given by the config attributes <b>WAFFLE_CONTEXT_MAJOR_VERSION</b>, <b>WAFFLE_CONTEXT_MINOR_VERSION</b>, <b>WAFFLE_CONTEXT_PROFILE</b>. The context returned by <b>waffle_context_create</b> may implement any version and profile that is backwards compatible with that requested, as described below.</p>

<p>•If the chosen API is <b>WAFFLE_OPENGL_ES1</b>, <b>WAFFLE_OPENGL_ES2</b>, or <b>WAFFLE_OPENGL_ES3</b>, then the returned context may implement any of:</p><p>* The requested version.</p>
<p>* Any later version, so long as no features have been from that later version.</p> 
<p>•If the chosen API is <b>WAFFLE_CONTEXT_OPENGL</b> and version 3.0 or less is requested, then the returned context may implement any of:</p><p>* Any version no less than that requested and no greater than 3.0.</p>
<p>* Version 3.1, if the GL_ARB_compatibility extension is also implemented.</p>
<p>* The compatibility profile of version 3.2 or greater.</p> 
<p>•If the chosen API is <b>WAFFLE_CONTEXT_OPENGL</b> and version 3.1 is requested, then the returned context may implement any of:</p><p>* Version 3.1, with or without the GL_ARB_compatibility extension.</p>
<p>* The core profile of version 3.2 or greater.</p> 
<p>•If the chosen API is <b>WAFFLE_CONTEXT_OPENGL</b> and version 3.2 or greater is requested, then the returned context may implement any of:</p><p>* The requested profile and version.</p>
<p>* The requested profile of any later version, so long as no features have been from that later version and profile.</p>  <h2>RETURN VALUE</h2>
<p>Functions whose return type is <b>bool</b> return true on success and false on failure. Functions whose return type is a pointer return <b>NULL</b> on failure. Use <b><a href="/docs/linux/man/3-waffle_error_get_info/">waffle_error_get_info</a></b>(3) to get information about any errors.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-waffle_error/">waffle_error</a></b>(3) for the complete list of waffle's error codes.</p>
<p>No errors are specific to the <b>waffle_context</b> functions.</p> <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7) <b><a href="/docs/linux/man/3-waffle_config_choose/">waffle_config_choose</a></b>(3)</p> <h2>AUTHOR</h2>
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
<dd>CGL Reference</dd>
</dl>
<p>https://developer.apple.com/library/mac/#documentation/graphicsimaging/reference/CGL_OpenGL/Reference/reference.html</p>
