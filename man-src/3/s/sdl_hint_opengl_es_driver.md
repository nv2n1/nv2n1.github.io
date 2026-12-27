---
title: "SDL_HINT_OPENGL_ES_DRIVER(3)"
name: "sdl_hint_opengl_es_driver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_opengl_es_driver/"
description: "SDL_HINT_OPENGL_ES_DRIVER – A variable controlling what driver to use for OpenGL ES contexts."
---

<p>SDL_HINT_OPENGL_ES_DRIVER – A variable controlling what driver to use for OpenGL ES contexts.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_OPENGL_ES_DRIVER "SDL_OPENGL_ES_DRIVER"</code></pre><h2>DESCRIPTION</h2>
<p>On some platforms, currently Windows and X11, OpenGL drivers may support creating contexts with an OpenGL ES profile. By default SDL uses these profiles, when available, otherwise it attempts to load an OpenGL ES library, e.g. that provided by the ANGLE project. This variable controls whether SDL follows this default behaviour or will always load an OpenGL ES library.</p>
<p>Circumstances where this is useful include - Testing an app with a particular OpenGL ES implementation, e.g ANGLE, or emulator, e.g. those from ARM, Imagination or Qualcomm. - Resolving OpenGL ES function addresses at link time by linking with the OpenGL ES library instead of querying them at run time with <b>SDL_GL_GetProcAddress</b>().</p>
<p>Caution: for an application to work with the default behaviour across different OpenGL drivers it must query the OpenGL ES function addresses at run time using <b>SDL_GL_GetProcAddress</b>().</p>
<p>This variable is ignored on most platforms because OpenGL ES is native or not supported.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Use ES profile of OpenGL, if available. (default)</p>
<p>• &quot;1&quot;: Load OpenGL ES library using the default library names.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
