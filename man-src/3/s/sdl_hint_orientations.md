---
title: "SDL_HINT_ORIENTATIONS(3)"
name: "sdl_hint_orientations"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_orientations/"
description: "SDL_HINT_ORIENTATIONS – A variable controlling which orientations are allowed on iOS/Android."
---

<p>SDL_HINT_ORIENTATIONS – A variable controlling which orientations are allowed on iOS/Android.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_ORIENTATIONS "SDL_ORIENTATIONS"</code></pre><h2>DESCRIPTION</h2>
<p>In some circumstances it is necessary to be able to explicitly control which UI orientations are allowed.</p>
<p>This variable is a space delimited list of the following values:</p>
<p>• &quot;LandscapeLeft&quot;</p>
<p>• &quot;LandscapeRight&quot;</p>
<p>• &quot;Portrait&quot;</p>
<p>• &quot;PortraitUpsideDown&quot;</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
