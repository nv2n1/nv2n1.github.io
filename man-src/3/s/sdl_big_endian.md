---
title: "SDL_BIG_ENDIAN(3)"
name: "sdl_big_endian"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_big_endian/"
description: "SDL_BIG_ENDIAN – A value to represent bigendian byteorder."
---

<p>SDL_BIG_ENDIAN – A value to represent bigendian byteorder.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_endian.h&gt;
#define SDL_BIG_ENDIAN  4321</code></pre><h2>DESCRIPTION</h2>
<p>This is used with the preprocessor macro <b>SDL_BYTEORDER</b>, to determine a platform's byte ordering:</p>

<dl> 
 
<dd> <pre>#if SDL_BYTEORDER == SDL_BIG_ENDIAN
SDL_Log(&quot;This system is bigendian.&quot;);
#endif
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BYTEORDER</b>(3), <b>SDL_LIL_ENDIAN</b>(3)</p>
