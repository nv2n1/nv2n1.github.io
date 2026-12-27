---
title: "SDL_HINT_WINDOWS_GAMEINPUT(3)"
name: "sdl_hint_windows_gameinput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_windows_gameinput/"
description: "SDL_HINT_WINDOWS_GAMEINPUT – A variable controlling whether GameInput is used for raw keyboard and mouse on Windows."
---

<p>SDL_HINT_WINDOWS_GAMEINPUT – A variable controlling whether GameInput is used for raw keyboard and mouse on Windows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOWS_GAMEINPUT "SDL_WINDOWS_GAMEINPUT"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: GameInput is not used for raw keyboard and mouse events. (default)</p>
<p>• &quot;1&quot;: GameInput is used for raw keyboard and mouse events, if available.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
