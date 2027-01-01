---
title: "al_flip_display(3)"
name: "al_flip_display"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_flip_display/"
description: "al_flip_display – Allegro 5 API"
---

<p>al_flip_display – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_flip_display(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Copies or updates the front and back buffers so that what has been drawn previously on the currently selected display becomes visible on screen. Pointers to the special back buffer bitmap remain valid and retain their semantics as the back buffer, although the contents may have changed.</p> <p><i>Note:</i> If not using the ALLEGRO_SINGLE_BUFFER option, you typically want to redraw every pixel of the backbuffer bitmap to avoid uninitialized memory artifacts.</p> <p>Several display options change how this function behaves:</p>
<dl> 
<dt>•</dt> 
<dd>With ALLEGRO_SINGLE_BUFFER, no flipping is done. You still have to call this function to display graphics, depending on how the used graphics system works.</dd> 
<dt>•</dt> 
<dd>The ALLEGRO_SWAP_METHOD option may have additional information about what kind of operation is used internally to flip the front and back buffers.</dd> 
<dt>•</dt> 
<dd>If ALLEGRO_VSYNC is 1, this function will force waiting for vsync. If ALLEGRO_VSYNC is 2, this function will not wait for vsync. With many drivers the vsync behavior is controlled by the user and not the application, and ALLEGRO_VSYNC will not be set; in this case al_flip_display(3alleg5) will wait for vsync depending on the settings set in the system’s graphics preferences.</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_set_new_display_flags(3alleg5), al_set_new_display_option(3alleg5)</p>
