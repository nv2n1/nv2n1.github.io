---
title: "al_get_file_userdata(3)"
name: "al_get_file_userdata"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_file_userdata/"
description: "al_get_file_userdata – Allegro 5 API"
---

<p>al_get_file_userdata – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void *al_get_file_userdata(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns a pointer to the custom userdata that is attached to the file handle. This is intended to be used by functions that extend ALLEGRO_FILE_INTERFACE(3alleg5).</p>
