---
title: "SDL_StringToGUID(3)"
name: "sdl_stringtoguid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_stringtoguid/"
description: "SDL_StringToGUID – Convert a GUID string into a SDL_GUID structure."
---

<p>SDL_StringToGUID – Convert a GUID string into a <b>SDL_GUID</b> structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_guid.h&gt;
SDL_GUID SDL_StringToGUID(const char *pchGUID);</code></pre><h2>DESCRIPTION</h2>
<p>Performs no error checking. If this function is given a string containing an invalid GUID, the function will silently succeed, but the GUID generated will not be useful.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>pchGUID</i></dt> 
<dd>string containing an ASCII representation of a GUID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a <b>SDL_GUID</b> structure.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GUIDToString</b>(3)</p>
