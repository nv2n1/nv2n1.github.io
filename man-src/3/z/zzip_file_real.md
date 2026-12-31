---
title: "zzip_file_real(3)"
name: "zzip_file_real"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_file_real/"
description: "zzip_file_real, zzip_dir_real, zzip_realdir, zzip_realfd – check real or zipped file."
---

<p>zzip_file_real, zzip_dir_real, zzip_realdir, zzip_realfd – check real or zipped file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
int
zzip_file_real(ZZIP_FILE* fp)
int
zzip_dir_real(ZZIP_DIR* dir)
void*
zzip_realdir(ZZIP_DIR* dir)
int
zzip_realfd(ZZIP_FILE* fp)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_file_real</i> function checks if the ZZIP_FILE-handle is wrapping a real file or a zip-contained file. Returns 1 for a stat'able file, and 0 for a file inside a zip-archive.</p>
<p> <br/> The <i>zzip_dir_real</i> function checks if the ZZIP_DIR-handle is wrapping a real directory or a zip-archive. Returns 1 for a stat'able directory, and 0 for a handle to zip-archive.</p>
<p> <br/> The <i>zzip_realdir</i> function returns the posix DIR* handle (if one exists). Check before with <i>zzip_dir_real</i> if the the ZZIP_DIR points to a real directory.</p>
<p> <br/> The <i>zzip_realfd</i> function returns the posix file descriptor (if one exists). Check before with <i>zzip_file_real</i> if the the ZZIP_FILE points to a real file.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
