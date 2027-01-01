---
title: "al_fseek(3)"
name: "al_fseek"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fseek/"
description: "al_fseek – Allegro 5 API"
---

<p>al_fseek – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_fseek(ALLEGRO_FILE *f, int64_t offset, int whence)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the current position of the given file to a position relative to that specified by `whence', plus `offset' number of bytes.</p>
<p>`whence' can be:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_SEEK_SET - seek relative to beginning of file</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SEEK_CUR - seek relative to current file position</dd> 
<dt>•</dt> 
<dd>ALLEGRO_SEEK_END - seek relative to end of file</dd>
</dl>
<p>Returns true on success, false on failure. errno is set to indicate the error.</p>
<p>After a successful seek, the end-of-file indicator is cleared and all pushback bytes are forgotten.</p>
<p>On some platforms this function may not support large files.</p> <h2>SEE ALSO</h2>
<p>al_ftell(3alleg5), al_get_errno(3alleg5)</p>
