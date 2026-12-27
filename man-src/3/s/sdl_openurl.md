---
title: "SDL_OpenURL(3)"
name: "sdl_openurl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_openurl/"
description: "SDL_OpenURL – Open a URL/URI in the browser or other appropriate external application."
---

<p>SDL_OpenURL – Open a URL/URI in the browser or other appropriate external application.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_misc.h&gt;
bool SDL_OpenURL(const char *url);</code></pre><h2>DESCRIPTION</h2>
<p>Open a URL in a separate, system-provided application. How this works will vary wildly depending on the platform. This will likely launch what makes sense to handle a specific URL's protocol (a web browser for <b>http://</b>, etc), but it might also be able to launch file managers for directories and other things.</p>
<p>What happens when you open a URL varies wildly as well: your game window may lose focus (and may or may not lose focus if your game was fullscreen or grabbing input at the time). On mobile devices, your app will likely move to the background or your process might be paused. Any given platform may or may not handle a given URL.</p>
<p>If this is unimplemented (or simply unavailable) for a platform, this will fail with an error. A successful result does not mean the URL loaded, just that we launched _something_ to handle it (or at least believe we did).</p>
<p>All this to say: this function can be useful, but you should definitely test it on every platform you target.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>url</i></dt> 
<dd>a valid URL/URI to open. Use <b>file:///full/path/to/file</b> for local files, if supported.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
