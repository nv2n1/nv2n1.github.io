---
title: "SDL_TimeFormat(3)"
name: "sdl_timeformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_timeformat/"
description: "SDL_TimeFormat – The preferred time format of the current system locale."
---

<p>SDL_TimeFormat – The preferred time format of the current system locale.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
typedef enum SDL_TimeFormat
{
    SDL_TIME_FORMAT_24HR = 0, /**&lt; 24 hour time */
    SDL_TIME_FORMAT_12HR = 1  /**&lt; 12 hour time */
} SDL_TimeFormat;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDateTimeLocalePreferences</b>(3)</p>
