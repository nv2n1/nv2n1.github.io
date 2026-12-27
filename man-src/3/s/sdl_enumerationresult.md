---
title: "SDL_EnumerationResult(3)"
name: "sdl_enumerationresult"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_enumerationresult/"
description: "SDL_EnumerationResult – Possible results from an enumeration callback."
---

<p>SDL_EnumerationResult – Possible results from an enumeration callback.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
typedef enum SDL_EnumerationResult
{
    SDL_ENUM_CONTINUE,   /**&lt; Value that requests that enumeration continue. */
    SDL_ENUM_SUCCESS,    /**&lt; Value that requests that enumeration stop, successfully. */
    SDL_ENUM_FAILURE     /**&lt; Value that requests that enumeration stop, as a failure. */
} SDL_EnumerationResult;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EnumerateDirectoryCallback</b>(3type)</p>
