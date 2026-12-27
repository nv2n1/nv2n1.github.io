---
title: "SDL_PowerState(3)"
name: "sdl_powerstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_powerstate/"
description: "SDL_PowerState – The basic state for the system's power supply."
---

<p>SDL_PowerState – The basic state for the system's power supply.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_power.h&gt;
typedef enum SDL_PowerState
{
    SDL_POWERSTATE_ERROR = -1,   /**&lt; error determining power status */
    SDL_POWERSTATE_UNKNOWN,      /**&lt; cannot determine power status */
    SDL_POWERSTATE_ON_BATTERY,   /**&lt; Not plugged in, running on the battery */
    SDL_POWERSTATE_NO_BATTERY,   /**&lt; Plugged in, no battery available */
    SDL_POWERSTATE_CHARGING,     /**&lt; Plugged in, charging battery */
    SDL_POWERSTATE_CHARGED       /**&lt; Plugged in, battery charged */
} SDL_PowerState;</code></pre><h2>DESCRIPTION</h2>
<p>These are results returned by <b>SDL_GetPowerInfo</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
