---
title: "zfs-rewrite(8)"
name: "zfs-rewrite"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-rewrite/"
description: "zfs-rewrite – rewrite specified files without modification"
---

<p><code>zfs-rewrite</code> – rewrite specified files without modification</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>rewrite</code> [<code>-Prvx</code>] [<code>-l</code> <var>length</var>] [<code>-o</code> <var>offset</var>] <var>file</var>|<var>directory</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Rewrite blocks of specified <var>file</var> as is without modification at a new location and possibly with new properties, as if they were atomically read and written back. See NOTES. for more information about property changes that may be applied during rewrite.</p>
<dl> 
<dt><code>-P</code></dt> 
<dd>Perform physical rewrite, preserving logical birth time of blocks. By default, rewrite updates logical birth times, making blocks appear as modified in snapshots and incremental send streams. Physical rewrite preserves logical birth times, avoiding unnecessary inclusion in incremental streams. Physical rewrite requires the <b>physical_rewrite</b> feature to be enabled on the pool.</dd> 
<dt><code>-l</code> <var>length</var></dt> 
<dd>Rewrite at most this number of bytes.</dd> 
<dt><code>-o</code> <var>offset</var></dt> 
<dd>Start at this offset in bytes.</dd> 
<dt><code>-r</code></dt> 
<dd>Recurse into directories.</dd> 
<dt><code>-v</code></dt> 
<dd>Print names of all successfully rewritten files.</dd> 
<dt><code>-x</code></dt> 
<dd>Don't cross file system mount points when recursing.</dd>
</dl> <h2>NOTES</h2>
<p>Rewrite works by replacing an existing block with a new block of the same logical size. Changed dataset properties that operate on the data or metadata without changing the logical size will be applied. These include <b>checksum</b>, <b>compression</b>, <b>dedup</b> and <b>copies</b>. Changes to properties that affect the size of a logical block, like <b>recordsize</b>, will have no effect.</p>
<p>Rewrite of cloned blocks and blocks that are part of any snapshots, same as some property changes may increase pool space usage. Holes that were never written or were previously zero-compressed are not rewritten and will remain holes even if compression is disabled.</p>
<p>If a <code>-l</code> or <code>-o</code> value request a rewrite to regions past the end of the file, then those regions are silently ignored, and no error is reported.</p>
<p>By default, rewritten blocks update their logical birth time, meaning they will be included in incremental <code>zfs</code> <code>send</code> streams as modified data. When the <code>-P</code> flag is used, rewritten blocks preserve their logical birth time, since there are no user data changes.</p> <h2>SEE ALSO</h2>
<p>zfsprops(7), zpool-features(7)</p>
