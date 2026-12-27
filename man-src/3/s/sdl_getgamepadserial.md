---
title: "SDL_GetGamepadSerial(3)"
name: "sdl_getgamepadserial"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadserial/"
description: "SDL_GetGamepadSerial – Get the serial number of an opened gamepad, if available."
---

<p>SDL_GetGamepadSerial – Get the serial number of an opened gamepad, if available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
const char * SDL_GetGamepadSerial(SDL_Gamepad *gamepad);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the serial number of the gamepad, or NULL if it is not available.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad object to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the serial number, or NULL if unavailable.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
