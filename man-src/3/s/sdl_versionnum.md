---
title: "SDL_VERSIONNUM(3)"
name: "sdl_versionnum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_versionnum/"
description: "SDL_VERSIONNUM – This macro turns the version numbers into a numeric value."
---

<p>SDL_VERSIONNUM – This macro turns the version numbers into a numeric value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_version.h&gt;
#define SDL_VERSIONNUM(major, minor, patch) \
    ((major) * 1000000 + (minor) * 1000 + (patch))</code></pre><h2>DESCRIPTION</h2>
<p>(1,2,3) becomes 1002003.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>major</i></dt> 
<dd>the major version number.</dd> 
<dt><i>minor</i></dt> 
<dd>the minorversion number.</dd> 
<dt><i>patch</i></dt> 
<dd>the patch version number.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
