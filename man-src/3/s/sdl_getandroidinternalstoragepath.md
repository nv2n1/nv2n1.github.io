---
title: "SDL_GetAndroidInternalStoragePath(3)"
name: "sdl_getandroidinternalstoragepath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getandroidinternalstoragepath/"
description: "SDL_GetAndroidInternalStoragePath – Get the path used for internal storage for this Android application."
---

<p>SDL_GetAndroidInternalStoragePath – Get the path used for internal storage for this Android application.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
const char * SDL_GetAndroidInternalStoragePath(void);</code></pre><h2>DESCRIPTION</h2>
<p>This path is unique to your application and cannot be written to by other applications.</p>
<p>Your internal storage path is typically: <b>/data/data/your.app.package/files</b>.</p>
<p>This is a C wrapper over <b>android.content.Context.getFilesDir()</b>:</p>
<p>https://developer.android.com/reference/android/content/Context#getFilesDir()</p>
 <h2>RETURN VALUE</h2>
<p>Returns the path used for internal storage or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAndroidExternalStoragePath</b>(3), <b>SDL_GetAndroidCachePath</b>(3)</p>
