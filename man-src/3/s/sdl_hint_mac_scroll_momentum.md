---
title: "SDL_HINT_MAC_SCROLL_MOMENTUM(3)"
name: "sdl_hint_mac_scroll_momentum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mac_scroll_momentum/"
description: "SDL_HINT_MAC_SCROLL_MOMENTUM – A variable controlling whether SDL_EVENT_MOUSE_WHEEL event values will have momentum on macOS."
---

<p>SDL_HINT_MAC_SCROLL_MOMENTUM – A variable controlling whether <b>SDL_EVENT_MOUSE_WHEEL</b> event values will have momentum on macOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MAC_SCROLL_MOMENTUM "SDL_MAC_SCROLL_MOMENTUM"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The mouse wheel events will have no momentum. (default)</p>
<p>• &quot;1&quot;: The mouse wheel events will have momentum.</p>
<p>This hint needs to be set before <b>SDL_Init</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
