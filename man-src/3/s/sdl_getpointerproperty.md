---
title: "SDL_GetPointerProperty(3)"
name: "sdl_getpointerproperty"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getpointerproperty/"
description: "SDL_GetPointerProperty – Get a pointer property from a group of properties."
---

<p>SDL_GetPointerProperty – Get a pointer property from a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
void * SDL_GetPointerProperty(SDL_PropertiesID props, const char *name, void *default_value);</code></pre><h2>DESCRIPTION</h2>
<p>By convention, the names of properties that SDL exposes on objects will start with &quot;SDL.&quot;, and properties that SDL uses internally will start with &quot;SDL.internal.&quot;. These should be considered read-only and should not be modified by applications.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to query.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the property to query.</dd> 
<dt><i>default_value</i></dt> 
<dd>the default value of the property.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the value of the property, or <b>default_value</b> if it is not set or not a pointer property.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, although the data returned is not protected and could potentially be freed if you call <b>SDL_SetPointerProperty</b>() or <b>SDL_ClearProperty</b>() on these properties from another thread. If you need to avoid this, use <b>SDL_LockProperties</b>() and <b>SDL_UnlockProperties</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetBooleanProperty</b>(3), <b>SDL_GetFloatProperty</b>(3), <b>SDL_GetNumberProperty</b>(3), <b>SDL_GetPropertyType</b>(3), <b>SDL_GetStringProperty</b>(3), <b>SDL_HasProperty</b>(3), <b>SDL_SetPointerProperty</b>(3)</p>
