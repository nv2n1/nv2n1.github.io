---
title: "zzip_file_stat(3)"
name: "zzip_file_stat"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_file_stat/"
description: "zzip_dir_stat, zzip_file_stat, zzip_fstat – get meta infornation on a zipped element."
---

<p>zzip_dir_stat, zzip_file_stat, zzip_fstat – get meta infornation on a zipped element.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
int
zzip_dir_stat(ZZIP_DIR* dir, zzip_char_t* name, ZZIP_STAT* zs, int flags)
int
zzip_file_stat(ZZIP_FILE* file, ZZIP_STAT* zs)
int
zzip_fstat(ZZIP_FILE* file, ZZIP_STAT* zs)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_dir_stat</i> function obtains information about a filename in an opened zip-archive without opening that file first. Mostly used to obtain the uncompressed size of a file inside a zip-archive. see <i>zzip_dir_open</i>.</p>
<p> <br/> The <i>zzip_file_stat</i> function will obtain information about a opened file _within_ a zip-archive. The file is supposed to be open (otherwise -1 is returned). The st_size stat-member contains the uncompressed size. The optional d_name is never set here.</p>
<p> <br/> The <i>zzip_fstat</i> function will obtain information about a opened file which may be either real/zipped. The file is supposed to be open (otherwise -1 is returned). The st_size stat-member contains the uncompressed size. The optional d_name is never set here. For a real file, we do set the d_csize := st_size and d_compr := 0 for meaningful defaults.</p>

 <h2>AUTHOR</h2><p> 	Guido Draheim &lt;guidod@gmx.de&gt; 	Tomi Ollila &lt;Tomi.Ollila@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
