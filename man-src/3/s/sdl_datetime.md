---
title: "SDL_DateTime(3)"
name: "sdl_datetime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_datetime/"
description: "SDL_DateTime – A structure holding a calendar date and time broken down into its components."
---

<p>SDL_DateTime – A structure holding a calendar date and time broken down into its components.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
typedef struct SDL_DateTime
{
    int year;                  /**&lt; Year */
    int month;                 /**&lt; Month [01-12] */
    int day;                   /**&lt; Day of the month [01-31] */
    int hour;                  /**&lt; Hour [0-23] */
    int minute;                /**&lt; Minute [0-59] */
    int second;                /**&lt; Seconds [0-60] */
    int nanosecond;            /**&lt; Nanoseconds [0-999999999] */
    int day_of_week;           /**&lt; Day of the week [0-6] (0 being Sunday) */
    int utc_offset;            /**&lt; Seconds east of UTC */
} SDL_DateTime;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
