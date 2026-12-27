---
title: "SDL_GetPrefPath(3)"
name: "sdl_getprefpath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getprefpath/"
description: "SDL_GetPrefPath – Get the user-and-app-specific path where files can be written."
---

<p>SDL_GetPrefPath – Get the user-and-app-specific path where files can be written.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
char * SDL_GetPrefPath(const char *org, const char *app);</code></pre><h2>DESCRIPTION</h2>
<p>Get the &quot;pref dir&quot;. This is meant to be where users can write personal files (preferences and save games, etc) that are specific to your application. This directory is unique per user, per application.</p>
<p>This function will decide the appropriate location in the native filesystem, create the directory if necessary, and return a string of the absolute path to the directory in UTF-8 encoding.</p>
<p>On Windows, the string might look like:</p>
<p><b>C:\\Users\\bob\\AppData\\Roaming\\My Company\\My Program Name\\</b></p>
<p>On Linux, the string might look like:</p>
<p><b>/home/bob/.local/share/My Program Name/</b></p>
<p>On macOS, the string might look like:</p>
<p><b>/Users/bob/Library/Application Support/My Program Name/</b></p>
<p>You should assume the path returned by this function is the only safe place to write files (and that <b>SDL_GetBasePath</b>(), while it might be writable, or even the parent of the returned path, isn't where you should be writing things).</p>
<p>Both the org and app strings may become part of a directory name, so please follow these rules:</p>
<p>• Try to use the same org string (_including case-sensitivity_) for all your applications that use this function.</p>
<p>• Always use a unique app string for each one, and make sure it never changes for an app once you've decided on it.</p>
<p>• Unicode characters are legal, as long as they are UTF-8 encoded, but...</p>
<p>• ...only use letters, numbers, and spaces. Avoid punctuation like &quot;Game Name 2: Bad Guy's Revenge!&quot; ... &quot;Game Name 2&quot; is sufficient.</p>
<p>Due to historical mistakes, <b>org</b> is allowed to be NULL or &quot;&quot;. In such cases, SDL will omit the org subdirectory, including on platforms where it shouldn't, and including on platforms where this would make your app fail certification for an app store. New apps should definitely specify a real string for <b>org</b>.</p>
<p>The returned path is guaranteed to end with a path separator ('\\' on Windows, '/' on most other platforms).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>org</i></dt> 
<dd>the name of your organization.</dd> 
<dt><i>app</i></dt> 
<dd>the name of your application.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a UTF-8 string of the user directory in platform-dependent notation. NULL if there's a problem (creating directory failed, etc.). This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetBasePath</b>(3)</p>
