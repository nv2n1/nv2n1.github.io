---
title: "SDL_AssertionHandler(3)"
name: "sdl_assertionhandler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_assertionhandler/"
description: "SDL_AssertionHandler – A callback that fires when an SDL assertion fails."
---

<p>SDL_AssertionHandler – A callback that fires when an SDL assertion fails.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
typedef SDL_AssertState (SDLCALL *SDL_AssertionHandler)( const SDL_AssertData *data, void *userdata);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>a pointer to the <b>SDL_AssertData</b> structure corresponding to the current assertion.</dd> 
<dt><i>userdata</i></dt> 
<dd>what was passed as <b>userdata</b> to <b>SDL_SetAssertionHandler</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_AssertState</b> value indicating how to handle the failure.</p>
 <h2>THREAD SAFETY</h2>
<p>This callback may be called from any thread that triggers an assert at any time.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
