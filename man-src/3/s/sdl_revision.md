---
title: "SDL_REVISION(3)"
name: "sdl_revision"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_revision/"
description: "SDL_REVISION – This macro is a string describing the source at a particular point in development."
---

<p>SDL_REVISION – This macro is a string describing the source at a particular point in development.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_revision.h&gt;
#define SDL_REVISION "Some arbitrary string decided at SDL build time"</code></pre><h2>DESCRIPTION</h2>
<p>This string is often generated from revision control's state at build time.</p>
<p>This string can be quite complex and does not follow any standard. For example, it might be something like &quot;SDL-prerelease-3.1.1-47-gf687e0732&quot;. It might also be user-defined at build time, so it's best to treat it as a clue in debugging forensics and not something the app will parse in any way.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.0.0.</p>
