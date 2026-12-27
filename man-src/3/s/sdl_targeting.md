---
title: "SDL_TARGETING(3)"
name: "sdl_targeting"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_targeting/"
description: "SDL_TARGETING – A macro to tag a function as targeting a specific CPU architecture."
---

<p>SDL_TARGETING – A macro to tag a function as targeting a specific CPU architecture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_intrin.h&gt;
#define SDL_TARGETING(x) __attribute__((target(x)))</code></pre><h2>DESCRIPTION</h2>
<p>This is a hint to the compiler that a function should be built with support for a CPU instruction set that might be different than the rest of the program.</p>
<p>The particulars of this are explained in the GCC documentation:</p>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Function-Attributes.html#index-target-function-attribute</p>
<p>An example of using this feature is to turn on SSE2 support for a specific function, even if the rest of the source code is not compiled to use SSE2 code:</p>

<dl> 
 
<dd> <pre>#ifdef SDL_SSE2_INTRINSICS
static void SDL_TARGETING(&quot;sse2&quot;) DoSomethingWithSSE2(char *x) {
   ...use SSE2 intrinsic functions, etc...
}
#endif
// later...
#ifdef SDL_SSE2_INTRINSICS
if (SDL_HasSSE2()) {
    DoSomethingWithSSE2(str);
}
#endif
    </pre> </dd>
</dl>
<p>The application is, on a whole, built without SSE2 instructions, so it will run on Intel machines that don't support SSE2. But then at runtime, it checks if the system supports the instructions, and then calls into a function that uses SSE2 opcodes. The ifdefs make sure that this code isn't used on platforms that don't have SSE2 at all.</p>
<p>On compilers without target support, this is defined to nothing.</p>
<p>This symbol is used by SDL internally, but apps and other libraries are welcome to use it for their own interfaces as well.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
