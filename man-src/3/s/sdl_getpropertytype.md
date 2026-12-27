---
title: "SDL_GetPropertyType(3)"
name: "sdl_getpropertytype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getpropertytype/"
description: "SDL_GetPropertyType – Get the type of a property in a group of properties."
---

<p>SDL_GetPropertyType – Get the type of a property in a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
SDL_PropertyType SDL_GetPropertyType(SDL_PropertiesID props, const char *name);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to query.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the property to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the type of the property, or <b>SDL_PROPERTY_TYPE_INVALID</b> if it is not set.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HasProperty</b>(3)</p>
