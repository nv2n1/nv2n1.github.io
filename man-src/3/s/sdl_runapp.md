---
title: "SDL_RunApp(3)"
name: "sdl_runapp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_runapp/"
description: "SDL_RunApp – Initializes and launches an SDL application, by doing platform-specific initialization before calling your mainFunction and cleanups after it returns, if that is needed for a specific platform, otherwise it just calls mainFunction."
---

<p>SDL_RunApp – Initializes and launches an SDL application, by doing platform-specific initialization before calling your mainFunction and cleanups after it returns, if that is needed for a specific platform, otherwise it just calls mainFunction.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
int SDL_RunApp(int argc, char *argv[], SDL_main_func mainFunction, void *reserved);</code></pre><h2>DESCRIPTION</h2>
<p>You can use this if you want to use your own main() implementation without using <b>SDL_main</b> (like when using <b>SDL_MAIN_HANDLED</b>). When using this, you do <i>not</i> need <b>SDL_SetMainReady</b>().</p>
<p>If <b>argv</b> is NULL, SDL will provide command line arguments, either by querying the OS for them if possible, or supplying a filler array if not.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>argc</i></dt> 
<dd>the argc parameter from the application's main() function, or 0 if the platform's main-equivalent has no argc.</dd> 
<dt><i>argv</i></dt> 
<dd>the argv parameter from the application's main() function, or NULL if the platform's main-equivalent has no argv.</dd> 
<dt><i>mainFunction</i></dt> 
<dd>your SDL app's C-style main(). NOT the function you're calling this from! Its name doesn't matter; it doesn't literally have to be <b>main</b>.  </dd> 
<dt><i>reserved</i></dt> 
<dd>should be NULL (reserved for future use, will probably be platform-specific then).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the return value from mainFunction: 0 on success, otherwise failure; <b>SDL_GetError</b>() might have more information on the failure.</p>
 <h2>THREAD SAFETY</h2>
<p>Generally this is called once, near startup, from the process's initial thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
