---
title: "zzip_rewinddir(3)"
name: "zzip_rewinddir"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zzip_rewinddir/"
description: "zzip_rewinddir, zzip_telldir, zzip_seekdir, zzip_telldir32, zzip_seekdir32 – rewind."
---

<p>zzip_rewinddir, zzip_telldir, zzip_seekdir, zzip_telldir32, zzip_seekdir32 – rewind.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zzip/lib.h&gt;
void
zzip_rewinddir(ZZIP_DIR* dir)
zzip_off_t
zzip_telldir(ZZIP_DIR* dir)
void
zzip_seekdir(ZZIP_DIR* dir, zzip_off_t offset)
long
zzip_telldir32(ZZIP_DIR* dir)
void
zzip_seekdir32(ZZIP_DIR* dir, long offset)</code></pre><h2>DESCRIPTION</h2><p> The <i>zzip_rewinddir</i> function is the equivalent of a <i>rewinddir(2)</i> for a realdir or the zipfile in place of a directory. The ZZIP_DIR handle returned from <i>zzip_opendir</i> has a flag saying realdir or zipfile. As for a zipfile, the filenames will include the filesubpath, so take care.</p>
<p> <br/> The <i>zzip_telldir</i> function is the equivalent of <i>telldir(2)</i> for a realdir or zipfile.</p>
<p> <br/> The <i>zzip_seekdir</i> function is the equivalent of <i>seekdir(2)</i> for a realdir or zipfile.</p>
<p> <br/> The <i>zzip_telldir32</i> function is provided for users who can not use any largefile-mode.</p>
<p> <br/> The <i>zzip_seekdir32</i> function is provided for users who can not use any largefile-mode.</p>

 <h2>AUTHOR</h2><p> Guido Draheim &lt;guidod@gmx.de&gt;</p>

 <h2>COPYRIGHT</h2><p> Copyright (c) Guido Draheim, use under copyleft (LGPL,MPL)</p>
