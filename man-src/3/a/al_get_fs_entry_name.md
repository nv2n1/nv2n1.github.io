---
title: "al_get_fs_entry_name(3)"
name: "al_get_fs_entry_name"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_fs_entry_name/"
description: "al_get_fs_entry_name – Allegro 5 API"
---

<p>al_get_fs_entry_name – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_get_fs_entry_name(ALLEGRO_FS_ENTRY *e)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the entry’s filename path. Note that the filesystem encoding may not be known and the conversion to UTF-8 could in very rare cases cause this to return an invalid path. Therefore it’s always safest to access the file over its ALLEGRO_FS_ENTRY(3alleg5) and not the path.</p>
<p>On success returns a read only string which you must not modify or destroy. Returns NULL on failure.</p> <p>Note: prior to 5.1.5 it was written: “... the path will not be an absolute path if the entry wasn’t created from an absolute path”. This is no longer true.</p>
