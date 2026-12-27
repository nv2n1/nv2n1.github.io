---
title: "SDL_HINT_WINDOWS_ERASE_BACKGROUND_MODE(3)"
name: "sdl_hint_windows_erase_background_mode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_windows_erase_background_mode/"
description: "SDL_HINT_WINDOWS_ERASE_BACKGROUND_MODE – A variable controlling whether SDL will clear the window contents when the WM_ERASEBKGND message is received."
---

<p>SDL_HINT_WINDOWS_ERASE_BACKGROUND_MODE – A variable controlling whether SDL will clear the window contents when the WM_ERASEBKGND message is received.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOWS_ERASE_BACKGROUND_MODE "SDL_WINDOWS_ERASE_BACKGROUND_MODE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;/&quot;never&quot;: Never clear the window.</p>
<p>• &quot;1&quot;/&quot;initial&quot;: Clear the window when the first WM_ERASEBKGND event fires. (default)</p>
<p>• &quot;2&quot;/&quot;always&quot;: Clear the window on every WM_ERASEBKGND event.</p>
<p>This hint should be set before creating a window.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
