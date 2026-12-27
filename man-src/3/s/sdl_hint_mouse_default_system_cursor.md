---
title: "SDL_HINT_MOUSE_DEFAULT_SYSTEM_CURSOR(3)"
name: "sdl_hint_mouse_default_system_cursor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mouse_default_system_cursor/"
description: "SDL_HINT_MOUSE_DEFAULT_SYSTEM_CURSOR – A variable setting which system cursor to use as the default cursor."
---

<p>SDL_HINT_MOUSE_DEFAULT_SYSTEM_CURSOR – A variable setting which system cursor to use as the default cursor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MOUSE_DEFAULT_SYSTEM_CURSOR "SDL_MOUSE_DEFAULT_SYSTEM_CURSOR"</code></pre><h2>DESCRIPTION</h2>
<p>This should be an integer corresponding to the <b>SDL_SystemCursor</b> enum. The default value is zero <b></b>(<b>SDL_SYSTEM_CURSOR_DEFAULT</b>).</p>
<p>This hint needs to be set before <b>SDL_Init</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
