---
title: "SDL_VERSIONNUM_MAJOR(3)"
name: "sdl_versionnum_major"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_versionnum_major/"
description: "SDL_VERSIONNUM_MAJOR – This macro extracts the major version from a version number"
---

<p>SDL_VERSIONNUM_MAJOR – This macro extracts the major version from a version number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_version.h&gt;
#define SDL_VERSIONNUM_MAJOR(version) ((version) / 1000000)</code></pre><h2>DESCRIPTION</h2>
<p>1002003 becomes 1.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>version</i></dt> 
<dd>the version number.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
