---
title: "glusterfs(8)"
name: "glusterfs"
section: "8"
letter: "g"
url: "/docs/linux/man/8-glusterfs/"
description: "glusterfs – clustered file system"
---

<p>GlusterFS – clustered file system</p> <h2>SYNOPSIS</h2>
<pre><code>glusterfs [options] [mountpoint]</code></pre><h2>DESCRIPTION</h2>
<p>GlusterFS is a clustered file system, capable of scaling to several peta-bytes. It aggregates various storage bricks over Infiniband RDMA or TCP/IP and interconnect into one large parallel network file system. Storage bricks can be made of any commodity hardware, such as x86-64 server with SATA-II RAID and Infiniband HBA.</p>
<p>GlusterFS is fully POSIX compliant file system. On client side, it has dependency on FUSE package, on server side, it works seemlessly on different operating systems. Currently supported on GNU/Linux and Solaris.</p>
 <h2>OPTIONS</h2> <h3>Basic options</h3>
<dl> 
<dt><b>-f, </b><b>--volfile=VOLUME-FILE</b></dt> 
<dd>File to use as VOLUME-FILE.</dd> 
<dt><b>-l, </b><b>--log-file=LOGFILE</b></dt> 
<dd>File to use for logging (the default is &lt;INSTALL-DIR&gt;/var/log/glusterfs/&lt;MOUNT-POINT&gt;.log).</dd> 
<dt><b>-L, </b><b>--log-level=LOGLEVEL</b></dt> 
<dd>Logging severity. Valid options are TRACE, DEBUG, INFO, WARNING, ERROR and CRITICAL (the default is INFO).</dd> 
<dt><b>-s, </b><b>--volfile-server=SERVER</b></dt> 
<dd>Server to get the volume from. This option overrides <b>--volfile </b> option.</dd> 
<dt><b>--volfile-max-fetch-attempts=MAX-ATTEMPTS</b></dt> 
<dd>Maximum number of connect attempts to server. This option should be provided with <b>--volfile-server</b> option (the default is 1).  </dd>
</dl> <h3>Advanced options</h3>
<dl> 
<dt><b>--acl</b></dt> 
<dd>Mount the filesystem with POSIX ACL support.</dd> 
<dt><b>--localtime-logging</b></dt> 
<dd>Enable localtime log timestamps.</dd> 
<dt><b>--debug</b></dt> 
<dd>Run in debug mode. This option sets <b>--no-daemon</b>, <b>--log-level</b> to DEBUG, and <b>--log-file</b> to console.</dd> 
<dt><b>--enable-ino32=BOOL</b></dt> 
<dd>Use 32-bit inodes when mounting to workaround application that doesn't support 64-bit inodes.</dd> 
<dt><b>--fopen-keep-cache[=BOOL]</b></dt> 
<dd>Do not purge the cache on file open (default: false).</dd> 
<dt><b>--mac-compat=BOOL</b></dt> 
<dd>Provide stubs for attributes needed for seamless operation on Macs (the default is off).</dd> 
<dt><b>-N, </b><b>--no-daemon</b></dt> 
<dd>Run in the foreground.</dd> 
<dt><b>-p, </b><b>--pid-file=PIDFILE</b></dt> 
<dd>File to use as PID file.</dd> 
<dt><b>--read-only</b></dt> 
<dd>Mount the file system in 'read-only' mode.</dd> 
<dt><b>--selinux</b></dt> 
<dd>Enable SELinux label (extended attributes) support on inodes.</dd> 
<dt><b>-S, </b><b>--socket-file=SOCKFILE</b></dt> 
<dd>File to use as unix-socket.</dd> 
<dt><b>--volfile-id=KEY</b></dt> 
<dd>Key of the volume file to be fetched from the server.</dd> 
<dt><b>--volfile-server-port=PORT</b></dt> 
<dd>Port number of volfile server.</dd> 
<dt><b>--volfile-server-transport=TRANSPORT</b></dt> 
<dd>Transport type to get volume file from server (the default is tcp).</dd> 
<dt><b>--volume-name=VOLUME-NAME</b></dt> 
<dd>Volume name to be used for MOUNT-POINT (the default is top most volume in VOLUME-FILE).</dd> 
<dt><b>--worm</b></dt> 
<dd>Mount the filesystem in 'worm' mode.</dd> 
<dt><b>--xlator-option=VOLUME-NAME.OPTION=VALUE</b></dt> 
<dd>Add/Override a translator option for a volume with the specified value.</dd> 
<dt><b>--subdir-mount=SUBDIR-MOUNT-PATH</b></dt> 
<dd>Mount subdirectory instead of the '/' of volume.  </dd>
</dl> <h3>Fuse options</h3>
<dl> 
<dt><b>--attr-times-granularity=NANOSECONDS</b></dt> 
<dd>Declare supported granularity of file attribute times (default is 0 which kernel handles as unspecified; valid real values are between 1 and 1000000000).</dd> 
<dt><b>--attribute-timeout=SECONDS</b></dt> 
<dd>Set attribute timeout to SECONDS for inodes in fuse kernel module (the default is 1).</dd> 
<dt><b>--background-qlen=N</b></dt> 
<dd>Set fuse module's background queue length to N (the default is 64).</dd> 
<dt><b>--congestion-threshold=N</b></dt> 
<dd>Set fuse module's congestion threshold to N (the default is 48).</dd> 
<dt><b>--direct-io-mode=BOOL|auto</b></dt> 
<dd>Specify fuse direct I/O strategy (the default is auto).</dd> 
<dt><b>--dump-fuse=PATH</b></dt> 
<dd>Dump fuse traffic to PATH</dd> 
<dt><b>--entry-timeout=SECONDS</b></dt> 
<dd>Set entry timeout to SECONDS in fuse kernel module (the default is 1).</dd> 
<dt><b>--gid-timeout=SECONDS</b></dt> 
<dd>Set auxiliary group list timeout to SECONDS for fuse translator (the default is 0).</dd> 
<dt><b>--kernel-writeback-cache=BOOL</b></dt> 
<dd>Enable fuse in-kernel writeback cache.</dd> 
<dt><b>--negative-timeout=SECONDS</b></dt> 
<dd>Set negative timeout to SECONDS in fuse kernel module (the default is 0).</dd> 
<dt><b>--auto-invalidation=BOOL</b></dt> 
<dd>controls whether fuse-kernel can auto-invalidate attribute, dentry and page-cache. Disable this only if same files/directories are not accessed across two different mounts concurrently [default: on].</dd> 
<dt><b>--volfile-check</b></dt> 
<dd>Enable strict volume file checking.  </dd>
</dl> <h3>Miscellaneous Options</h3>
<dl> 
<dt><b>-?, </b><b>--help</b></dt> 
<dd>Display this help.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display a short usage message.</dd> 
<dt><b>-V, </b><b>--version</b></dt> 
<dd>Print the program version.  </dd>
</dl> <h2>FILES</h2>
<p>/var/lib/glusterd/vols/*/*.vol</p> <h2>EXAMPLES</h2>
<p>mount a volume named foo on server bar with log level DEBUG on mount point /mnt/foo</p>
<p># glusterfs --log-level=DEBUG --volfile-id=foo --volfile-server=bar /mnt/foo</p>
 <h2>SEE ALSO</h2>
<pre><b>fusermount</b>(1), <b>mount.glusterfs</b>(8), <b>gluster</b>(8)
</pre> <h2>COPYRIGHT</h2>
<pre>Copyright(c) 2006-2011  Red Hat, Inc.  &lt;http://www.redhat.com&gt;
</pre>
