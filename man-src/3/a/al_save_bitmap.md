---
title: "al_save_bitmap(3)"
name: "al_save_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_save_bitmap/"
description: "al_save_bitmap – Allegro 5 API"
---

<p>al_save_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_save_bitmap(const char *filename, ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Saves an ALLEGRO_BITMAP(3alleg5) to an image file. The file type is determined by the extension.</p>
<p>Returns true on success, false on error.</p> <p><i>Note:</i> the core Allegro library does not support any image file formats by default. You must use the allegro_image addon, or register your own format handler.</p> <h2>SEE ALSO</h2>
<p>al_save_bitmap_f(3alleg5), al_register_bitmap_saver(3alleg5), al_init_image_addon(3alleg5)</p>
