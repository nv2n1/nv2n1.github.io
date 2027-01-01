---
title: "al_register_bitmap_loader(3)"
name: "al_register_bitmap_loader"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_register_bitmap_loader/"
description: "al_register_bitmap_loader – Allegro 5 API"
---

<p>al_register_bitmap_loader – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_register_bitmap_loader(const char *extension,
   ALLEGRO_BITMAP *(*loader)(const char *filename, int flags))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Register a handler for al_load_bitmap(3alleg5). The given function will be used to handle the loading of bitmaps files with the given extension.</p>
<p>The extension should include the leading dot (`.') character. It will be matched case-insensitively.</p>
<p>The loader argument may be NULL to unregister an entry.</p>
<p>Returns true on success, false on error. Returns false if unregistering an entry that doesn’t exist.</p> <h2>SEE ALSO</h2>
<p>al_register_bitmap_saver(3alleg5), al_register_bitmap_loader_f(3alleg5)</p>
