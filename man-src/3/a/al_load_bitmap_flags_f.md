---
title: "al_load_bitmap_flags_f(3)"
name: "al_load_bitmap_flags_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_load_bitmap_flags_f/"
description: "al_load_bitmap_flags_f – Allegro 5 API"
---

<p>al_load_bitmap_flags_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_BITMAP *al_load_bitmap_flags_f(ALLEGRO_FILE *fp,
   const char *ident, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Loads an image from an ALLEGRO_FILE(3alleg5) stream into a new ALLEGRO_BITMAP(3alleg5). The file type is determined by al_identify_bitmap_f(3alleg5). If identification is not possible, the passed `ident' parameter, which is a file name extension including the leading dot, is used as a fallback, if it is not NULL.</p>
<p>The flags parameter is the same as for al_load_bitmap_flags(3alleg5).</p>
<p>Returns NULL on error. The file remains open afterwards.</p> <p><i>Note:</i> the core Allegro library does not support any image file formats by default. You must use the allegro_image addon, or register your own format handler.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_load_bitmap_f(3alleg5), al_load_bitmap_flags(3alleg5)</p>
