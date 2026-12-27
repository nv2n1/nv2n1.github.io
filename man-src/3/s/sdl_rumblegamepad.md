---
title: "SDL_RumbleGamepad(3)"
name: "sdl_rumblegamepad"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rumblegamepad/"
description: "SDL_RumbleGamepad – Start a rumble effect on a gamepad."
---

<p>SDL_RumbleGamepad – Start a rumble effect on a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_RumbleGamepad(SDL_Gamepad *gamepad, Uint16 low_frequency_rumble, Uint16 high_frequency_rumble, Uint32 duration_ms);</code></pre><h2>DESCRIPTION</h2>
<p>Each call to this function cancels any previous rumble effect, and calling it with 0 intensity stops any rumbling.</p>
<p>This function requires you to process SDL events or call <b>SDL_UpdateJoysticks</b>() to update rumble state.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad to vibrate.</dd> 
<dt><i>low_frequency_rumble</i></dt> 
<dd>the intensity of the low frequency (left) rumble motor, from 0 to 0xFFFF.</dd> 
<dt><i>high_frequency_rumble</i></dt> 
<dd>the intensity of the high frequency (right) rumble motor, from 0 to 0xFFFF.</dd> 
<dt><i>duration_ms</i></dt> 
<dd>the duration of the rumble effect, in milliseconds.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
