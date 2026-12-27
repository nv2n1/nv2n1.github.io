---
title: "SDL_GetBasePath(3)"
name: "sdl_getbasepath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getbasepath/"
description: "SDL_GetBasePath – Get the directory where the application was run from."
---

<p>SDL_GetBasePath – Get the directory where the application was run from.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
const char * SDL_GetBasePath(void);</code></pre><h2>DESCRIPTION</h2>
<p>SDL caches the result of this call internally, but the first call to this function is not necessarily fast, so plan accordingly.</p>
<p><b>macOS and iOS Specific Functionality</b>: If the application is in a &quot;.app&quot; bundle, this function returns the Resource directory (e.g. MyApp.app/Contents/Resources/). This behaviour can be overridden by adding a property to the Info.plist file. Adding a string key with the name <b>SDL_FILESYSTEM_BASE_DIR_TYPE</b> with a supported value will change the behaviour.</p>
<p>Supported values for the <b>SDL_FILESYSTEM_BASE_DIR_TYPE</b> property (Given an application in /Applications/SDLApp/MyApp.app):</p>
<p>• <b>resource</b>: bundle resource directory (the default). For example: <b>/Applications/SDLApp/MyApp.app/Contents/Resources</b></p>
<p>• <b>bundle</b>: the Bundle directory. For example: <b>/Applications/SDLApp/MyApp.app/</b></p>
<p>• <b>parent</b>: the containing directory of the bundle. For example: <b>/Applications/SDLApp/</b></p>
<p><b>Android Specific Functionality</b>: This function returns &quot;./&quot;, which allows filesystem operations to use internal storage and the asset system.</p>
<p><b>Nintendo 3DS Specific Functionality</b>: This function returns &quot;romfs&quot; directory of the application as it is uncommon to store resources outside the executable. As such it is not a writable directory.</p>
<p>The returned path is guaranteed to end with a path separator ('\\' on Windows, '/' on most other platforms).</p>
 <h2>RETURN VALUE</h2>
<p>Returns an absolute path in UTF-8 encoding to the application data directory. NULL will be returned on error or when the platform doesn't implement this functionality, call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPrefPath</b>(3)</p>
