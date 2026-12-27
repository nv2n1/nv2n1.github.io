---
title: "SDL_COMPILE_TIME_ASSERT(3)"
name: "sdl_compile_time_assert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_compile_time_assert/"
description: "SDL_COMPILE_TIME_ASSERT – A compile-time assertion."
---

<p>SDL_COMPILE_TIME_ASSERT – A compile-time assertion.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_COMPILE_TIME_ASSERT(name, x) FailToCompileIf_x_IsFalse(x)</code></pre><h2>DESCRIPTION</h2>
<p>This can check constant values _known to the compiler at build time_ for correctness, and end the compile with the error if they fail.</p>
<p>Often times these are used to verify basic truths, like the size of a datatype is what is expected:</p>

<dl> 
 
<dd> <pre>SDL_COMPILE_TIME_ASSERT(uint32_size, sizeof(Uint32) == 4);
    </pre> </dd>
</dl>
<p>The <b>name</b> parameter must be a valid C symbol, and must be unique across all compile-time asserts in the same compilation unit (one run of the compiler), or the build might fail with cryptic errors on some targets. This is used with a C language trick that works on older compilers that don't support better assertion techniques.</p>
<p>If you need an assertion that operates at runtime, on variable data, you should try <b>SDL_assert</b> instead.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>a unique identifier for this assertion.</dd> 
<dt><i>x</i></dt> 
<dd>the value to test. Must be a boolean value.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This macro doesn't generate any code to run.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_assert</b>(3)</p>
