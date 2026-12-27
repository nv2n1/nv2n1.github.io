---
title: "SDL_HINT_MAC_PRESS_AND_HOLD(3)"
name: "sdl_hint_mac_press_and_hold"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mac_press_and_hold/"
description: "SDL_HINT_MAC_PRESS_AND_HOLD – A variable controlling whether holding down a key will repeat the pressed key or open the accents menu on macOS."
---

<p>SDL_HINT_MAC_PRESS_AND_HOLD – A variable controlling whether holding down a key will repeat the pressed key or open the accents menu on macOS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MAC_PRESS_AND_HOLD "SDL_MAC_PRESS_AND_HOLD"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Holding a key will repeat the pressed key.</p>
<p>• &quot;1&quot;: Holding a key will open the accents menu for that key. (default)</p>
<p>This hint needs to be set before <b>SDL_Init</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
