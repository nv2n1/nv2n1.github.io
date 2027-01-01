---
title: "al_register_bitmap_saver_f(3)"
name: "al_register_bitmap_saver_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_register_bitmap_saver_f/"
description: "al_register_bitmap_saver_f – Allegro 5 API"
---

<p>al_register_bitmap_saver_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_register_bitmap_saver_f(const char *extension,
   bool (*fs_saver)(ALLEGRO_FILE *fp, ALLEGRO_BITMAP *bmp))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Register a handler for al_save_bitmap_f(3alleg5). The given function will be used to handle the saving of bitmaps files with the given extension.</p>
<p>The extension should include the leading dot (`.') character. It will be matched case-insensitively.</p>
<p>The saver_f argument may be NULL to unregister an entry.</p>
<p>Returns true on success, false on error. Returns false if unregistering an entry that doesn’t exist.</p> <h2>SEE ALSO</h2>
<p>al_register_bitmap_saver(3alleg5)</p>
