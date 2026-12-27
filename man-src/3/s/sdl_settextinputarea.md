---
title: "SDL_SetTextInputArea(3)"
name: "sdl_settextinputarea"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settextinputarea/"
description: "SDL_SetTextInputArea – Set the area used to type Unicode text input."
---

<p>SDL_SetTextInputArea – Set the area used to type Unicode text input.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
bool SDL_SetTextInputArea(SDL_Window *window, const SDL_Rect *rect, int cursor);</code></pre><h2>DESCRIPTION</h2>
<p>Native input methods may place a window with word suggestions near the cursor, without covering the text being entered.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window for which to set the text input area.</dd> 
<dt><i>rect</i></dt> 
<dd>the <b>SDL_Rect</b> representing the text input area, in window coordinates, or NULL to clear it.</dd> 
<dt><i>cursor</i></dt> 
<dd>the offset of the current cursor location relative to <b>rect-&gt;x</b>, in window coordinates.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTextInputArea</b>(3), <b>SDL_StartTextInput</b>(3)</p>
