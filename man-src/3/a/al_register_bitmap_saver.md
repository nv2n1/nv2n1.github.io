---
title: "al_register_bitmap_saver(3)"
name: "al_register_bitmap_saver"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_register_bitmap_saver/"
description: "al_register_bitmap_saver – Allegro 5 API"
---

<p>al_register_bitmap_saver – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_register_bitmap_saver(const char *extension,
   bool (*saver)(const char *filename, ALLEGRO_BITMAP *bmp))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Register a handler for al_save_bitmap(3alleg5). The given function will be used to handle the saving of bitmaps files with the given extension.</p>
<p>The extension should include the leading dot (`.') character. It will be matched case-insensitively.</p>
<p>The saver argument may be NULL to unregister an entry.</p>
<p>Returns true on success, false on error. Returns false if unregistering an entry that doesn’t exist.</p> <h2>SEE ALSO</h2>
<p>al_register_bitmap_loader(3alleg5), al_register_bitmap_saver_f(3alleg5)</p>
