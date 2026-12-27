---
title: "SDL_FLOATWORDORDER(3)"
name: "sdl_floatwordorder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_floatwordorder/"
description: "SDL_FLOATWORDORDER – A macro that reports the target system's floating point word order."
---

<p>SDL_FLOATWORDORDER – A macro that reports the target system's floating point word order.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_endian.h&gt;
#define SDL_FLOATWORDORDER   SDL_LIL_ENDIAN___or_maybe___SDL_BIG_ENDIAN</code></pre><h2>DESCRIPTION</h2>
<p>This is set to either <b>SDL_LIL_ENDIAN</b> or <b>SDL_BIG_ENDIAN</b> (and maybe other values in the future, if something else becomes popular). This can be tested with the preprocessor, so decisions can be made at compile time.</p>

<dl> 
 
<dd> <pre>#if SDL_FLOATWORDORDER == SDL_BIG_ENDIAN
SDL_Log(&quot;This system's floats are bigendian.&quot;);
#endif
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LIL_ENDIAN</b>(3), <b>SDL_BIG_ENDIAN</b>(3)</p>
