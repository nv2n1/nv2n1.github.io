---
title: "btplay(1)"
name: "btplay"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btplay/"
description: "btplay – Directly play video torrents using btfs."
---

<p>btplay – Directly play video torrents using btfs.</p> <h2>SYNOPSIS</h2>
<pre><code>btplay [OPTIONS]... torrentlink</code></pre><h2>DESCRIPTION</h2>
<p>btfs uses fuse (filesystem in user space) to expose a bittorrent source as a normal directory on your filesystem.</p>
<p>btplay is a wrapper for btfs that mounts and plays the video directly without a user having to specify a mount point. You can pass either a .torrent link or a magnet link contained in single quotation marks.</p>
 <h2>OPTIONS</h2>
<p>Usage: btplay [OPTIONS...] torrentlink</p>
<p><b>BTFS Options</b></p>
<p><b>-v, --version</b></p>
<p>Show version information.</p>
<p><b>-h, --help</b></p>
<p>Displays usage for the tool.</p>
<p><b>-b, --browse-only</b></p>
<p>Download metadata only.</p>
<p><b>-k, --keep</b></p>
<p>Keep files after unmount.</p>

<p><b>FUSE Options</b></p>
<p><b>-d, -o debug</b></p>
<p>Enable debug output (implies -f).</p>
<p><b>-f</b></p>
<p>Foreground operation.</p>
<p><b>-s</b></p>
<p>Disable multi-threaded operation.</p>
<p><b>-o allow_other</b></p>
<p>Allow access to other users.</p>
<p><b>-o allow_root</b></p>
<p>Allow access to root.</p>
<p><b>-o auto_unmount</b></p>
<p>Auto unmount on process termination.</p>
<p><b>-o nonempty</b></p>
<p>Allow mounts over non-empty file/dir.</p>
<p><b>-o default_permissions</b></p>
<p>Enable permission checking by kernel.</p>
<p><b>-o fsname=NAME</b></p>
<p>Set filesystem name.</p>
<p><b>-o suptype=NAME</b></p>
<p>Set filesystem type.</p>
<p><b>-o large_read</b></p>
<p>Issue large read requests.</p>
<p><b>-o max_read=N</b></p>
<p>Set maximum size of read requests.</p>
<p><b>-o hard_remove</b></p>
<p>Immediate removal (don't hide files).</p>
<p><b>-o use_ino</b></p>
<p>Let filesystem set inode numbers.</p>
<p><b>-o readdir_ino</b></p>
<p>Try to fill in d_ino in readdir.</p>
<p><b>-o direct_io</b></p>
<p>Use direct I/O.</p>
<p><b>-o kernel_cache</b></p>
<p>Cache files in kernel.</p>
<p><b>-o [no]auto_cache</b></p>
<p>Enable caching based on modification times (off).</p>
<p><b>-o umask=M</b></p>
<p>Set file permissions (octal).</p>
<p><b>-o uid=N</b></p>
<p>Set file owner.</p>
<p><b>-o gid=N</b></p>
<p>Set file group.</p>
<p><b>-o entry_timeout=T</b></p>
<p>Cache timeout for names (1.0s).</p>
<p><b>-o negative_timeout=T</b></p>
<p>Cache timeout for deleted names (0.0s).</p>
<p><b>-o attr_timeout=T</b></p>
<p>Cache timeout for attributes (1.0s).</p>
<p><b>-o ac_attr_timeout=T</b></p>
<p>Auto cache timeout for attributes (attr_timeout)</p>
<p><b>-o noforget</b></p>
<p>Never forget cached inodes.</p>
<p><b>-o remember=T</b></p>
<p>Remember cached inodes fot T seconds (0s).</p>
<p><b>-o nopath</b></p>
<p>Don't supply path if not necessary.</p>
<p><b>-o intr</b></p>
<p>Allow requests to be interrupted.</p>
<p><b>-o intr_signal=NUM</b></p>
<p>Signal to send on interript (10).</p>
<p><b>-o modules=M1[:M2...]</b></p>
<p>Names of modules to push onto filesystem stack.</p>
<p><b>Module Options</b></p>
<p><b>[iconv]</b></p>
<p><b>-o from_code=CHARSET</b></p>
<p>Original encoding of file names (default: UTF-8).</p>
<p><b>-o to_code=CHARSET</b></p>
<p>New encoding of the file names (default: UTF-8).</p>
<p><b>[subdir]</b></p>
<p><b>-o subdir=DIR</b></p>
<p>Prepend this directory to all paths (madatory).</p>
<p><b>-o [no]rellinks</b></p>
<p>Transform absolute symlinks to relative.</p>
 <h2>REPORTING BUGS</h2>
<p>Please file issues on the GitHub bug tracker: https://github.com/johang/btfs/issues</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fuse/">fuse</a></b>(1), <b>btfs</b>(1)</p>
 <h2>AUTHORS</h2>
<p>This manual page was written by Jonathan Carter &lt;jonathan@ubuntu.com&gt; btplay was written by Johan Gunnarsson &lt;johan.gunnarsson@gmail.com&gt;</p>
