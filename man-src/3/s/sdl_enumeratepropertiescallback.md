---
title: "SDL_EnumeratePropertiesCallback(3)"
name: "sdl_enumeratepropertiescallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_enumeratepropertiescallback/"
description: "SDL_EnumeratePropertiesCallback – A callback used to enumerate all the properties in a group of properties."
---

<p>SDL_EnumeratePropertiesCallback – A callback used to enumerate all the properties in a group of properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
typedef void (SDLCALL *SDL_EnumeratePropertiesCallback)(void *userdata, SDL_PropertiesID props, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>This callback is called from <b>SDL_EnumerateProperties</b>(), and is called once per property in the set.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an app-defined pointer passed to the callback.</dd> 
<dt><i>props</i></dt> 
<dd>the <b>SDL_PropertiesID</b> that is being enumerated.</dd> 
<dt><i>name</i></dt> 
<dd>the next property name in the enumeration.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p><b>SDL_EnumerateProperties</b> holds a lock on <b>props</b> during this callback.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EnumerateProperties</b>(3)</p>
