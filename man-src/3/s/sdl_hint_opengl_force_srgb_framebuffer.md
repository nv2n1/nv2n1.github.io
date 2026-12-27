---
title: "SDL_HINT_OPENGL_FORCE_SRGB_FRAMEBUFFER(3)"
name: "sdl_hint_opengl_force_srgb_framebuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_opengl_force_srgb_framebuffer/"
description: "SDL_HINT_OPENGL_FORCE_SRGB_FRAMEBUFFER – A variable controlling whether to force an sRGB-capable OpenGL context."
---

<p>SDL_HINT_OPENGL_FORCE_SRGB_FRAMEBUFFER – A variable controlling whether to force an sRGB-capable OpenGL context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_OPENGL_FORCE_SRGB_FRAMEBUFFER "SDL_OPENGL_FORCE_SRGB_FRAMEBUFFER"</code></pre><h2>DESCRIPTION</h2>
<p>At OpenGL context creation time, some platforms can request an sRGB-capable context. However, sometimes any form of the request can cause surprising results on some drivers, platforms, and hardware. Usually the surprise is in the form of rendering that is either a little darker or a little brighter than intended.</p>
<p>This hint allows the user to override the app's sRGB requests and either force a specific value, or avoid requesting anything at all, depending on what makes things work correctly for their system.</p>
<p>This is meant as a fail-safe; apps should probably not explicitly set this, and most users should not, either.</p>
<p>Note that some platforms cannot make this request at all, and on all platforms this request can be denied by the operating system.</p>
<p>In addition to attempting to obtain the type of sRGB-capable OpenGL context requested by this hint, SDL will try to force the state of GL_FRAMEBUFFER_SRGB on the new context, if appropriate.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Force a request for an OpenGL context that is _not_ sRGB-capable.</p>
<p>• &quot;1&quot;: Force a request for an OpenGL context that _is_ sRGB-capable.</p>
<p>• &quot;skip&quot;: Don't make any request for an sRGB-capable context (don't specify the attribute at all during context creation time).</p>
<p>• any other string is undefined behavior.</p>
<p>If unset, or set to an empty string, SDL will make a request using the value the app specified with the <b>SDL_GL_FRAMEBUFFER_SRGB_CAPABLE</b> attribute.</p>
<p>This hint should be set before an OpenGL context is created.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.2.</p>
