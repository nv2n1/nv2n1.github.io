---
title: "sdl_getkeyname(3)"
name: "sdl_getkeyname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getkeyname/"
description: "SDL_GetKeyName – Get a human-readable name for a key."
---

<p>SDL_GetKeyName – Get a human-readable name for a key.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
const char * SDL_GetKeyName(SDL_Keycode key);</code></pre><h2>DESCRIPTION</h2>
<p>If the key doesn't have a name, this function returns an empty string (&quot;&quot;).</p>
<p>Letters will be presented in their uppercase form, if applicable.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>key</i></dt> 
<dd>the desired <b>SDL_Keycode</b> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a UTF-8 encoded string of the key name.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetKeyFromName</b>(3), <b>SDL_GetKeyFromScancode</b>(3), <b>SDL_GetScancodeFromKey</b>(3)</p>
