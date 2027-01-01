---
title: "al_set_new_bitmap_samples(3)"
name: "al_set_new_bitmap_samples"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_new_bitmap_samples/"
description: "al_set_new_bitmap_samples – Allegro 5 API"
---

<p>al_set_new_bitmap_samples – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_new_bitmap_samples(int samples)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the multi-sampling samples used by newly created bitmaps (on the current thread) if they are used with al_set_target_bitmap(3alleg5). 0 means multi-sampling will not be used when drawing into the bitmap, which is the default. 1 means multi-sampling will be used but only using a single sample per pixel (so usually there will be no visual difference to not using multi-sampling at all).</p> <p><i>Note:</i> Some platforms have restrictions on when the multi-sampling buffer for a bitmap is realized, i.e. down-scaled back to the actual bitmap dimensions. This may only happen after a call to al_set_target_bitmap(3alleg5). So for example:</p> <dl> 
 
<dd> <pre>al_set_target_bitmap(multisample);
al_clear_to_color(blue);
al_draw_line(0, 0, 100, 100, red, 1);
al_lock_bitmap(multisample, ...)
// ERROR: the contents of the bitmap will be undefined
al_set_target_bitmap(backbuffer);
al_lock_bitmap(multisample, ...)
// CORRECT: at this point, the bitmap contents are updated and
// there will be an anti-aliased line in it.
    </pre> </dd>
</dl> <h2>SINCE</h2>
<p>5.2.1</p> <p><i>[Unstable API]:</i> This is an experimental feature and currently only works for the OpenGL backend.</p>
