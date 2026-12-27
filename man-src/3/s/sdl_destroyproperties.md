---
title: "SDL_DestroyProperties(3)"
name: "sdl_destroyproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroyproperties/"
description: "SDL_DestroyProperties – Destroy a group of properties."
---

<p>SDL_DestroyProperties – Destroy a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
void SDL_DestroyProperties(SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>All properties are deleted and their cleanup functions will be called, if any.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should not be called while these properties are locked or other threads might be setting or getting values from these properties.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProperties</b>(3)</p>
