---
title: "SDL_LIL_ENDIAN(3)"
name: "sdl_lil_endian"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_lil_endian/"
description: "SDL_LIL_ENDIAN – A value to represent littleendian byteorder."
---

<p>SDL_LIL_ENDIAN – A value to represent littleendian byteorder.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_endian.h&gt;
#define SDL_LIL_ENDIAN  1234</code></pre><h2>DESCRIPTION</h2>
<p>This is used with the preprocessor macro <b>SDL_BYTEORDER</b>, to determine a platform's byte ordering:</p>

<dl> 
 
<dd> <pre>#if SDL_BYTEORDER == SDL_LIL_ENDIAN
SDL_Log(&quot;This system is littleendian.&quot;);
#endif
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BYTEORDER</b>(3), <b>SDL_BIG_ENDIAN</b>(3)</p>
