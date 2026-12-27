---
title: "SDL_GetAssertionHandler(3)"
name: "sdl_getassertionhandler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getassertionhandler/"
description: "SDL_GetAssertionHandler – Get the current assertion handler."
---

<p>SDL_GetAssertionHandler – Get the current assertion handler.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
SDL_AssertionHandler SDL_GetAssertionHandler(void **puserdata);</code></pre><h2>DESCRIPTION</h2>
<p>This returns the function pointer that is called when an assertion is triggered. This is either the value last passed to <b>SDL_SetAssertionHandler</b>(), or if no application-specified function is set, is equivalent to calling <b>SDL_GetDefaultAssertionHandler</b>().</p>
<p>The parameter <b>puserdata</b> is a pointer to a void*, which will store the &quot;userdata&quot; pointer that was passed to <b>SDL_SetAssertionHandler</b>(). This value will always be NULL for the default handler. If you don't care about this data, it is safe to pass a NULL pointer to this function to ignore it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>puserdata</i></dt> 
<dd>pointer which is filled with the &quot;userdata&quot; pointer that was passed to <b>SDL_SetAssertionHandler</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_AssertionHandler</b> that is called when an assert triggers.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAssertionHandler</b>(3)</p>
