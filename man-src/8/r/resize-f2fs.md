---
title: "resize.f2fs(8)"
name: "resize-f2fs"
section: "8"
letter: "r"
url: "/docs/linux/man/8-resize-f2fs/"
description: "resize.f2fs – resize filesystem size"
---

<p>resize.f2fs – resize filesystem size</p> <h2>SYNOPSIS</h2>
<pre><code>resize.f2fs [ -t target sectors ] [ -d debugging-level ] [ -o overprovision-ratio-percentage ] [ -i ] [ -s ] [ -V ] device</code></pre><h2>DESCRIPTION</h2>
<p><b>resize.f2fs</b> is used to resize an f2fs file system (usually in a disk partition). <i>device</i> is the special file corresponding to the device (e.g. <i>/dev/sdXX</i>).</p>
<p>Current version only supports expanding the prebuilt filesystem.</p>

<p>The exit code returned by <b>resize.f2fs</b> is 0 on success and -1 on failure.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b><i> target sectors</i></dt> 
<dd>Specify the size in sectors.</dd> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>Specify the level of debugging options. The default number is 0, which shows basic debugging messages.</dd> 
<dt><b>-o</b><i> overprovision-ratio-percentage</i></dt> 
<dd>Specify the percentage of the volume that will be used as overprovision area. This area is hidden to users, and utilized by F2FS cleaner. If not specified, the best number will be assigned automatically according to the partition size.</dd> 
<dt><b>-i</b></dt> 
<dd>Enable extended node bitmap.</dd> 
<dt><b>-s</b></dt> 
<dd>Enable safe resize.</dd> 
<dt><b>-V</b></dt> 
<dd>Print the version number and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>This version of <b>resize.f2fs</b> has been written by Jaegeuk Kim &lt;jaegeuk@kernel.org&gt;.</p> <h2>AVAILABILITY</h2>
<p><b>resize.f2fs</b> is available from git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs-tools.git.</p> <h2>SEE ALSO</h2>
<p><b>mkfs.f2fs(8),</b> <b><a href="/docs/linux/man/8-fsck-f2fs/">fsck.f2fs</a>(8),</b> <b><a href="/docs/linux/man/8-dump-f2fs/">dump.f2fs</a>(8),</b> <b><a href="/docs/linux/man/8-defrag-f2fs/">defrag.f2fs</a>(8),</b> <b>sload.f2fs(8).</b></p>
