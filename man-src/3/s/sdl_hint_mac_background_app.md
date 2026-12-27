---
title: "SDL_HINT_MAC_BACKGROUND_APP(3)"
name: "sdl_hint_mac_background_app"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mac_background_app/"
description: "SDL_HINT_MAC_BACKGROUND_APP – A variable controlling whether to force the application to become the foreground process when launched on macOS."
---

<p>SDL_HINT_MAC_BACKGROUND_APP – A variable controlling whether to force the application to become the foreground process when launched on macOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MAC_BACKGROUND_APP "SDL_MAC_BACKGROUND_APP"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The application is brought to the foreground when launched. (default)</p>
<p>• &quot;1&quot;: The application may remain in the background when launched.</p>
<p>This hint needs to be set before <b>SDL_Init</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
