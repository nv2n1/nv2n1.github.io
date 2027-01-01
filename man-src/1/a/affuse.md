---
title: "affuse(1)"
name: "affuse"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affuse/"
description: "affuse – provide access to AFF containers"
---

<p><b>affuse </b>- provide access to AFF containers</p> <h2>SYNOPSIS</h2>
<pre><code>affuse [&lt;FUSE library options&gt;] aff_image mount_point</code></pre><h2>DESCRIPTION</h2>
<p>Provide access to AFF containers, allowing several advanced operations.</p>
<p>This file is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible file format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<p>FUSE options:</p> <dl> 
<dt><b><b>-d</b> <b>-o</b> debug</b></dt> 
<dd>Enable debug output (implies in <b>-f</b>).</dd> 
<dt><b><b>-f</b></b></dt> 
<dd>Foreground operation.</dd> 
<dt><b><b>-s</b></b></dt> 
<dd>Disable multi-threaded operation.</dd> 
<dt><b><b>-o</b> allow_other</b></dt> 
<dd>Allow access to other users.</dd> 
<dt><b><b>-o</b> allow_root</b></dt> 
<dd>Allow access to root.</dd> 
<dt><b><b>-o</b> auto_unmount</b></dt> 
<dd>Auto unmount on process termination.</dd> 
<dt><b><b>-o</b> nonempty</b></dt> 
<dd>Allow mounts over non-empty file/dir.</dd> 
<dt><b><b>-o</b> default_permissions</b></dt> 
<dd>Enable permission checking by kernel.</dd> 
<dt><b><b>-o</b> fsname=NAME</b></dt> 
<dd>Set filesystem name.</dd> 
<dt><b><b>-o</b> subtype=NAME</b></dt> 
<dd>Set filesystem type.</dd> 
<dt><b><b>-o</b> large_read</b></dt> 
<dd>Issue large read requests (2.4 only).</dd> 
<dt><b><b>-o</b> max_read=N</b></dt> 
<dd>Set maximum size of read requests.</dd> 
<dt><b><b>-o</b> hard_remove</b></dt> 
<dd>Immediate removal (don't hide files).</dd> 
<dt><b><b>-o</b> use_ino</b></dt> 
<dd>Let filesystem set inode numbers.</dd> 
<dt><b><b>-o</b> readdir_ino</b></dt> 
<dd>Try to fill in d_ino in readdir.</dd> 
<dt><b><b>-o</b> direct_io</b></dt> 
<dd>Use direct I/O.</dd> 
<dt><b><b>-o</b> kernel_cache</b></dt> 
<dd>Cache files in kernel.</dd> 
<dt><b><b>-o</b> [no]auto_cache</b></dt> 
<dd>Enable caching based on modification times (off).</dd> 
<dt><b><b>-o</b> umask=M</b></dt> 
<dd>Set file permissions (octal).</dd> 
<dt><b><b>-o</b> uid=N</b></dt> 
<dd>Sset file owner.</dd> 
<dt><b><b>-o</b> gid=N</b></dt> 
<dd>Set file group.</dd> 
<dt><b><b>-o</b> entry_timeout=T</b></dt> 
<dd>Cache timeout for names (1.0s).</dd> 
<dt><b><b>-o</b> negative_timeout=T</b></dt> 
<dd>Cache timeout for deleted names (0.0s).</dd> 
<dt><b><b>-o</b> attr_timeout=T</b></dt> 
<dd>Cache timeout for attributes (1.0s).</dd> 
<dt><b><b>-o</b> ac_attr_timeout=T</b></dt> 
<dd>Auto cache timeout for attributes (attr_timeout).</dd> 
<dt><b><b>-o</b> noforget</b></dt> 
<dd>Never forget cached inodes.</dd> 
<dt><b><b>-o</b> remember=T</b></dt> 
<dd>Remember cached inodes for T seconds (0s).</dd> 
<dt><b><b>-o</b> nopath</b></dt> 
<dd>Don't supply path if not necessary.</dd> 
<dt><b><b>-o</b> intr</b></dt> 
<dd>Allow requests to be interrupted.</dd> 
<dt><b><b>-o</b> intr_signal=NUM</b></dt> 
<dd>Signal to send on interrupt (10).</dd> 
<dt><b><b>-o</b> modules=M1[:M2...]</b></dt> 
<dd>Names of modules to push onto filesystem stack.</dd> 
<dt><b><b>-o</b> max_write=N</b></dt> 
<dd>Set maximum size of write requests.</dd> 
<dt><b><b>-o</b> max_readahead=N</b></dt> 
<dd>Set maximum readahead.</dd> 
<dt><b><b>-o</b> max_background=N</b></dt> 
<dd>Set number of maximum background requests.</dd> 
<dt><b><b>-o</b> congestion_threshold=N</b></dt> 
<dd>Set kernel's congestion threshold.</dd> 
<dt><b><b>-o</b> async_read</b></dt> 
<dd>Perform reads asynchronously (default).</dd> 
<dt><b><b>-o</b> sync_read</b></dt> 
<dd>Perform reads synchronously.</dd> 
<dt><b><b>-o</b> atomic_o_trunc</b></dt> 
<dd>Enable atomic open+truncate support.</dd> 
<dt><b><b>-o</b> big_writes</b></dt> 
<dd>Enable larger than 4kB writes.</dd> 
<dt><b><b>-o</b> no_remote_lock</b></dt> 
<dd>Disable remote file locking.</dd> 
<dt><b><b>-o</b> no_remote_flock</b></dt> 
<dd>Disable remote file locking (BSD).</dd> 
<dt><b><b>-o</b> no_remote_posix_lock</b></dt> 
<dd>Disable remove file locking (POSIX).</dd> 
<dt><b><b>-o</b> [no_]splice_write</b></dt> 
<dd>Use splice to write to the fuse device.</dd> 
<dt><b><b>-o</b> [no_]splice_move</b></dt> 
<dd>Move data while splicing to the fuse device.</dd> 
<dt><b><b>-o</b> [no_]splice_read</b></dt> 
<dd>Use splice to read from the fuse device.</dd>
</dl> <p>Module options:</p>
<p>[iconv]</p> <dl> 
<dt><b><b>-o</b> from_code=CHARSET</b></dt> 
<dd>Original encoding of file names (default: UTF-8).</dd> 
<dt><b><b>-o</b> to_code=CHARSET</b></dt> 
<dd>New encoding of the file names (default: UTF-8).</dd>
</dl> <p>[subdir]</p> <dl> 
<dt><b><b>-o</b> subdir=DIR</b></dt> 
<dd>Prepend this directory to all paths (mandatory).</dd> 
<dt><b><b>-o</b> [no]rellinks</b></dt> 
<dd>Transform absolute symlinks to relative.</dd>
</dl> <h2>NOTES</h2>
<p>Use fusermount3 <b>-u</b> <i>mount_point</i>, to unmount.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affcompare</b>(1), <b>affconvert</b>(1), <b>affcopy</b>(1), <b>affcrypto</b>(1), <b>affdiskprint</b>(1), <b>affinfo</b>(1), <b>affix</b>(1), <b>affrecover</b>(1), <b>affsegment</b>(1), <b>affsign</b>(1), <b>affstats</b>(1), <b>affverify</b>(1), <b>affxml</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
