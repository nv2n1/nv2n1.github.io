---
title: "SDL_HINT_WINDOW_ACTIVATE_WHEN_SHOWN(3)"
name: "sdl_hint_window_activate_when_shown"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_window_activate_when_shown/"
description: "SDL_HINT_WINDOW_ACTIVATE_WHEN_SHOWN – A variable controlling whether the window is activated when the SDL_ShowWindow function is called."
---

<p>SDL_HINT_WINDOW_ACTIVATE_WHEN_SHOWN – A variable controlling whether the window is activated when the <b>SDL_ShowWindow</b> function is called.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOW_ACTIVATE_WHEN_SHOWN "SDL_WINDOW_ACTIVATE_WHEN_SHOWN"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The window is not activated when the <b>SDL_ShowWindow</b> function is called.</p>
<p>• &quot;1&quot;: The window is activated when the <b>SDL_ShowWindow</b> function is called. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
