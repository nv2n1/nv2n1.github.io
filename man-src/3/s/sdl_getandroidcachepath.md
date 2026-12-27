---
title: "SDL_GetAndroidCachePath(3)"
name: "sdl_getandroidcachepath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getandroidcachepath/"
description: "SDL_GetAndroidCachePath – Get the path used for caching data for this Android application."
---

<p>SDL_GetAndroidCachePath – Get the path used for caching data for this Android application.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
const char * SDL_GetAndroidCachePath(void);</code></pre><h2>DESCRIPTION</h2>
<p>This path is unique to your application, but is public and can be written to by other applications.</p>
<p>Your cache path is typically: <b>/data/data/your.app.package/cache/</b>.</p>
<p>This is a C wrapper over <b>android.content.Context.getCacheDir()</b>:</p>
<p>https://developer.android.com/reference/android/content/Context#getCacheDir()</p>
 <h2>RETURN VALUE</h2>
<p>Returns the path used for caches for this application on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAndroidInternalStoragePath</b>(3), <b>SDL_GetAndroidExternalStoragePath</b>(3)</p>
