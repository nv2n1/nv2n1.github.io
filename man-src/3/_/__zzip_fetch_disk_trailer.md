---
title: "__zzip_fetch_disk_trailer(3)"
name: "__zzip_fetch_disk_trailer"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__zzip_fetch_disk_trailer/"
description: "__zzip_fetch_disk_trailer – internal."
---

<p>__zzip_fetch_disk_trailer – internal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
static int
__zzip_fetch_disk_trailer(int fd, zzip_off_t filesize, struct _disk_trailer* _zzip_restrict trailer,
                          zzip_plugin_io_t io)</code></pre><h2>DESCRIPTION</h2><p> The <i>__zzip_fetch_disk_trailer</i> function is used by <i>zzip_file_open</i>. It tries to find the zip's central directory info that is usually a few bytes off the end of the file.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt; Tomi Ollila &lt;too@iki.fi&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
