---
title: "squashfuse_ll(1)"
name: "squashfuse_ll"
section: "1"
letter: "s"
url: "/docs/linux/man/1-squashfuse_ll/"
description: "squashfuse_ll – mount a SquashFS archive with low-level FUSE"
---

<p><code>squashfuse_ll</code> – mount a SquashFS archive with low-level FUSE</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>squashfuse_ll</code></td> <td>[<code>-o</code> <var>options</var>] <var>archive</var> <var>mountpoint</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>squashfuse_ll</code> mounts the SquashFS filesystem using FUSE <var>archive</var> on the directory <var>mountpoint</var>. It is generally compatible with squashfuse(1) but it uses the higher performance low-level FUSE interface and it supports multi-threading.</p>
<p>See the squashfuse(1) man page for options. Note that some of the fuse(8) library options are only supported on high-level FUSE and so do not apply. These additional options are also supported, including some that are normally supported only in high-level FUSE:</p>
<dl> 
<dt><code>-o</code> <code>timeout=N</code></dt> 
<dd>idle N seconds for automatic unmount</dd> 
<dt><code>-o</code> <code>uid=N</code></dt> 
<dd>set file owner to uid N</dd> 
<dt><code>-o</code> <code>gid=N</code></dt> 
<dd>set file group to gid N</dd>
</dl> <h2>SEE ALSO</h2>
<p>squashfuse(1), fuse(8)</p>
