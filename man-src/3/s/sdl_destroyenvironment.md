---
title: "SDL_DestroyEnvironment(3)"
name: "sdl_destroyenvironment"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroyenvironment/"
description: "SDL_DestroyEnvironment – Destroy a set of environment variables."
---

<p>SDL_DestroyEnvironment – Destroy a set of environment variables.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
void SDL_DestroyEnvironment(SDL_Environment *env);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>env</i></dt> 
<dd>the environment to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as long as the environment is no longer in use.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateEnvironment</b>(3)</p>
