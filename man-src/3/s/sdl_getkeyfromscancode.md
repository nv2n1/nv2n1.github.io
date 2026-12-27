---
title: "SDL_GetKeyFromScancode(3)"
name: "sdl_getkeyfromscancode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getkeyfromscancode/"
description: "SDL_GetKeyFromScancode – Get the key code corresponding to the given scancode according to the current keyboard layout."
---

<p>SDL_GetKeyFromScancode – Get the key code corresponding to the given scancode according to the current keyboard layout.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
SDL_Keycode SDL_GetKeyFromScancode(SDL_Scancode scancode, SDL_Keymod modstate, bool key_event);</code></pre><h2>DESCRIPTION</h2>
<p>If you want to get the keycode as it would be delivered in key events, including options specified in <b>SDL_HINT_KEYCODE_OPTIONS</b>, then you should pass <b>key_event</b> as true. Otherwise this function simply translates the scancode based on the given modifier state.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>scancode</i></dt> 
<dd>the desired <b>SDL_Scancode</b> to query.</dd> 
<dt><i>modstate</i></dt> 
<dd>the modifier state to use when translating the scancode to a keycode.</dd> 
<dt><i>key_event</i></dt> 
<dd>true if the keycode will be used in key events.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_Keycode</b> that corresponds to the given <b>SDL_Scancode</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_getkeyname/">SDL_GetKeyName</a></b>(3), <b>SDL_GetScancodeFromKey</b>(3)</p>
