---
title: "SDL_GetAndroidExternalStoragePath(3)"
name: "sdl_getandroidexternalstoragepath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getandroidexternalstoragepath/"
description: "SDL_GetAndroidExternalStoragePath – Get the path used for external storage for this Android application."
---

<p>SDL_GetAndroidExternalStoragePath – Get the path used for external storage for this Android application.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
const char * SDL_GetAndroidExternalStoragePath(void);</code></pre><h2>DESCRIPTION</h2>
<p>This path is unique to your application, but is public and can be written to by other applications.</p>
<p>Your external storage path is typically: <b>/storage/sdcard0/Android/data/your.app.package/files</b>.</p>
<p>This is a C wrapper over <b>android.content.Context.getExternalFilesDir()</b>:</p>
<p>https://developer.android.com/reference/android/content/Context#getExternalFilesDir()</p>
 <h2>RETURN VALUE</h2>
<p>Returns the path used for external storage for this application on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAndroidExternalStorageState</b>(3), <b>SDL_GetAndroidInternalStoragePath</b>(3), <b>SDL_GetAndroidCachePath</b>(3)</p>
