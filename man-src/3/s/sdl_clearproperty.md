---
title: "SDL_ClearProperty(3)"
name: "sdl_clearproperty"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_clearproperty/"
description: "SDL_ClearProperty – Clear a property from a group of properties."
---

<p>SDL_ClearProperty – Clear a property from a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
bool SDL_ClearProperty(SDL_PropertiesID props, const char *name);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to modify.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the property to clear.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
