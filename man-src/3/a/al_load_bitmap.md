---
title: "al_load_bitmap(3)"
name: "al_load_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_bitmap/"
description: "al_load_bitmap – Allegro 5 API"
---

<p>al_load_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_BITMAP *al_load_bitmap(const char *filename)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Loads an image file into a new ALLEGRO_BITMAP(3alleg5). The file type is determined by al_identify_bitmap(3alleg5), using the extension as a fallback in case identification is not possible.</p>
<p>Returns NULL on error.</p>
<p>This is the same as calling al_load_bitmap_flags(3alleg5) with a flags parameter of 0.</p> <p><i>Note:</i> the core Allegro library does not support any image file formats by default. You must use the allegro_image addon, or register your own format handler.</p> <h2>SEE ALSO</h2>
<p>al_load_bitmap_flags(3alleg5), al_load_bitmap_f(3alleg5), al_register_bitmap_loader(3alleg5), al_set_new_bitmap_format(3alleg5), al_set_new_bitmap_flags(3alleg5), al_init_image_addon(3alleg5)</p>
