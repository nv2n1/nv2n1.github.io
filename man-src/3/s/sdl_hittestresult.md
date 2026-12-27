---
title: "SDL_HitTestResult(3)"
name: "sdl_hittestresult"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hittestresult/"
description: "SDL_HitTestResult – Possible return values from the SDL_HitTest callback."
---

<p>SDL_HitTestResult – Possible return values from the <b>SDL_HitTest</b> callback.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
typedef enum SDL_HitTestResult
{
    SDL_HITTEST_NORMAL,             /**&lt; Region is normal. No special properties. */
    SDL_HITTEST_DRAGGABLE,          /**&lt; Region can drag entire window. */
    SDL_HITTEST_RESIZE_TOPLEFT,     /**&lt; Region is the resizable top-left corner border. */
    SDL_HITTEST_RESIZE_TOP,         /**&lt; Region is the resizable top border. */
    SDL_HITTEST_RESIZE_TOPRIGHT,    /**&lt; Region is the resizable top-right corner border. */
    SDL_HITTEST_RESIZE_RIGHT,       /**&lt; Region is the resizable right border. */
    SDL_HITTEST_RESIZE_BOTTOMRIGHT, /**&lt; Region is the resizable bottom-right corner border. */
    SDL_HITTEST_RESIZE_BOTTOM,      /**&lt; Region is the resizable bottom border. */
    SDL_HITTEST_RESIZE_BOTTOMLEFT,  /**&lt; Region is the resizable bottom-left corner border. */
    SDL_HITTEST_RESIZE_LEFT         /**&lt; Region is the resizable left border. */
} SDL_HitTestResult;</code></pre><h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HitTest</b>(3type)</p>
