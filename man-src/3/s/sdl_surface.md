---
title: "sdl_surface(3)"
name: "sdl_surface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_surface/"
description: "SDL_Surface – A collection of pixels used in software blitting."
---

<p>SDL_Surface – A collection of pixels used in software blitting.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
struct SDL_Surface
{
    SDL_SurfaceFlags flags;     /**&lt; The flags of the surface, read-only */
    SDL_PixelFormat format;     /**&lt; The format of the surface, read-only */
    int w;                      /**&lt; The width of the surface, read-only. */
    int h;                      /**&lt; The height of the surface, read-only. */
    int pitch;                  /**&lt; The distance in bytes between rows of pixels, read-only */
    void *pixels;               /**&lt; A pointer to the pixels of the surface, the pixels are writeable if non-NULL */
    int refcount;               /**&lt; Application reference count, used when freeing surface */
    void *reserved;             /**&lt; Reserved for internal use */
};</code></pre><h2>DESCRIPTION</h2>
<p>Pixels are arranged in memory in rows, with the top row first. Each row occupies an amount of memory given by the pitch (sometimes known as the row stride in non-SDL APIs).</p>
<p>Within each row, pixels are arranged from left to right until the width is reached. Each pixel occupies a number of bits appropriate for its format, with most formats representing each pixel as one or more whole bytes (in some indexed formats, instead multiple pixels are packed into each byte), and a byte order given by the format. After encoding all pixels, any remaining bytes to reach the pitch are used as padding to reach a desired alignment, and have undefined contents.</p>
<p>When a surface holds YUV format data, the planes are assumed to be contiguous without padding between them, e.g. a 32x32 surface in NV12 format with a pitch of 32 would consist of 32x32 bytes of Y plane followed by 32x16 bytes of UV plane.</p>
<p>When a surface holds MJPG format data, pixels points at the compressed JPEG image and pitch is the length of that data.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateSurface</b>(3), <b>SDL_DestroySurface</b>(3)</p>
