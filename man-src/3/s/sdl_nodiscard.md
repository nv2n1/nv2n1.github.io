---
title: "SDL_NODISCARD(3)"
name: "sdl_nodiscard"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_nodiscard/"
description: "SDL_NODISCARD – A macro to tag a function's return value as critical."
---

<p>SDL_NODISCARD – A macro to tag a function's return value as critical.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_NODISCARD [[nodiscard]]</code></pre><h2>DESCRIPTION</h2>
<p>This is a hint to the compiler that a function's return value should not be ignored.</p>
<p>If an NODISCARD function's return value is thrown away (the function is called as if it returns <b>void</b>), the compiler will issue a warning.</p>
<p>While it's generally good practice to check return values for errors, often times legitimate programs do not for good reasons. Be careful about what functions are tagged as NODISCARD. It operates best when used on a function that's failure is surprising and catastrophic; a good example would be a program that checks the return values of all its file write function calls but not the call to close the file, which it assumes incorrectly never fails.</p>
<p>Function callers that want to throw away a NODISCARD return value can call the function with a <b>(void)</b> cast, which informs the compiler the act is intentional.</p>
<p>On compilers without nodiscard support, this is defined to nothing.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
