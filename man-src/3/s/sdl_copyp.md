---
title: "SDL_copyp(3)"
name: "sdl_copyp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_copyp/"
description: "SDL_copyp – A macro to copy memory between objects, with basic type checking."
---

<p>SDL_copyp – A macro to copy memory between objects, with basic type checking.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_copyp(dst, src)                                                                 \
    { SDL_COMPILE_TIME_ASSERT(SDL_copyp, sizeof (*(dst)) == sizeof (*(src))); }             \
    SDL_memcpy((dst), (src), sizeof(*(src)))</code></pre><h2>DESCRIPTION</h2>
<p><b>SDL_memcpy</b> and <b>SDL_memmove</b> do not care where you copy memory to and from, which can lead to bugs. This macro aims to avoid most of those bugs by making sure that the source and destination are both pointers to objects that are the same size. It does not check that the objects are the same _type_, just that the copy will not overflow either object.</p>
<p>The size check happens at compile time, and the compiler will throw an error if the objects are different sizes.</p>
<p>Generally this is intended to copy a single object, not an array.</p>
<p>This macro looks like it double-evaluates its parameters, but the extras them are in <b>sizeof</b> sections, which generate no code nor side-effects.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>a pointer to the destination object. Must not be NULL.</dd> 
<dt><i>src</i></dt> 
<dd>a pointer to the source object. Must not be NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
