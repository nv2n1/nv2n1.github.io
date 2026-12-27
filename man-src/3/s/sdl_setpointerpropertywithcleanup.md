---
title: "SDL_SetPointerPropertyWithCleanup(3)"
name: "sdl_setpointerpropertywithcleanup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setpointerpropertywithcleanup/"
description: "SDL_SetPointerPropertyWithCleanup – Set a pointer property in a group of properties with a cleanup function that is called when the property is deleted."
---

<p>SDL_SetPointerPropertyWithCleanup – Set a pointer property in a group of properties with a cleanup function that is called when the property is deleted.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
bool SDL_SetPointerPropertyWithCleanup(SDL_PropertiesID props, const char *name, void *value, SDL_CleanupPropertyCallback cleanup, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>The cleanup function is also called if setting the property fails for any reason.</p>
<p>For simply setting basic data types, like numbers, bools, or strings, use <b>SDL_SetNumberProperty</b>, <b>SDL_SetBooleanProperty</b>, or <b>SDL_SetStringProperty</b> instead, as those functions will handle cleanup on your behalf. This function is only for more complex, custom data.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to modify.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the property to modify.</dd> 
<dt><i>value</i></dt> 
<dd>the new value of the property, or NULL to delete the property.</dd> 
<dt><i>cleanup</i></dt> 
<dd>the function to call when this property is deleted, or NULL if no cleanup is necessary.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that is passed to the cleanup function.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPointerProperty</b>(3), <b>SDL_SetPointerProperty</b>(3), <b>SDL_CleanupPropertyCallback</b>(3type)</p>
