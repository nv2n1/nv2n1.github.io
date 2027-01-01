---
title: "al_destroy_bitmap(3)"
name: "al_destroy_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_bitmap/"
description: "al_destroy_bitmap – Allegro 5 API"
---

<p>al_destroy_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_bitmap(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroys the given bitmap, freeing all resources used by it. This function does nothing if the bitmap argument is NULL.</p>
<p>As a convenience, if the calling thread is currently targeting the bitmap then the bitmap will be untargeted first. The new target bitmap is unspecified. (since: 5.0.10, 5.1.6)</p>
<p>Otherwise, it is an error to destroy a bitmap while it (or a sub-bitmap) is the target bitmap of any thread.</p> <h2>SEE ALSO</h2>
<p>al_create_bitmap(3alleg5)</p>
