---
title: "SDL_GUIDToString(3)"
name: "sdl_guidtostring"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_guidtostring/"
description: "SDL_GUIDToString – Get an ASCII string representation for a given SDL_GUID."
---

<p>SDL_GUIDToString – Get an ASCII string representation for a given <b>SDL_GUID</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_guid.h&gt;
void SDL_GUIDToString(SDL_GUID guid, char *pszGUID, int cbGUID);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>guid</i></dt> 
<dd>the <b>SDL_GUID</b> you wish to convert to string.</dd> 
<dt><i>pszGUID</i></dt> 
<dd>buffer in which to write the ASCII string.</dd> 
<dt><i>cbGUID</i></dt> 
<dd>the size of pszGUID, should be at least 33 bytes.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StringToGUID</b>(3)</p>
