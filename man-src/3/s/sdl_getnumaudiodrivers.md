---
title: "SDL_GetNumAudioDrivers(3)"
name: "sdl_getnumaudiodrivers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumaudiodrivers/"
description: "SDL_GetNumAudioDrivers – Use this function to get the number of built-in audio drivers."
---

<p>SDL_GetNumAudioDrivers – Use this function to get the number of built-in audio drivers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
int SDL_GetNumAudioDrivers(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a hardcoded number. This never returns a negative value; if there are no drivers compiled into this build of SDL, this function returns zero. The presence of a driver in this list does not mean it will function, it just means SDL is capable of interacting with that interface. For example, a build of SDL might have esound support, but if there's no esound server available, SDL's esound driver would fail if used.</p>
<p>By default, SDL tries all drivers, in its preferred order, until one is found to be usable.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the number of built-in audio drivers.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAudioDriver</b>(3)</p>
