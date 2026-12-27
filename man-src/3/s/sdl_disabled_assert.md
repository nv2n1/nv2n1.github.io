---
title: "SDL_disabled_assert(3)"
name: "sdl_disabled_assert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_disabled_assert/"
description: "SDL_disabled_assert – The macro used when an assertion is disabled."
---

<p>SDL_disabled_assert – The macro used when an assertion is disabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_disabled_assert(condition) \
    do { (void) sizeof ((condition) ? 1 : 0); } while (SDL_NULL_WHILE_LOOP_CONDITION)</code></pre><h2>DESCRIPTION</h2>
<p>This isn't for direct use by apps, but this is the code that is inserted when an <b>SDL_assert</b> is disabled (perhaps in a release build).</p>
<p>The code does nothing, but wraps <b>condition</b> in a sizeof operator, which generates no code and has no side effects, but avoid compiler warnings about unused variables, and still checks syntax even when disabled.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>condition</i></dt> 
<dd>the condition to assert (but not actually run here).</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
