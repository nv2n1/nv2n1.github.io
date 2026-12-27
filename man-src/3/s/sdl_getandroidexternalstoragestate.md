---
title: "SDL_GetAndroidExternalStorageState(3)"
name: "sdl_getandroidexternalstoragestate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getandroidexternalstoragestate/"
description: "SDL_GetAndroidExternalStorageState – Get the current state of external storage for this Android application."
---

<p>SDL_GetAndroidExternalStorageState – Get the current state of external storage for this Android application.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
Uint32 SDL_GetAndroidExternalStorageState(void);</code></pre><h2>DESCRIPTION</h2>
<p>The current state of external storage, a bitmask of these values: <b>SDL_ANDROID_EXTERNAL_STORAGE_READ</b>, <b>SDL_ANDROID_EXTERNAL_STORAGE_WRITE</b>.</p>
<p>If external storage is currently unavailable, this will return 0.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the current state of external storage, or 0 if external storage is currently unavailable.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetAndroidExternalStoragePath</b>(3)</p>
