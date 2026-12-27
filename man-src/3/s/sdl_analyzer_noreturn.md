---
title: "SDL_ANALYZER_NORETURN(3)"
name: "sdl_analyzer_noreturn"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_analyzer_noreturn/"
description: "SDL_ANALYZER_NORETURN – A macro to tag a function as never-returning (for analysis purposes)."
---

<p>SDL_ANALYZER_NORETURN – A macro to tag a function as never-returning (for analysis purposes).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_ANALYZER_NORETURN __attribute__((analyzer_noreturn))</code></pre><h2>DESCRIPTION</h2>
<p>This is almost identical to <b>SDL_NORETURN</b>, except functions marked with this _can_ actually return. The difference is that this isn't used for code generation, but rather static analyzers use this information to assume truths about program state and available code paths. Specifically, this tag is useful for writing an assertion mechanism. Indeed, <b>SDL_assert</b> uses this tag behind the scenes. Generally, apps that don't understand the specific use-case for this tag should avoid using it directly.</p>
<p>On compilers without analyzer_noreturn support, this is defined to nothing.</p>
<p>This symbol is used in SDL's headers, but apps and other libraries are welcome to use it for their own interfaces as well.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
