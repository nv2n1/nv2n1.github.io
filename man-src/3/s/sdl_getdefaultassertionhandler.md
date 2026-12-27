---
title: "SDL_GetDefaultAssertionHandler(3)"
name: "sdl_getdefaultassertionhandler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdefaultassertionhandler/"
description: "SDL_GetDefaultAssertionHandler – Get the default assertion handler."
---

<p>SDL_GetDefaultAssertionHandler – Get the default assertion handler.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
SDL_AssertionHandler SDL_GetDefaultAssertionHandler(void);</code></pre><h2>DESCRIPTION</h2>
<p>This returns the function pointer that is called by default when an assertion is triggered. This is an internal function provided by SDL, that is used for assertions when <b>SDL_SetAssertionHandler</b>() hasn't been used to provide a different function.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the default <b>SDL_AssertionHandler</b> that is called when an assert triggers.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAssertionHandler</b>(3)</p>
