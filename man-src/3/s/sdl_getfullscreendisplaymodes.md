---
title: "SDL_GetFullscreenDisplayModes(3)"
name: "sdl_getfullscreendisplaymodes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getfullscreendisplaymodes/"
description: "SDL_GetFullscreenDisplayModes – Get a list of fullscreen display modes available on a display."
---

<p>SDL_GetFullscreenDisplayModes – Get a list of fullscreen display modes available on a display.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_DisplayMode ** SDL_GetFullscreenDisplayModes(SDL_DisplayID displayID, int *count);</code></pre><h2>DESCRIPTION</h2>
<p>The display modes are sorted in this priority:</p>
<p>• w -&gt; largest to smallest</p>
<p>• h -&gt; largest to smallest</p>
<p>• bits per pixel -&gt; more colors to fewer colors</p>
<p>• packed pixel layout -&gt; largest to smallest</p>
<p>• refresh rate -&gt; highest to lowest</p>
<p>• pixel density -&gt; lowest to highest</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>displayID</i></dt> 
<dd>the instance ID of the display to query.</dd> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of display modes returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a NULL terminated array of display mode pointers or NULL on failure; call <b>SDL_GetError</b>() for more information. This is a single allocation that should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDisplays</b>(3)</p>
