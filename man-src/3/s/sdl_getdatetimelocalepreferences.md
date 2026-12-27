---
title: "SDL_GetDateTimeLocalePreferences(3)"
name: "sdl_getdatetimelocalepreferences"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdatetimelocalepreferences/"
description: "SDL_GetDateTimeLocalePreferences – Gets the current preferred date and time format for the system locale."
---

<p>SDL_GetDateTimeLocalePreferences – Gets the current preferred date and time format for the system locale.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
bool SDL_GetDateTimeLocalePreferences(SDL_DateFormat *dateFormat, SDL_TimeFormat *timeFormat);</code></pre><h2>DESCRIPTION</h2>
<p>This might be a &quot;slow&quot; call that has to query the operating system. It's best to ask for this once and save the results. However, the preferred formats can change, usually because the user has changed a system preference outside of your program.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dateFormat</i></dt> 
<dd>a pointer to the <b>SDL_DateFormat</b> to hold the returned date format, may be NULL.</dd> 
<dt><i>timeFormat</i></dt> 
<dd>a pointer to the <b>SDL_TimeFormat</b> to hold the returned time format, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
