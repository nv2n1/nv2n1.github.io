---
title: "SDL_PROP_NAME_STRING(3)"
name: "sdl_prop_name_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_prop_name_string/"
description: "SDL_PROP_NAME_STRING – A generic property for naming things."
---

<p>SDL_PROP_NAME_STRING – A generic property for naming things.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_properties.h&gt;
#define SDL_PROP_NAME_STRING "SDL.name"</code></pre><h2>DESCRIPTION</h2>
<p>This property is intended to be added to any <b>SDL_PropertiesID</b> that needs a generic name associated with the property set. It is not guaranteed that any property set will include this key, but it is convenient to have a standard key that any piece of code could reasonably agree to use.</p>
<p>For example, the properties associated with an <b>SDL_Texture</b> might have a name string of &quot;player sprites&quot;, or an <b>SDL_AudioStream</b> might have &quot;background music&quot;, etc. This might also be useful for an <b>SDL_IOStream</b> to list the path to its asset.</p>
<p>There is no format for the value set with this key; it is expected to be human-readable and informational in nature, possibly for logging or debugging purposes.</p>
<p>SDL does not currently set this property on any objects it creates, but this may change in later versions; it is currently expected that apps and external libraries will take advantage of it, when appropriate.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.4.0.</p>
