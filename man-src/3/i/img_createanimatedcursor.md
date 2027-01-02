---
title: "IMG_CreateAnimatedCursor(3)"
name: "img_createanimatedcursor"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img_createanimatedcursor/"
description: "IMG_CreateAnimatedCursor – Create an animated cursor from an animation."
---

<p>IMG_CreateAnimatedCursor – Create an animated cursor from an animation.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
SDL_Cursor * IMG_CreateAnimatedCursor(IMG_Animation *anim, int hot_x, int hot_y);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>anim</i></dt> 
<dd>an animation to use to create an animated cursor.</dd> 
<dt><i>hot_x</i></dt> 
<dd>the x position of the cursor hot spot.</dd> 
<dt><i>hot_y</i></dt> 
<dd>the y position of the cursor hot spot.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the new cursor on success or NULL on failure; call SDL_GetError() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_image 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>IMG_LoadAnimation</b>(3), <b>IMG_LoadAnimation_IO</b>(3), <b>IMG_LoadAnimationTyped_IO</b>(3)</p>
