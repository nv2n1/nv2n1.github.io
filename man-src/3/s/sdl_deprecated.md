---
title: "SDL_DEPRECATED(3)"
name: "sdl_deprecated"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_deprecated/"
description: "SDL_DEPRECATED – A macro to tag a symbol as deprecated."
---

<p>SDL_DEPRECATED – A macro to tag a symbol as deprecated.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_DEPRECATED __attribute__((deprecated))</code></pre><h2>DESCRIPTION</h2>
<p>A function is marked deprecated by adding this macro to its declaration:</p>

<dl> 
 
<dd> <pre>extern SDL_DEPRECATED int ThisFunctionWasABadIdea(void);
    </pre> </dd>
</dl>
<p>Compilers with deprecation support can give a warning when a deprecated function is used. This symbol may be used in SDL's headers, but apps are welcome to use it for their own interfaces as well.</p>
<p>SDL, on occasion, might deprecate a function for various reasons. However, SDL never removes symbols before major versions, so deprecated interfaces in SDL3 will remain available until SDL4, where it would be expected an app would have to take steps to migrate anyhow.</p>
<p>On compilers without a deprecation mechanism, this is defined to nothing, and using a deprecated function will not generate a warning.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
