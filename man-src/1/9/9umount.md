---
title: "9umount(1)"
name: "9umount"
section: "1"
letter: "9"
url: "/docs/linux/man/1-9umount/"
description: "9mount, 9bind, 9umount – mount/unmount 9p filesystems"
---

<p>9mount, 9bind, 9umount – mount/unmount 9p filesystems</p> <h2>SYNOPSIS</h2>
<p>9mount [ insuvx ] [ -a SPEC ] [ -c CACHE ] [ -d DEBUG ] [ -m MSIZE ] DIAL MOUNTPT</p><p>9bind OLD NEW</p><p>9umount MOUNTPT</p><h2>DESCRIPTION</h2>
<p><b>9mount</b> mounts a 9p filesystem served at DIAL on MOUNTPT. MOUNTPT must be writable by you and not sticky. DIAL is a dial string assuming one of the forms:</p>
<p>unix!SOCKET <br/> tcp!HOST[!PORT] <br/> virtio!CHANNEL <br/> -</p>
<p>where SOCKET is the name of a file representing a socket, HOST is a hostname, PORT is a port number or service name, and CHANNEL is a virtio channel name (currently ignored). - indicates that 9p messages should be read/written on stdin/stdout. <b>9mount</b> has several options:</p>
<dl> 
<dt>-0</dt> 
<dd>allow setuid files to be served (root only)</dd> 
<dt>-i</dt> 
<dd>mount the file system with your uid/gid</dd> 
<dt>-n</dt> 
<dd>dry-run, print mount command to stderr but don't actually mount anything</dd> 
<dt>-s</dt> 
<dd>single attach mode - all users accessing the mount point see the same filesystem (by default they'll each see a unique attach)</dd> 
<dt>-u</dt> 
<dd>use the 9P2000.u extensions</dd> 
<dt>-v</dt> 
<dd>allow device files to be served (root only)</dd> 
<dt>-x</dt> 
<dd>exclusive access - other users cannot access the mount point</dd> 
<dt>-a SPEC</dt> 
<dd>SPEC determines which file tree to mount when attaching to file servers that export multiple trees</dd> 
<dt>-c CACHE</dt> 
<dd>turns on caching using CACHE mode. Supported modes are <i>loose</i> (suitable for exclusive read-only mounts), <i>fscache</i>, and <i>mmap</i>.</dd> 
<dt>-d DEBUG</dt> 
<dd>comma seperated list of channels for which to enable debug output. Possible channels include: err, devel, 9p, vfs, conv, mux, trans, alloc, fcall.</dd> 
<dt>-m MSIZE</dt> 
<dd>specifies the maximum length of a single 9p message in bytes. Must be less than or equal to 8192 for non-root users.</dd>
</dl>
<p><b>9bind</b> performs a bind mount, making the tree visible at directory OLD also visible at mount point NEW.</p>
<p><b>9umount</b> unmounts a 9p filesystem previously mounted by you.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>$USER</dt> 
<dd>the uname to provide to the server.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>9mount -i 'unix!/tmp/ns.'$USER'.:0/factotum' $HOME/n/factotum</dt> 
<dd>mount p9p's factotum interface</dd> 
<dt>9mount 'tcp!sources.cs.bell-labs.com' $HOME/n/sources</dt> 
<dd>import plan 9's &quot;sources&quot;</dd> 
<dt>9mount -u -a/home/sqweek/mail 'tcp!wren!5640' $HOME/mail</dt> 
<dd>import my maildir from my server(wren), being served by ufs</dd> 
<dt>9mount -i 'tcp!wren' $HOME/n/wren; 9bind $HOME/n/wren/home/sqweek/mail $HOME/mail</dt> 
<dd>again importing my maildir, this time serving via u9fs</dd>
</dl> <h2>BUGS</h2>
<p><b>9mount</b> truncates user names and SPECs to 249 characters. <b>9umount</b> doesn't know this, so you won't be able to unmount anything outside your home directory. But you probably never bother logging out if your user name is that long.</p>
<p><b>9mount</b> doesn't update /etc/mtab.</p>
<p><b>9bind</b> only does a &quot;shallow&quot;, non-recursive bind - any mounted filesystems under the OLD tree will not appear mounted in the NEW tree.</p>
<p>If you <b>9bind</b> a non-9p filesystem outside your home directory, <b>9umount</b> won't let you unmount it.</p> <h2>AUTHOR</h2>
<p>sqweek@gmail.com</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mount/">mount</a></b>(1)</p>
