---
title: "SDL_GetRealGamepadType(3)"
name: "sdl_getrealgamepadtype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrealgamepadtype/"
description: "SDL_GetRealGamepadType – Get the type of an opened gamepad, ignoring any mapping override."
---

<p>SDL_GetRealGamepadType – Get the type of an opened gamepad, ignoring any mapping override.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_GamepadType SDL_GetRealGamepadType(SDL_Gamepad *gamepad);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad object to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the gamepad type, or <b>SDL_GAMEPAD_TYPE_UNKNOWN</b> if it's not available.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRealGamepadTypeForID</b>(3)</p>
