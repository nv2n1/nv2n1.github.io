---
title: "SDL_EnumerateProperties(3)"
name: "sdl_enumerateproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_enumerateproperties/"
description: "SDL_EnumerateProperties – Enumerate the properties contained in a group of properties."
---

<p>SDL_EnumerateProperties – Enumerate the properties contained in a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
bool SDL_EnumerateProperties(SDL_PropertiesID props, SDL_EnumeratePropertiesCallback callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>The callback function is called for each property in the group of properties. The properties are locked during enumeration.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to query.</dd> 
<dt><i>callback</i></dt> 
<dd>the function to call for each property.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that is passed to <b>callback</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
