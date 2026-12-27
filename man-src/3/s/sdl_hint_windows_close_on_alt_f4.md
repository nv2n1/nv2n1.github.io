---
title: "SDL_HINT_WINDOWS_CLOSE_ON_ALT_F4(3)"
name: "sdl_hint_windows_close_on_alt_f4"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_windows_close_on_alt_f4/"
description: "SDL_HINT_WINDOWS_CLOSE_ON_ALT_F4 – A variable controlling whether SDL generates window-close events for Alt+F4 on Windows."
---

<p>SDL_HINT_WINDOWS_CLOSE_ON_ALT_F4 – A variable controlling whether SDL generates window-close events for Alt+F4 on Windows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOWS_CLOSE_ON_ALT_F4 "SDL_WINDOWS_CLOSE_ON_ALT_F4"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: SDL will only do normal key handling for Alt+F4.</p>
<p>• &quot;1&quot;: SDL will generate a window-close event when it sees Alt+F4. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
