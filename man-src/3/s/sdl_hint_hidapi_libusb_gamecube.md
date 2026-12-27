---
title: "SDL_HINT_HIDAPI_LIBUSB_GAMECUBE(3)"
name: "sdl_hint_hidapi_libusb_gamecube"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_hidapi_libusb_gamecube/"
description: "SDL_HINT_HIDAPI_LIBUSB_GAMECUBE – A variable to control whether HIDAPI uses libusb for GameCube adapters."
---

<p>SDL_HINT_HIDAPI_LIBUSB_GAMECUBE – A variable to control whether HIDAPI uses libusb for GameCube adapters.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_HIDAPI_LIBUSB_GAMECUBE "SDL_HIDAPI_LIBUSB_GAMECUBE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: HIDAPI will not use libusb for GameCube adapters.</p>
<p>• &quot;1&quot;: HIDAPI will use libusb for GameCube adapters if available. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
