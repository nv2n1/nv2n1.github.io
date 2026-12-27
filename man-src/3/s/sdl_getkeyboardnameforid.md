---
title: "SDL_GetKeyboardNameForID(3)"
name: "sdl_getkeyboardnameforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getkeyboardnameforid/"
description: "SDL_GetKeyboardNameForID – Get the name of a keyboard."
---

<p>SDL_GetKeyboardNameForID – Get the name of a keyboard.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
const char * SDL_GetKeyboardNameForID(SDL_KeyboardID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns &quot;&quot; if the keyboard doesn't have a name.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the keyboard instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the selected keyboard or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetKeyboards</b>(3)</p>
