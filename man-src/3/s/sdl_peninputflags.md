---
title: "SDL_PenInputFlags(3)"
name: "sdl_peninputflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_peninputflags/"
description: "SDL_PenInputFlags – Pen input flags, as reported by various pen events' pen_state field."
---

<p>SDL_PenInputFlags – Pen input flags, as reported by various pen events' <b>pen_state</b> field.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pen.h&gt;
typedef Uint32 SDL_PenInputFlags;
#define SDL_PEN_INPUT_DOWN         (1u &lt;&lt; 0)  /**&lt; pen is pressed down */
#define SDL_PEN_INPUT_BUTTON_1     (1u &lt;&lt; 1)  /**&lt; button 1 is pressed */
#define SDL_PEN_INPUT_BUTTON_2     (1u &lt;&lt; 2)  /**&lt; button 2 is pressed */
#define SDL_PEN_INPUT_BUTTON_3     (1u &lt;&lt; 3)  /**&lt; button 3 is pressed */
#define SDL_PEN_INPUT_BUTTON_4     (1u &lt;&lt; 4)  /**&lt; button 4 is pressed */
#define SDL_PEN_INPUT_BUTTON_5     (1u &lt;&lt; 5)  /**&lt; button 5 is pressed */
#define SDL_PEN_INPUT_ERASER_TIP   (1u &lt;&lt; 30) /**&lt; eraser tip is used */
#define SDL_PEN_INPUT_IN_PROXIMITY (1u &lt;&lt; 31) /**&lt; pen is in proximity (since SDL 3.4.0) */</code></pre><h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
