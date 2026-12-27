---
title: "SDL_HINT_WINDOWS_RAW_KEYBOARD(3)"
name: "sdl_hint_windows_raw_keyboard"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_windows_raw_keyboard/"
description: "SDL_HINT_WINDOWS_RAW_KEYBOARD – A variable controlling whether raw keyboard events are used on Windows."
---

<p>SDL_HINT_WINDOWS_RAW_KEYBOARD – A variable controlling whether raw keyboard events are used on Windows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOWS_RAW_KEYBOARD "SDL_WINDOWS_RAW_KEYBOARD"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The Windows message loop is used for keyboard events. (default)</p>
<p>• &quot;1&quot;: Low latency raw keyboard events are used.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
