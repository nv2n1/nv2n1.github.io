---
title: "SDL_HINT_MAC_OPENGL_ASYNC_DISPATCH(3)"
name: "sdl_hint_mac_opengl_async_dispatch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mac_opengl_async_dispatch/"
description: "SDL_HINT_MAC_OPENGL_ASYNC_DISPATCH – A variable controlling whether dispatching OpenGL context updates should block the dispatching thread until the main thread finishes processing on macOS."
---

<p>SDL_HINT_MAC_OPENGL_ASYNC_DISPATCH – A variable controlling whether dispatching OpenGL context updates should block the dispatching thread until the main thread finishes processing on macOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MAC_OPENGL_ASYNC_DISPATCH "SDL_MAC_OPENGL_ASYNC_DISPATCH"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Dispatching OpenGL context updates will block the dispatching thread until the main thread finishes processing. (default)</p>
<p>• &quot;1&quot;: Dispatching OpenGL context updates will allow the dispatching thread to continue execution.</p>
<p>Generally you want the default, but if you have OpenGL code in a background thread on a Mac, and the main thread hangs because it's waiting for that background thread, but that background thread is also hanging because it's waiting for the main thread to do an update, this might fix your issue.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
