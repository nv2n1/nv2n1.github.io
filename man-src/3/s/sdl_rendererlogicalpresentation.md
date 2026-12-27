---
title: "SDL_RendererLogicalPresentation(3)"
name: "sdl_rendererlogicalpresentation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rendererlogicalpresentation/"
description: "SDL_RendererLogicalPresentation – How the logical size is mapped to the output."
---

<p>SDL_RendererLogicalPresentation – How the logical size is mapped to the output.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
typedef enum SDL_RendererLogicalPresentation
{
    SDL_LOGICAL_PRESENTATION_DISABLED,  /**&lt; There is no logical size in effect */
    SDL_LOGICAL_PRESENTATION_STRETCH,   /**&lt; The rendered content is stretched to the output resolution */
    SDL_LOGICAL_PRESENTATION_LETTERBOX, /**&lt; The rendered content is fit to the largest dimension and the other dimension is letterboxed with the clear color */
    SDL_LOGICAL_PRESENTATION_OVERSCAN,  /**&lt; The rendered content is fit to the smallest dimension and the other dimension extends beyond the output bounds */
    SDL_LOGICAL_PRESENTATION_INTEGER_SCALE   /**&lt; The rendered content is scaled up by integer multiples to fit the output resolution */
} SDL_RendererLogicalPresentation;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
