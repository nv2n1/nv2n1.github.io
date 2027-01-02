---
title: "MIX_Init(3)"
name: "mix_init"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_init/"
description: "MIX_Init – Initialize the SDL_mixer library."
---

<p>MIX_Init – Initialize the SDL_mixer library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
bool MIX_Init(void);</code></pre><h2>DESCRIPTION</h2>
<p>This must be successfully called once before (almost) any other SDL_mixer function can be used.</p>
<p>It is safe to call this multiple times; the library will only initialize once, and won't deinitialize until <b>MIX_Quit</b>() has been called a matching number of times. Extra attempts to init report success.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>MIX_Quit</b>(3)</p>
