---
title: "borg-umount(1)"
name: "borg-umount"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-umount/"
description: "borg-umount – un-mount the FUSE filesystem"
---

<p>borg-umount - un-mount the FUSE filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] umount [options] MOUNTPOINT</code></pre><h2>DESCRIPTION</h2>
<p>This command unmounts a FUSE filesystem that was mounted with <b>borg mount</b>.</p>
<p>This is a convenience wrapper that just calls the platform-specific shell command - usually this is either umount or fusermount -u.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>MOUNTPOINT</b></dt> 
<dd>mountpoint of the filesystem to umount</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Mounting the repository shows all archives.
# Archives are loaded lazily, expect some delay when navigating to an archive
# for the first time.
$ borg mount /path/to/repo /tmp/mymountpoint
$ ls /tmp/mymountpoint
root-2016-02-14 root-2016-02-15
$ borg umount /tmp/mymountpoint
# Mounting a specific archive is possible as well.
$ borg mount /path/to/repo::root-2016-02-15 /tmp/mymountpoint
$ ls /tmp/mymountpoint
bin  boot  etc      home  lib  lib64  lost+found  media  mnt  opt
root  sbin  srv  tmp  usr  var
$ borg umount /tmp/mymountpoint
# The &quot;versions view&quot; merges all archives in the repository
# and provides a versioned view on files.
$ borg mount -o versions /path/to/repo /tmp/mymountpoint
$ ls -l /tmp/mymountpoint/home/user/doc.txt/
total 24
-rw-rw-r-- 1 user group 12357 Aug 26 21:19 doc.cda00bc9.txt
-rw-rw-r-- 1 user group 12204 Aug 26 21:04 doc.fa760f28.txt
$ borg umount /tmp/mymountpoint
# Archive filters are supported.
# These are especially handy for the &quot;versions view&quot;,
# which does not support lazy processing of archives.
$ borg mount -o versions --glob-archives '*-my-home' --last 10 /path/to/repo /tmp/mymountpoint
# Exclusion options are supported.
# These can speed up mounting and lower memory needs significantly.
$ borg mount /path/to/repo /tmp/mymountpoint only/that/path
$ borg mount --exclude '...' /path/to/repo /tmp/mymountpoint
# When using BORG_REPO env var, use :: as positional argument:
export BORG_REPO=/path/to/repo
# Mount the whole repo:
borg mount :: /tmp/mymountpoint
# Mount some specific archive:
borg mount ::root-2016-02-15 /tmp/mymountpoint
</pre>
<h3>borgfs</h3> 
<pre>$ echo '/mnt/backup /tmp/myrepo fuse.borgfs defaults,noauto 0 0' &gt;&gt; /etc/fstab
$ echo '/mnt/backup::root-2016-02-15 /tmp/myarchive fuse.borgfs defaults,noauto 0 0' &gt;&gt; /etc/fstab
$ mount /tmp/myrepo
$ mount /tmp/myarchive
$ ls /tmp/myrepo
root-2016-02-01 root-2016-02-15
$ ls /tmp/myarchive
bin  boot  etc      home  lib  lib64  lost+found  media  mnt  opt  root  sbin  srv  tmp  usr  var
</pre>
<p><b>Note:</b></p> <p><b>borgfs</b> will be automatically provided if you used a distribution package or <b>pip</b> to install Borg. Users of the standalone binary will have to manually create a symlink (see <i>pyinstaller-binary</i>).</p><h2>SEE ALSO</h2>
<p><i>borg-common(1)</i>, <i>borg-mount(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
