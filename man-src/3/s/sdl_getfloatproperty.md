---
title: "SDL_GetFloatProperty(3)"
name: "sdl_getfloatproperty"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getfloatproperty/"
description: "SDL_GetFloatProperty – Get a floating point property from a group of properties."
---

<p>SDL_GetFloatProperty – Get a floating point property from a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
float SDL_GetFloatProperty(SDL_PropertiesID props, const char *name, float default_value);</code></pre><h2>DESCRIPTION</h2>
<p>You can use <b>SDL_GetPropertyType</b>() to query whether the property exists and is a floating point property.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to query.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the property to query.</dd> 
<dt><i>default_value</i></dt> 
<dd>the default value of the property.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the value of the property, or <b>default_value</b> if it is not set or not a float property.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPropertyType</b>(3), <b>SDL_HasProperty</b>(3), <b>SDL_SetFloatProperty</b>(3)</p>
