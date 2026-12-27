---
title: "SDL_HINT_OPENVR_LIBRARY(3)"
name: "sdl_hint_openvr_library"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_openvr_library/"
description: "SDL_HINT_OPENVR_LIBRARY – Mechanism to specify openvr_api library location"
---

<p>SDL_HINT_OPENVR_LIBRARY – Mechanism to specify openvr_api library location</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_OPENVR_LIBRARY              "SDL_OPENVR_LIBRARY"</code></pre><h2>DESCRIPTION</h2>
<p>By default, when using the OpenVR driver, it will search for the API library in the current folder. But, if you wish to use a system API you can specify that by using this hint. This should be the full or relative path to a .dll on Windows or .so on Linux.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
