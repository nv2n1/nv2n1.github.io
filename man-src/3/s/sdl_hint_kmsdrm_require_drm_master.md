---
title: "SDL_HINT_KMSDRM_REQUIRE_DRM_MASTER(3)"
name: "sdl_hint_kmsdrm_require_drm_master"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_kmsdrm_require_drm_master/"
description: "SDL_HINT_KMSDRM_REQUIRE_DRM_MASTER – A variable that controls whether SDL requires DRM master access in order to initialize the KMSDRM video backend."
---

<p>SDL_HINT_KMSDRM_REQUIRE_DRM_MASTER – A variable that controls whether SDL requires DRM master access in order to initialize the KMSDRM video backend.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_KMSDRM_REQUIRE_DRM_MASTER "SDL_KMSDRM_REQUIRE_DRM_MASTER"</code></pre><h2>DESCRIPTION</h2>
<p>The DRM subsystem has a concept of a &quot;DRM master&quot; which is a DRM client that has the ability to set planes, set cursor, etc. When SDL is DRM master, it can draw to the screen using the SDL rendering APIs. Without DRM master, SDL is still able to process input and query attributes of attached displays, but it cannot change display state or draw to the screen directly.</p>
<p>In some cases, it can be useful to have the KMSDRM backend even if it cannot be used for rendering. An app may want to use SDL for input processing while using another rendering API (such as an MMAL overlay on Raspberry Pi) or using its own code to render to DRM overlays that SDL doesn't support.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: SDL will allow usage of the KMSDRM backend without DRM master.</p>
<p>• &quot;1&quot;: SDL Will require DRM master to use the KMSDRM backend. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
