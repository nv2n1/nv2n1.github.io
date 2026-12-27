---
title: "SDL_SetFloatProperty(3)"
name: "sdl_setfloatproperty"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setfloatproperty/"
description: "SDL_SetFloatProperty – Set a floating point property in a group of properties."
---

<p>SDL_SetFloatProperty – Set a floating point property in a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
bool SDL_SetFloatProperty(SDL_PropertiesID props, const char *name, float value);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to modify.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the property to modify.</dd> 
<dt><i>value</i></dt> 
<dd>the new value of the property.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetFloatProperty</b>(3)</p>
