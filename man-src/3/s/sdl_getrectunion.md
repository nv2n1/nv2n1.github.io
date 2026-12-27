---
title: "SDL_GetRectUnion(3)"
name: "sdl_getrectunion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrectunion/"
description: "SDL_GetRectUnion – Calculate the union of two rectangles."
---

<p>SDL_GetRectUnion – Calculate the union of two rectangles.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_rect.h&gt;
bool SDL_GetRectUnion(const SDL_Rect *A, const SDL_Rect *B, SDL_Rect *result);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>A</i></dt> 
<dd>an <b>SDL_Rect</b> structure representing the first rectangle.</dd> 
<dt><i>B</i></dt> 
<dd>an <b>SDL_Rect</b> structure representing the second rectangle.</dd> 
<dt><i>result</i></dt> 
<dd>an <b>SDL_Rect</b> structure filled in with the union of rectangles <b>A</b> and <b>B</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
