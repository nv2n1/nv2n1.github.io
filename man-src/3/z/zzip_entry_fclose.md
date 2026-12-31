---
title: "zzip_entry_fclose(3)"
name: "zzip_entry_fclose"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_entry_fclose/"
description: "zzip_entry_fopen, zzip_entry_ffile, zzip_entry_fread, zzip_entry_fclose, zzip_entry_feof – open a file within a zip disk for reading"
---

<p>zzip_entry_fopen, zzip_entry_ffile, zzip_entry_fread, zzip_entry_fclose, zzip_entry_feof – open a file within a zip disk for reading</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/fseeko.h&gt;
zzip__new__ ZZIP_ENTRY_FILE*
zzip_entry_fopen(ZZIP_ENTRY* entry, int takeover)
zzip__new__ ZZIP_ENTRY_FILE*
zzip_entry_ffile(FILE* disk, char* filename)
zzip_size_t
zzip_entry_fread(void* ptr, zzip_size_t sized, zzip_size_t nmemb, ZZIP_ENTRY_FILE* file)
int
zzip_entry_fclose(ZZIP_ENTRY_FILE* file)
int
zzip_entry_feof(ZZIP_ENTRY_FILE* file)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_entry_fopen</i> function does take an &quot;entry&quot; argument and copies it (or just takes it over as owner) to a new ZZIP_ENTRY_FILE handle structure. That structure contains also a zlib buffer for decoding. The <i>zzip_entry_fopen</i> function does seek to the file_header of the given &quot;entry&quot; and validates it for the data buffer following it. We do also prefetch some data from the data buffer thereby trying to match the disk pagesize for faster access later. The <i>zzip_entry_fread</i> will then read in chunks of pagesizes which is the size of the internal readahead buffer. If an error occurs then null is returned.</p>
<p> <br/> The <i>zzip_entry_ffile</i> function opens a file found by name, so it does a search into the zip central directory with <i>zzip_entry_findfile</i> and whatever is found first is given to <i>zzip_entry_fopen</i></p>
<p> <br/> The <i>zzip_entry_fread</i> function reads more bytes into the output buffer specified as arguments. The return value is null on eof or error, the stdio-like interface can not distinguish between these so you need to check with <i>zzip_entry_feof</i> for the difference.</p>
<p> <br/> The <i>zzip_entry_fclose</i> function releases any zlib decoder info needed for decompression and dumps the ZZIP_ENTRY_FILE struct then.</p>
<p> <br/> The <i>zzip_entry_feof</i> function allows to distinguish an error from an eof condition. Actually, if we found an error but we did already reach eof then we just keep on saying that it was an eof, so the app can just continue.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
