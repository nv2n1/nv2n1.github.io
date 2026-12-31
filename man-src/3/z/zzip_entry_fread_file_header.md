---
title: "zzip_entry_fread_file_header(3)"
name: "zzip_entry_fread_file_header"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_entry_fread_file_header/"
description: "zzip_entry_data_offset, zzip_entry_fread_file_header, zzip_entry_strdup_name – helper functions for (fseeko) zip access api"
---

<p>zzip_entry_data_offset, zzip_entry_fread_file_header, zzip_entry_strdup_name – helper functions for (fseeko) zip access api</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/fseeko.h&gt;
zzip_off_t
zzip_entry_data_offset(ZZIP_ENTRY* entry)
static zzip_off_t
zzip_entry_fread_file_header(ZZIP_ENTRY* entry, struct zzip_file_header* file_header)
zzip__new__ char*
zzip_entry_strdup_name(ZZIP_ENTRY* entry)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_entry_data_offset</i> functions returns the seekval offset of the data portion of the file referenced by the given zzip_entry. It requires an intermediate check of the file_header structure (i.e. it reads it from disk). After this call, the contained diskfile readposition is already set to the data_offset returned here.</p>
<p>The <i>zzip_entry_data_offset</i> function Returns -1 on error. (errno = EINVAL|EBADMSG)</p>
<p> <br/> The <i>zzip_entry_fread_file_header</i> functions read the correspoding struct zzip_file_header from the zip disk of the given &quot;entry&quot;. The returned off_t points to the end of the file_header where the current fseek pointer has stopped. This is used to immediately parse out any filename/extras block following the file_header.</p>
<p>The <i>zzip_entry_fread_file_header</i> function Returns zero on error. (errno = EINVAL|EBADMSG|EBADF|EIO)</p>
<p> <br/> The <i>zzip_entry_strdup_name</i> function is a big helper despite its little name: in a zip file the encoded filenames are usually NOT zero-terminated but for common usage with libc we need it that way. Secondly, the filename SHOULD be present in the zip central directory but if not then we fallback to the filename given in the file_header of each compressed data portion.</p>
<p> <br/> returns: new string buffer, null on error (errno = EINVAL|ENOMEM|EBADMSG)</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
