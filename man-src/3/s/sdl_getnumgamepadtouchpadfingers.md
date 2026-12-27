---
title: "SDL_GetNumGamepadTouchpadFingers(3)"
name: "sdl_getnumgamepadtouchpadfingers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumgamepadtouchpadfingers/"
description: "SDL_GetNumGamepadTouchpadFingers – Get the number of supported simultaneous fingers on a touchpad on a game gamepad."
---

<p>SDL_GetNumGamepadTouchpadFingers – Get the number of supported simultaneous fingers on a touchpad on a game gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
int SDL_GetNumGamepadTouchpadFingers(SDL_Gamepad *gamepad, int touchpad);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad.</dd> 
<dt><i>touchpad</i></dt> 
<dd>a touchpad.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns number of supported simultaneous fingers.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadTouchpadFinger</b>(3), <b>SDL_GetNumGamepadTouchpads</b>(3)</p>
