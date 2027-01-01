---
title: "al_register_bitmap_identifier(3)"
name: "al_register_bitmap_identifier"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_register_bitmap_identifier/"
description: "al_register_bitmap_identifier – Allegro 5 API"
---

<p>al_register_bitmap_identifier – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_register_bitmap_identifier(const char *extension,
   bool (*identifier)(ALLEGRO_FILE *f))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Register an identify handler for al_identify_bitmap(3alleg5). The given function will be used to detect files for the given extension. It will be called with a single argument of type ALLEGRO_FILE(3alleg5) which is a file handle opened for reading and located at the first byte of the file. The handler should try to read as few bytes as possible to safely determine if the given file contents correspond to the type with the extension and return true in that case, false otherwise. The file handle must not be closed but there is no need to reset it to the beginning.</p>
<p>The extension should include the leading dot (`.') character. It will be matched case-insensitively.</p>
<p>The identifier argument may be NULL to unregister an entry.</p>
<p>Returns true on success, false on error. Returns false if unregistering an entry that doesn’t exist.</p> <h2>SINCE</h2>
<p>5.1.12</p> <h2>SEE ALSO</h2>
<p>al_identify_bitmap(3alleg5)</p>
