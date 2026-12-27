---
title: "SDL_InvalidParamError(3)"
name: "sdl_invalidparamerror"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_invalidparamerror/"
description: "SDL_InvalidParamError – A macro to standardize error reporting on unsupported operations."
---

<p>SDL_InvalidParamError – A macro to standardize error reporting on unsupported operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_error.h&gt;
#define SDL_InvalidParamError(param)    SDL_SetError("Parameter '%s' is invalid", (param))</code></pre><h2>DESCRIPTION</h2>
<p>This simply calls <b>SDL_SetError</b>() with a standardized error string, for convenience, consistency, and clarity.</p>
<p>A common usage pattern inside SDL is this:</p>

<dl> 
 
<dd> <pre>bool MyFunction(const char *str) {
    if (!str) {
        return SDL_InvalidParamError(&quot;str&quot;);  // returns false.
    }
    DoSomething(str);
    return true;
}
    </pre> </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
