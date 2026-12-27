---
title: "SDL_GetStringProperty(3)"
name: "sdl_getstringproperty"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getstringproperty/"
description: "SDL_GetStringProperty – Get a string property from a group of properties."
---

<p>SDL_GetStringProperty – Get a string property from a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
const char * SDL_GetStringProperty(SDL_PropertiesID props, const char *name, const char *default_value);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to query.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the property to query.</dd> 
<dt><i>default_value</i></dt> 
<dd>the default value of the property.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the value of the property, or <b>default_value</b> if it is not set or not a string property.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, although the data returned is not protected and could potentially be freed if you call <b>SDL_SetStringProperty</b>() or <b>SDL_ClearProperty</b>() on these properties from another thread. If you need to avoid this, use <b>SDL_LockProperties</b>() and <b>SDL_UnlockProperties</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPropertyType</b>(3), <b>SDL_HasProperty</b>(3), <b>SDL_SetStringProperty</b>(3)</p>
