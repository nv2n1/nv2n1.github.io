---
title: "SDL_GetGamepadPowerInfo(3)"
name: "sdl_getgamepadpowerinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadpowerinfo/"
description: "SDL_GetGamepadPowerInfo – Get the battery state of a gamepad."
---

<p>SDL_GetGamepadPowerInfo – Get the battery state of a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_PowerState SDL_GetGamepadPowerInfo(SDL_Gamepad *gamepad, int *percent);</code></pre><h2>DESCRIPTION</h2>
<p>You should never take a battery status as absolute truth. Batteries (especially failing batteries) are delicate hardware, and the values reported here are best estimates based on what that hardware reports. It's not uncommon for older batteries to lose stored power much faster than it reports, or completely drain when reporting it has 20 percent left, etc.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad object to query.</dd> 
<dt><i>percent</i></dt> 
<dd>a pointer filled in with the percentage of battery life left, between 0 and 100, or NULL to ignore. This will be filled in with -1 we can't determine a value or there is no battery.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current battery state.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
