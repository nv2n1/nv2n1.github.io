---
title: "bup-fuse(1)"
name: "bup-fuse"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-fuse/"
description: "bup-fuse – mount a bup repository as a filesystem"
---

<p>bup-fuse – mount a bup repository as a filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>bup fuse [-d] [-f] [-o] &lt;mountpoint&gt;</code></pre><h2>DESCRIPTION</h2>
<p>bup fuse opens a bup repository and exports it as a fuse(7) userspace filesystem.</p>
<p>This feature is only available on systems (such as Linux) which support FUSE.</p>
<p><b>WARNING</b>: bup fuse is still experimental and does not enforce any file permissions! All files will be readable by all users.</p>
<p>When you’re done accessing the mounted fuse filesystem, you should unmount it with <a href="/docs/linux/man/8-umount/">umount</a>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d, --debug</dt> 
<dd>run in the foreground and print FUSE debug information for each request.</dd> 
<dt>-f, --foreground</dt> 
<dd>run in the foreground and exit only when the filesystem is unmounted.</dd> 
<dt>-o, --allow-other</dt> 
<dd>permit other users to access the filesystem. Necessary for exporting the filesystem via Samba, for example.</dd> 
<dt>--meta</dt> 
<dd>report some of the original metadata (when available) for the mounted paths (currently the uid, gid, mode, and timestamps). Without this, only generic values will be presented. This option is not yet enabled by default because it may negatively affect performance, and note that any timestamps before 1970-01-01 UTC (i.e. before the Unix epoch) will be presented as 1970-01-01 UTC.</dd> 
<dt>-v, --verbose</dt> 
<dd>increase verbosity (can be used more than once).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>rm -rf /tmp/buptest
mkdir /tmp/buptest
sudo bup fuse -d /tmp/buptest
ls /tmp/buptest/*/latest
...
umount /tmp/buptest
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>fuse(7), <a href="/docs/linux/man/1-fusermount/">fusermount</a>(1), bup-ls(1), bup-ftp(1), bup-restore(1), bup-web(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
