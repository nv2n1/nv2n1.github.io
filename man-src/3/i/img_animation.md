---
title: "IMG_Animation(3)"
name: "img_animation"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_animation/"
description: "IMG_Animation – Animated image support"
---

<p>IMG_Animation – Animated image support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
typedef struct IMG_Animation
{
    int w;                  /**&lt; The width of the frames */
    int h;                  /**&lt; The height of the frames */
    int count;              /**&lt; The number of frames */
    SDL_Surface **frames;   /**&lt; An array of frames */
    int *delays;            /**&lt; An array of frame delays, in milliseconds */
} IMG_Animation;</code></pre>
