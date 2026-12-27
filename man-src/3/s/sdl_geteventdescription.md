---
title: "SDL_GetEventDescription(3)"
name: "sdl_geteventdescription"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_geteventdescription/"
description: "SDL_GetEventDescription – Generate an English description of an event."
---

<p>SDL_GetEventDescription – Generate an English description of an event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
int SDL_GetEventDescription(const SDL_Event *event, char *buf, int buflen);</code></pre><h2>DESCRIPTION</h2>
<p>This will fill <b>buf</b> with a null-terminated string that might look something like this:</p>

<dl> 
 
<dd> <pre>SDL_EVENT_MOUSE_MOTION (timestamp=1140256324 windowid=2 which=0 state=0 x=492.99 y=139.09 xrel=52 yrel=6)
    </pre> </dd>
</dl>
<p>The exact format of the string is not guaranteed; it is intended for logging purposes, to be read by a human, and not parsed by a computer.</p>
<p>The returned value follows the same rules as <b>SDL_snprintf</b>(): <b>buf</b> will always be NULL-terminated (unless <b>buflen</b> is zero), and will be truncated if <b>buflen</b> is too small. The return code is the number of bytes needed for the complete string, not counting the NULL-terminator, whether the string was truncated or not. Unlike <b>SDL_snprintf</b>(), though, this function never returns -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>event</i></dt> 
<dd>an event to describe. May be NULL.</dd> 
<dt><i>buf</i></dt> 
<dd>the buffer to fill with the description string. May be NULL.</dd> 
<dt><i>buflen</i></dt> 
<dd>the maximum bytes that can be written to <b>buf</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns number of bytes needed for the full string, not counting the null-terminator byte.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
