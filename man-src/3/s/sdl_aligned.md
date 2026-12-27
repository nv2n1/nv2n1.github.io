---
title: "SDL_ALIGNED(3)"
name: "sdl_aligned"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_aligned/"
description: "SDL_ALIGNED – A macro to specify data alignment."
---

<p>SDL_ALIGNED – A macro to specify data alignment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_ALIGNED(x) __attribute__((aligned(x)))</code></pre><h2>DESCRIPTION</h2>
<p>This informs the compiler that a given datatype or variable must be aligned to a specific byte count.</p>
<p>For example:</p>

<dl> 
 
<dd> <pre>// make sure this is struct is aligned to 16 bytes for SIMD access.
typedef struct {
   float x, y, z, w;
} SDL_ALIGNED(16) MySIMDAlignedData;
// make sure this one field in a struct is aligned to 16 bytes for SIMD access.
typedef struct {
   SomeStuff stuff;
   float SDL_ALIGNED(16) position[4];
   SomeOtherStuff other_stuff;
} MyStruct;
// make sure this variable is aligned to 32 bytes.
int SDL_ALIGNED(32) myval = 0;
    </pre> </dd>
</dl>
<p>Alignment is only guaranteed for things the compiler places: local variables on the stack and global/static variables. To dynamically allocate something that respects this alignment, use <b>SDL_aligned_alloc</b>() or some other mechanism.</p>
<p>On compilers without alignment support, this macro is defined to an invalid symbol, to make it clear that the current compiler is likely to generate incorrect code when it sees this macro.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the byte count to align to, so the data's address will be a multiple of this value.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.4.0.</p>
