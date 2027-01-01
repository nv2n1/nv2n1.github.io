---
title: "al_identify_bitmap_f(3)"
name: "al_identify_bitmap_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_identify_bitmap_f/"
description: "al_identify_bitmap_f – Allegro 5 API"
---

<p>al_identify_bitmap_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
char const *al_identify_bitmap_f(ALLEGRO_FILE *fp)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Tries to guess the bitmap file type of the open ALLEGRO_FILE by reading the first few bytes. By default Allegro cannot recognize any file types, but calling al_init_image_addon(3alleg5) will add detection of (some of) the types it can read. You can also use al_register_bitmap_identifier(3alleg5) to add identification for custom file types.</p>
<p>Returns a pointer to a static string with a file extension for the type, including the leading dot. For example “.png” or “.jpg”. Returns NULL if the bitmap type cannot be determined.</p> <h2>SINCE</h2>
<p>5.1.12</p> <h2>SEE ALSO</h2>
<p>al_init_image_addon(3alleg5), al_identify_bitmap(3alleg5), al_register_bitmap_identifier(3alleg5)</p>
