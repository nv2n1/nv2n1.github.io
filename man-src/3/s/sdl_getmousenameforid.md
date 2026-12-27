---
title: "SDL_GetMouseNameForID(3)"
name: "sdl_getmousenameforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getmousenameforid/"
description: "SDL_GetMouseNameForID – Get the name of a mouse."
---

<p>SDL_GetMouseNameForID – Get the name of a mouse.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
const char * SDL_GetMouseNameForID(SDL_MouseID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns &quot;&quot; if the mouse doesn't have a name.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the mouse instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the selected mouse, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetMice</b>(3)</p>
