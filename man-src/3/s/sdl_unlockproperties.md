---
title: "SDL_UnlockProperties(3)"
name: "sdl_unlockproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unlockproperties/"
description: "SDL_UnlockProperties – Unlock a group of properties."
---

<p>SDL_UnlockProperties – Unlock a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
void SDL_UnlockProperties(SDL_PropertiesID props);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to unlock.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockProperties</b>(3)</p>
