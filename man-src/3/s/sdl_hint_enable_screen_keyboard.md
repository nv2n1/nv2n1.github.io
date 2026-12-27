---
title: "SDL_HINT_ENABLE_SCREEN_KEYBOARD(3)"
name: "sdl_hint_enable_screen_keyboard"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_enable_screen_keyboard/"
description: "SDL_HINT_ENABLE_SCREEN_KEYBOARD – A variable that controls whether the on-screen keyboard should be shown when text input is active."
---

<p>SDL_HINT_ENABLE_SCREEN_KEYBOARD – A variable that controls whether the on-screen keyboard should be shown when text input is active.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_ENABLE_SCREEN_KEYBOARD "SDL_ENABLE_SCREEN_KEYBOARD"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;auto&quot;: The on-screen keyboard will be shown if there is no physical keyboard attached. (default)</p>
<p>• &quot;0&quot;: Do not show the on-screen keyboard.</p>
<p>• &quot;1&quot;: Show the on-screen keyboard, if available.</p>
<p>This hint must be set before <b>SDL_StartTextInput</b>() is called</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
