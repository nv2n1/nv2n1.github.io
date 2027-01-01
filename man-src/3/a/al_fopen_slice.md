---
title: "al_fopen_slice(3)"
name: "al_fopen_slice"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fopen_slice/"
description: "al_fopen_slice – Allegro 5 API"
---

<p>al_fopen_slice – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_FILE *al_fopen_slice(ALLEGRO_FILE *fp, size_t initial_size, const char *mode)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Opens a slice (subset) of an already open random access file as if it were a stand alone file. While the slice is open, the parent file handle must not be used in any way.</p>
<p>The slice is opened at the current location of the parent file, up through initial_size bytes. The initial_size may be any non-negative integer that will not exceed the bounds of the parent file.</p>
<p>Seeking with ALLEGRO_SEEK_SET will be relative to this starting location. ALLEGRO_SEEK_END will be relative to the starting location plus the size of the slice.</p>
<p>The mode can be any combination of:</p>
<dl> 
<dt>•</dt> 
<dd>r: read access</dd> 
<dt>•</dt> 
<dd>w: write access</dd> 
<dt>•</dt> 
<dd>e: expandable</dd> 
<dt>•</dt> 
<dd>s: seek to the end of the slice upon al_close(3alleg5) (this is the default behavior)</dd> 
<dt>•</dt> 
<dd>n: disable the seeking behavior of “s”.</dd>
</dl>
<p>For example, a mode of “rw” indicates the file can be read and written. (Note that this is slightly different from the stdio modes.) Keep in mind that the parent file must support random access and be open in normal write mode (not append) for the slice to work in a well defined way.</p>
<p>If the slice is marked as expandable, then reads and writes can happen after the initial end point, and the slice will grow accordingly. Otherwise, all activity is restricted to the initial size of the slice.</p>
<p>A slice must be closed with al_fclose(3alleg5). The parent file will then be positioned immediately after the end of the slice. This behavior can be disabled by setting the “n” mode.</p> <h2>SINCE</h2>
<p>5.0.6, 5.1.0</p> <h2>SEE ALSO</h2>
<p>al_fopen(3alleg5)</p>
