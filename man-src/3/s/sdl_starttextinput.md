---
title: "SDL_StartTextInput(3)"
name: "sdl_starttextinput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_starttextinput/"
description: "SDL_StartTextInput – Start accepting Unicode text input events in a window."
---

<p>SDL_StartTextInput – Start accepting Unicode text input events in a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
bool SDL_StartTextInput(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>This function will enable text input <b></b>(<b>SDL_EVENT_TEXT_INPUT</b> and <b>SDL_EVENT_TEXT_EDITING</b> events) in the specified window. Please use this function paired with <b>SDL_StopTextInput</b>().</p>
<p>Text input events are not received by default.</p>
<p>On some platforms using this function shows the screen keyboard and/or activates an IME, which can prevent some key press events from being passed through.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to enable text input.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetTextInputArea</b>(3), <b>SDL_StartTextInputWithProperties</b>(3), <b>SDL_StopTextInput</b>(3), <b>SDL_TextInputActive</b>(3)</p>
