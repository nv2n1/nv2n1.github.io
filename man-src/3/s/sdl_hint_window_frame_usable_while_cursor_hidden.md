---
title: "SDL_HINT_WINDOW_FRAME_USABLE_WHILE_CURSOR_HIDDEN(3)"
name: "sdl_hint_window_frame_usable_while_cursor_hidden"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_window_frame_usable_while_cursor_hidden/"
description: "SDL_HINT_WINDOW_FRAME_USABLE_WHILE_CURSOR_HIDDEN – A variable controlling whether the window frame and title bar are interactive when the cursor is hidden."
---

<p>SDL_HINT_WINDOW_FRAME_USABLE_WHILE_CURSOR_HIDDEN – A variable controlling whether the window frame and title bar are interactive when the cursor is hidden.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOW_FRAME_USABLE_WHILE_CURSOR_HIDDEN "SDL_WINDOW_FRAME_USABLE_WHILE_CURSOR_HIDDEN"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The window frame is not interactive when the cursor is hidden (no move, resize, etc).</p>
<p>• &quot;1&quot;: The window frame is interactive when the cursor is hidden. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
