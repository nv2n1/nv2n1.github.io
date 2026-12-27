---
title: "SDL_DateFormat(3)"
name: "sdl_dateformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_dateformat/"
description: "SDL_DateFormat – The preferred date format of the current system locale."
---

<p>SDL_DateFormat – The preferred date format of the current system locale.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
typedef enum SDL_DateFormat
{
    SDL_DATE_FORMAT_YYYYMMDD = 0, /**&lt; Year/Month/Day */
    SDL_DATE_FORMAT_DDMMYYYY = 1, /**&lt; Day/Month/Year */
    SDL_DATE_FORMAT_MMDDYYYY = 2  /**&lt; Month/Day/Year */
} SDL_DateFormat;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDateTimeLocalePreferences</b>(3)</p>
