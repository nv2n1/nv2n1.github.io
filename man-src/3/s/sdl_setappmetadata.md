---
title: "SDL_SetAppMetadata(3)"
name: "sdl_setappmetadata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setappmetadata/"
description: "SDL_SetAppMetadata – Specify basic metadata about your app."
---

<p>SDL_SetAppMetadata – Specify basic metadata about your app.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
bool SDL_SetAppMetadata(const char *appname, const char *appversion, const char *appidentifier);</code></pre><h2>DESCRIPTION</h2>
<p>You can optionally provide metadata about your app to SDL. This is not required, but strongly encouraged.</p>
<p>There are several locations where SDL can make use of metadata (an &quot;About&quot; box in the macOS menu bar, the name of the app can be shown on some audio mixers, etc). Any piece of metadata can be left as NULL, if a specific detail doesn't make sense for the app.</p>
<p>This function should be called as early as possible, before <b>SDL_Init</b>. Multiple calls to this function are allowed, but various state might not change once it has been set up with a previous call to this function.</p>
<p>Passing a NULL removes any previous metadata.</p>
<p>This is a simplified interface for the most important information. You can supply significantly more detailed metadata with <b>SDL_SetAppMetadataProperty</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>appname</i></dt> 
<dd>The name of the application (&quot;My Game 2: Bad Guy's Revenge!&quot;).</dd> 
<dt><i>appversion</i></dt> 
<dd>The version of the application (&quot;1.0.0beta5&quot; or a git hash, or whatever makes sense).</dd> 
<dt><i>appidentifier</i></dt> 
<dd>A unique string in reverse-domain format that identifies this app (&quot;com.example.mygame2&quot;).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetAppMetadataProperty</b>(3)</p>
