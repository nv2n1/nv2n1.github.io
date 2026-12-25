---
title: "fusermount-glusterfs(8)"
name: "fusermount-glusterfs"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fusermount-glusterfs/"
description: "mount.glusterfs – script to mount native GlusterFS volume"
---

<p><b>mount.glusterfs - script to mount native GlusterFS volume</b></p> <h2>SYNOPSIS</h2>
<p>mount -t glusterfs [-o &lt;options&gt;] &lt;volumeserver&gt;:/&lt;volume&gt;[/&lt;subdir&gt;] &lt;mountpoint&gt;</p><dl> 
<dt><b>mount -t glusterfs [-o &lt;options&gt;] &lt;server1&gt;,&lt;server2&gt;,</b></dt> 
<dd><b>&lt;server3&gt;,..&lt;serverN&gt;:/&lt;volname&gt;[/&lt;subdir&gt;] &lt;mount_point&gt;</b></dd> 
<dt><b>mount -t glusterfs [-o &lt;options&gt;] &lt;path/to/volumefile&gt; &lt;mountpoint&gt;</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>This tool is part of <b><a href="/docs/linux/man/8-glusterfs/">glusterfs</a></b>(8) package, which is used to mount using GlusterFS native binary.</p>
<p><b>mount.glusterfs</b> is meant to be used by the <a href="/docs/linux/man/8-mount/">mount</a>(8) command for mounting native GlusterFS client. This subcommand, however, can also be used as a standalone command with limited functionality.</p>
 <h2>OPTIONS</h2> <h3>Basic options</h3>
<dl> 
<dt><b>log-file=</b>LOG-FILE</dt> 
<dd>File to use for logging [default:/var/log/glusterfs/glusterfs.log]</dd> 
<dt><b>log-level=</b>LOG-LEVEL</dt> 
<dd>Logging severity. Valid options are TRACE, DEBUG, WARNING, ERROR, CRITICAL INFO and NONE [default: INFO]</dd> 
<dt><b>acl</b></dt> 
<dd>Mount the filesystem with POSIX ACL support</dd> 
<dt><b>fopen-keep-cache[=BOOL]</b></dt> 
<dd>Do not purge the cache on file open (default: false)</dd> 
<dt><b>worm</b></dt> 
<dd>Mount the filesystem in 'worm' mode</dd> 
<dt><b>aux-gfid-mount</b></dt> 
<dd>Enable access to filesystem through gfid directly</dd> 
<dt><b>ro</b></dt> 
<dd>Mount the filesystem read-only</dd> 
<dt><b>enable-ino32=</b>BOOL</dt> 
<dd>Use 32-bit inodes when mounting to workaround broken applications that don't support 64-bit inodes</dd> 
<dt><b>mem-accounting</b></dt> 
<dd>Enable internal memory accounting</dd> 
<dt><b>capability</b></dt> 
<dd>Enable file capability setting and retrival</dd> 
<dt><b>thin-client</b></dt> 
<dd>Enables thin mount and connects via gfproxyd daemon</dd> 
<dt><b>localtime-logging</b></dt> 
<dd>Use local timestamps instead of UTC in mount log entries  </dd>
</dl> <h3>Advanced options</h3>
<dl> 
<dt><b>attribute-timeout=</b>SECONDS</dt> 
<dd>Set attribute timeout to SECONDS for inodes in fuse kernel module [default: 1]</dd> 
<dt><b>entry-timeout=</b>SECONDS</dt> 
<dd>Set entry timeout to SECONDS in fuse kernel module [default: 1]</dd> 
<dt><b>background-qlen=</b>N</dt> 
<dd>Set fuse module's background queue length to N [default: 64]</dd> 
<dt><b>gid-timeout=</b>SECONDS</dt> 
<dd>Set auxiliary group list timeout to SECONDS for fuse translator [default: 0]</dd> 
<dt><b>negative-timeout=</b>SECONDS</dt> 
<dd>Set negative timeout to SECONDS in fuse kernel module [default: 0]</dd> 
<dt><b>volume-name=</b>VOLUME-NAME</dt> 
<dd>Volume name to be used for MOUNT-POINT [default: top most volume in VOLUME-FILE]</dd> 
<dt><b>direct-io-mode=</b>BOOL|auto</dt> 
<dd>Specify fuse direct I/O strategy [default: auto]</dd> 
<dt><b>congestion-threshold=</b>N</dt> 
<dd>Set fuse module's congestion threshold to N [default: 48]</dd> 
<dt>ubdir-mount=N</dt> 
<dd>Set the subdirectory mount option [default: NULL, ie, no subdirectory mount]</dd> 
<dt><b>backup-volfile-servers=</b>SERVERLIST</dt> 
<dd>Provide list of backup volfile servers in the following format [default: None] If use IPv6 address in SERVERLIST, it is required to use '[' and ']' to surround IPv6 address. <p><b>$ mount -t glusterfs -obackup-volfile-servers=&lt;server2&gt;:</b> <b> &lt;server3&gt;:...:&lt;serverN&gt; &lt;server1&gt;:/&lt;volname&gt; &lt;mount_point&gt;</b> <b>$ mount -t glusterfs -obackup-volfile-servers=&lt;[ipv6_addr2]&gt;:</b> <b> &lt;[ipv6_addr3]&gt;:...:&lt;[ipv6_addrN]&gt; &lt;ipv6_addr1&gt;:/&lt;volname&gt; &lt;mount_point&gt;</b></p>  </dd> 
<dt><b>backupvolfile-server=</b>SERVER</dt> 
<dd>Provide list of backup volfile servers in the following format [default: None] <p><b> $ mount -t glusterfs -obackupvolfile-server=&lt;server2&gt;</b> <b></b><b> &lt;server1&gt;:/&lt;volname&gt; &lt;mount_point&gt;</b></p>  </dd> 
<dt><b>fetch-attempts=</b>N</dt> 
<dd><b>Deprecated</b> option - placed here for backward compatibility [default: 1]</dd> 
<dt><b>lru-limit=</b>N</dt> 
<dd>Set fuse module's limit for number of inodes kept in LRU list to N [default: 65536]</dd> 
<dt><b>inode-table-size=</b>N</dt> 
<dd>Set the inode hash table size to N - this must be a power of 2 greater than or equal to 65536 and will be rounded up if not [default: 65536]</dd> 
<dt><b>invalidate-limit=</b>N</dt> 
<dd>Suspend fuse invalidations implied by 'lru-limit' if number of outstanding invalidations reaches N</dd> 
<dt><b>background-qlen=</b>N</dt> 
<dd>Set fuse module's background queue length to N [default: 64]</dd> 
<dt><b>no-root-squash=</b>BOOL</dt> 
<dd>disable root squashing for the trusted client [default: off]</dd> 
<dt><b>root-squash=</b>BOOL</dt> 
<dd>enable root squashing for the trusted client [default: on]</dd> 
<dt><b>use-readdirp=</b>BOOL</dt> 
<dd>Use readdirp() mode in fuse kernel module [default: on]</dd> 
<dt><b>dump-fuse=</b>PATH</dt> 
<dd>Dump fuse traffic to PATH</dd> 
<dt><b>kernel-writeback-cache=</b>BOOL</dt> 
<dd>Enable fuse in-kernel writeback cache [default: off]</dd> 
<dt><b>attr-times-granularity=</b>NS</dt> 
<dd>Declare supported granularity of file attribute [default: 0]</dd> 
<dt><b>auto-invalidation=</b>BOOL</dt> 
<dd>controls whether fuse-kernel can auto-invalidate attribute, dentry and page-cache. Disable this only if same files/directories are not accessed across two different mounts concurrently [default: on]</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/fstab</i></dt> 
<dd>A typical GlusterFS entry in /etc/fstab looks like below <p><b>server1:/mirror /mnt/mirror glusterfs log-file=/var/log/mirror.log,acl 0 0</b></p>  </dd> 
<dt><i>/proc/mounts</i></dt> 
<dd>An example entry of a GlusterFS mountpoint in /proc/mounts looks like below <p><b>server1:/mirror /mnt/glusterfs fuse.glusterfs rw,allow_other,default_permissions,max_read=131072 0 0</b></p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-glusterfs/">glusterfs</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-gluster/">gluster</a></b>(8)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright(c) 2006-2013 Red Hat, Inc. &lt;http://www.redhat.com&gt;</p>
