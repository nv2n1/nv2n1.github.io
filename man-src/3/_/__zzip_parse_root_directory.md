---
title: "__zzip_parse_root_directory(3)"
name: "__zzip_parse_root_directory"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__zzip_parse_root_directory/"
description: "__zzip_parse_root_directory – internal."
---

<p>__zzip_parse_root_directory – internal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
static int
__zzip_parse_root_directory(int fd, struct _disk_trailer* trailer, struct zzip_dir_hdr** hdr_return,
                            zzip_plugin_io_t io, zzip_off_t filesize)</code></pre><h2>DESCRIPTION</h2><p> The <i>__zzip_parse_root_directory</i> function is used by <i>zzip_file_open</i>, it is usually called after <i>__zzip_find_disk_trailer</i>. It will parse the zip's central directory information and create a zziplib private directory table in memory.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;too@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
