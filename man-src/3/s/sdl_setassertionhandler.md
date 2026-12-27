---
title: "SDL_SetAssertionHandler(3)"
name: "sdl_setassertionhandler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setassertionhandler/"
description: "SDL_SetAssertionHandler – Set an application-defined assertion handler."
---

<p>SDL_SetAssertionHandler – Set an application-defined assertion handler.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
void SDL_SetAssertionHandler(
                SDL_AssertionHandler handler,
                void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This function allows an application to show its own assertion UI and/or force the response to an assertion failure. If the application doesn't provide this, SDL will try to do the right thing, popping up a system-specific GUI dialog, and probably minimizing any fullscreen windows.</p>
<p>This callback may fire from any thread, but it runs wrapped in a mutex, so it will only fire from one thread at a time.</p>
<p>This callback is NOT reset to SDL's internal handler upon <b>SDL_Quit</b>()!</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>handler</i></dt> 
<dd>the <b>SDL_AssertionHandler</b> function to call when an assertion fails or NULL for the default handler.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that is passed to <b>handler</b>.  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAssertionHandler</b>(3)</p>
