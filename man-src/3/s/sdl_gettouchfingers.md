---
title: "SDL_GetTouchFingers(3)"
name: "sdl_gettouchfingers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettouchfingers/"
description: "SDL_GetTouchFingers – Get a list of active fingers for a given touch device."
---

<p>SDL_GetTouchFingers – Get a list of active fingers for a given touch device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_touch.h&gt;
SDL_Finger ** SDL_GetTouchFingers(SDL_TouchID touchID, int *count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>touchID</i></dt> 
<dd>the ID of a touch device.</dd> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of fingers returned, can be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a NULL terminated array of <b>SDL_Finger</b> pointers or NULL on failure; call <b>SDL_GetError</b>() for more information. This is a single allocation that should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
