---
title: "SDL_RectToFRect(3)"
name: "sdl_recttofrect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_recttofrect/"
description: "SDL_RectToFRect – Convert an SDL_Rect to SDL_FRect"
---

<p>SDL_RectToFRect – Convert an <b>SDL_Rect</b> to <b>SDL_FRect</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
SDL_FORCE_INLINE void SDL_RectToFRect(const SDL_Rect *rect, SDL_FRect *frect);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>rect</i></dt> 
<dd>a pointer to an <b>SDL_Rect</b>.  </dd> 
<dt><i>frect</i></dt> 
<dd>a pointer filled in with the floating point representation of <b>rect</b>.  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
