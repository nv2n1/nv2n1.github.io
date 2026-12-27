---
title: "SDL_GetUserFolder(3)"
name: "sdl_getuserfolder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getuserfolder/"
description: "SDL_GetUserFolder – Finds the most suitable user folder for a specific purpose."
---

<p>SDL_GetUserFolder – Finds the most suitable user folder for a specific purpose.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_filesystem.h&gt;
const char * SDL_GetUserFolder(SDL_Folder folder);</code></pre><h2>DESCRIPTION</h2>
<p>Many OSes provide certain standard folders for certain purposes, such as storing pictures, music or videos for a certain user. This function gives the path for many of those special locations.</p>
<p>This function is specifically for _user_ folders, which are meant for the user to access and manage. For application-specific folders, meant to hold data for the application to manage, see <b>SDL_GetBasePath</b>() and <b>SDL_GetPrefPath</b>().</p>
<p>The returned path is guaranteed to end with a path separator ('\\' on Windows, '/' on most other platforms).</p>
<p>If NULL is returned, the error may be obtained with <b>SDL_GetError</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>folder</i></dt> 
<dd>the type of folder to find.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns either a null-terminated C string containing the full path to the folder, or NULL if an error happened.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
