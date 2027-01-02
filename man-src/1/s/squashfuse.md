---
title: "squashfuse(1)"
name: "squashfuse"
section: "1"
letter: "s"
url: "/docs/linux/man/1-squashfuse/"
description: "squashfuse – mount a SquashFS archive with FUSE"
---

<p><code>squashfuse</code> – mount a SquashFS archive with FUSE</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>squashfuse</code></td> <td>[<code>-o</code> <var>options</var>] <var>archive</var> <var>mountpoint</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>squashfuse</code> mounts the SquashFS filesystem <var>archive</var> on the directory <var>mountpoint</var>. The filesystem can be unmounted using <a href="/docs/linux/man/8-umount/">umount</a>(8) or fusermount(8). The <code>squashfuse</code> implementation is single-threaded.</p>
<p>Options supported by the fuse(8) library are supported. In addition the following options are supported:</p>
<dl> 
<dt><code>-o</code> <code>offset=N</code></dt> 
<dd>offset N bytes into archive to mount</dd>
</dl>
<dl> 
<dt><code>-o</code> <code>subdir=PATH</code></dt> 
<dd>mount subdirectory PATH as filesystem root</dd>
</dl>
<dl> 
<dt><code>-o</code> <code>notify_pipe=PATH</code></dt> 
<dd>named pipe that will receive 's' (success) or 'f' (failure) when the mountpoint is ready</dd>
</dl>
<p>Here is a selection of generally useful FUSE library options:</p>
<dl> 
<dt><code>-h,</code> <code>--help</code></dt> 
<dd>print help</dd> 
<dt><code>-V,</code> <code>--version</code></dt> 
<dd>show FUSE version</dd> 
<dt><code>-d,</code> <code>-o</code> <code>debug</code></dt> 
<dd>enable debug output (implies <code>-f</code>)</dd> 
<dt><code>-f</code></dt> 
<dd>foreground operation</dd> 
<dt><code>-o</code> <code>allow_other</code></dt> 
<dd>allow access by other users</dd> 
<dt><code>-o</code> <code>allow_root</code></dt> 
<dd>allow access by the superuser</dd>
</dl> <h2>SEE ALSO</h2>
<p>fuse(8), fusermount(8), <a href="/docs/linux/man/8-mount/">mount</a>(8), <a href="/docs/linux/man/8-umount/">umount</a>(8)</p>
