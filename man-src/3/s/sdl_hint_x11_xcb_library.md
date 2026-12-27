---
title: "SDL_HINT_X11_XCB_LIBRARY(3)"
name: "sdl_hint_x11_xcb_library"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_x11_xcb_library/"
description: "SDL_HINT_X11_XCB_LIBRARY – Specify the XCB library to load for the X11 driver."
---

<p>SDL_HINT_X11_XCB_LIBRARY – Specify the XCB library to load for the X11 driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_X11_XCB_LIBRARY "SDL_X11_XCB_LIBRARY"</code></pre><h2>DESCRIPTION</h2>
<p>The default is platform-specific, often &quot;libX11-xcb.so.1&quot;.</p>
<p>This hint should be set before initializing the video subsystem.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
