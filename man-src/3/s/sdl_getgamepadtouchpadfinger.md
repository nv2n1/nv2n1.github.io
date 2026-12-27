---
title: "SDL_GetGamepadTouchpadFinger(3)"
name: "sdl_getgamepadtouchpadfinger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadtouchpadfinger/"
description: "SDL_GetGamepadTouchpadFinger – Get the current state of a finger on a touchpad on a gamepad."
---

<p>SDL_GetGamepadTouchpadFinger – Get the current state of a finger on a touchpad on a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_GetGamepadTouchpadFinger(SDL_Gamepad *gamepad, int touchpad, int finger, bool *down, float *x, float *y, float *pressure);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad.</dd> 
<dt><i>touchpad</i></dt> 
<dd>a touchpad.</dd> 
<dt><i>finger</i></dt> 
<dd>a finger.</dd> 
<dt><i>down</i></dt> 
<dd>a pointer filled with true if the finger is down, false otherwise, may be NULL.</dd> 
<dt><i>x</i></dt> 
<dd>a pointer filled with the x position, normalized 0 to 1, with the origin in the upper left, may be NULL.</dd> 
<dt><i>y</i></dt> 
<dd>a pointer filled with the y position, normalized 0 to 1, with the origin in the upper left, may be NULL.</dd> 
<dt><i>pressure</i></dt> 
<dd>a pointer filled with pressure value, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetNumGamepadTouchpadFingers</b>(3)</p>
