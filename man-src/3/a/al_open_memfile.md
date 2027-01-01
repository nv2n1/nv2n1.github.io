---
title: "al_open_memfile(3)"
name: "al_open_memfile"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_open_memfile/"
description: "al_open_memfile – Allegro 5 API"
---

<p>al_open_memfile – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_memfile.h&gt;
ALLEGRO_FILE *al_open_memfile(void *mem, int64_t size, const char *mode)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns a file handle to the block of memory. All read and write operations act upon the memory directly, so it must not be freed while the file remains open.</p>
<p>The mode can be any combination of “r” (readable) and “w” (writable). Regardless of the mode, the file always opens at position 0. The file size is fixed and cannot be expanded. The file is always read from/written to in binary mode, which means that no newline translation is performed.</p>
<p>It should be closed with al_fclose(3alleg5). After the file is closed, you are responsible for freeing the memory (if needed).</p>
