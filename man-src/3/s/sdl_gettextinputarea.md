---
title: "SDL_GetTextInputArea(3)"
name: "sdl_gettextinputarea"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettextinputarea/"
description: "SDL_GetTextInputArea – Get the area used to type Unicode text input."
---

<p>SDL_GetTextInputArea – Get the area used to type Unicode text input.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
bool SDL_GetTextInputArea(SDL_Window *window, SDL_Rect *rect, int *cursor);</code></pre><h2>DESCRIPTION</h2>
<p>This returns the values previously set by <b>SDL_SetTextInputArea</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window for which to query the text input area.</dd> 
<dt><i>rect</i></dt> 
<dd>a pointer to an <b>SDL_Rect</b> filled in with the text input area, may be NULL.</dd> 
<dt><i>cursor</i></dt> 
<dd>a pointer to the offset of the current cursor location relative to <b>rect-&gt;x</b>, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetTextInputArea</b>(3)</p>
