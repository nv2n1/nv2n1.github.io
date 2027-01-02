---
title: "borg2-umount(1)"
name: "borg2-umount"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-umount/"
description: "borg-umount – Unmounts the FUSE filesystem."
---

<p>borg-umount - Unmounts the FUSE filesystem.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] umount [options] MOUNTPOINT</code></pre><h2>DESCRIPTION</h2>
<p>This command unmounts a FUSE filesystem that was mounted with <b>borg mount</b>.</p>
<p>This is a convenience wrapper that just calls the platform-specific shell command - usually this is either umount or fusermount -u.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>MOUNTPOINT</b></dt> 
<dd>mountpoint of the filesystem to unmount</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Mounting the repository shows all archives (here: two archives of the series
# &quot;root&quot;, the short archive id is appended to make the directory names unique).
# Archives are loaded lazily, expect some delay when navigating to an archive
# for the first time.
$ borg mount /tmp/mymountpoint
$ ls /tmp/mymountpoint
root-1f7b3c2a  root-9e4d0b58
$ borg umount /tmp/mymountpoint
# BORG_MOUNT_ARCHIVE_DIR_FORMAT names the archive directories differently,
# using the placeholders of &quot;borg repo-list --format&quot;:
$ BORG_MOUNT_ARCHIVE_DIR_FORMAT='{name}-{time:%Y-%m-%d}' borg mount /tmp/mymountpoint
$ ls /tmp/mymountpoint
root-2016-02-14  root-2016-02-15
$ borg umount /tmp/mymountpoint
# The &quot;versions view&quot; merges all archives in the repository
# and provides a versioned view on files.
$ borg mount -o versions /tmp/mymountpoint
$ ls -l /tmp/mymountpoint/home/user/doc.txt/
total 47
-rw-r--r-- 1 user group 12167 Aug 28 23:14 doc.00001.txt
-rw-r--r-- 1 user group 11444 Aug 28 23:15 doc.00002.txt
$ borg umount /tmp/mymountpoint
# Archive filters are supported.
# These are especially handy for the &quot;versions view&quot;,
# which does not support lazy processing of archives.
$ borg mount -o versions --match-archives 'sh:*-my-home' --last 10 /tmp/mymountpoint
# Exclusion options are supported.
# These can speed up mounting and lower memory needs significantly.
$ borg mount -r /path/to/repo /tmp/mymountpoint only/that/path
$ borg mount --exclude '...' /tmp/mymountpoint
</pre>
<h3>borgfs</h3> 
<pre>$ echo '/mnt/backup /tmp/myrepo fuse.borgfs defaults,noauto 0 0' &gt;&gt; /etc/fstab
$ mount /tmp/myrepo
$ ls /tmp/myrepo
root-2016-02-01 root-2016-02-15
</pre>
<p><b>Note:</b></p> <p><b>borgfs</b> will be automatically provided if you used a distribution package or <b>pip</b> to install Borg. Users of the standalone binary will have to manually create a symlink (see <i>pyinstaller-binary</i>).</p><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i>, <i><a href="/docs/linux/man/1-borg-mount/">borg-mount</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
