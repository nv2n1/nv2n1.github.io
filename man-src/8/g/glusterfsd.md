---
title: "glusterfsd(8)"
name: "glusterfsd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-glusterfsd/"
description: "GlusterFS – Clustered Filesystem."
---

<p>GlusterFS – Clustered Filesystem.</p> <h2>SYNOPSIS</h2>
<pre><code>glusterfsd [options] [mountpoint]</code></pre><h2>DESCRIPTION</h2>
<p>GlusterFS is a clustered file-system capable of scaling to several peta-bytes. It aggregates various storage bricks over Infiniband RDMA or TCP/IP interconnect into one large parallel network file system. Storage bricks can be made of any commodity hardware such as x86-64 server with SATA-II RAID and Infiniband HBA.</p>
<p>GlusterFS is fully POSIX compliant FileSystem. On client side, it has dependency on FUSE package, on server side, it works seemlessly on different OSes. (Currently supported on GNU/Linux, Solaris).</p>
 <h2>OPTIONS</h2>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h3>Basic options</h3>
<dl> 
<dt><b>-f, </b><b>--volfile=VOLUME-FILE</b></dt> 
<dd>File to use as VOLUME-FILE [default:/etc/glusterfs/glusterfs.vol]</dd> 
<dt><b>-l, </b><b>--log-file=LOGFILE</b></dt> 
<dd>File to use for logging [default:/var/log/glusterfs/glusterfs.log]</dd> 
<dt><b>-L, </b><b>--log-level=LOGLEVEL</b></dt> 
<dd>Logging severity. Valid options are TRACE, DEBUG, INFO, WARNING, ERROR and CRITICAL [default: WARNING]</dd> 
<dt><b>-s, </b><b>--volfile-server=SERVER</b></dt> 
<dd>Server to get the volume from. This option overrides <b>--volfile option</b>  </dd>
</dl> <h3>Advanced options</h3>
<dl> 
<dt><b>--localtime-logging</b></dt> 
<dd>Enable localtime log timestamps.</dd> 
<dt><b>--debug</b></dt> 
<dd>Run in debug mode. This option sets <b>--no-daemon</b>, <b>--log-level</b> to DEBUG and <b>--log-file</b> to console</dd> 
<dt><b>-N, </b><b>--no-daemon</b></dt> 
<dd>Run in foreground</dd> 
<dt><b>--read-only</b></dt> 
<dd>Makes the filesystem read-only</dd> 
<dt><b>-p, </b><b>--pid-file=PIDFILE</b></dt> 
<dd>File to use as pid file</dd> 
<dt><b>-S SOCKFILE</b></dt> 
<dd>Socket file to used for inter-process communication</dd> 
<dt><b>--brick-name DIRECTORY</b></dt> 
<dd>Directory to be used as export directory for GlusterFS</dd> 
<dt><b>--brick-port PORT</b></dt> 
<dd>Brick Port to be registered with Gluster portmapper</dd> 
<dt><b>--volfile-id=KEY</b></dt> 
<dd>KEY of the volume file to be fetched from server</dd> 
<dt><b>--volfile-server-port=PORT</b></dt> 
<dd>Port number of volfile server</dd> 
<dt><b>--volfile-server-transport=TRANSPORT</b></dt> 
<dd>Transport type to get volume file from server [default: tcp]</dd> 
<dt><b>--volume-name=VOLUME-NAME</b></dt> 
<dd>Volume name to be used for MOUNT-POINT [default: top most volume in VOLUME-FILE]</dd> 
<dt><b>--xlator-option=VOLUME-NAME.OPTION=VALUE</b></dt> 
<dd>Add/override a translator option for a volume with the specified value  </dd>
</dl> <h3>Fuse options</h3>
<dl> 
<dt><b>--attribute-timeout=SECONDS</b></dt> 
<dd>Set attribute timeout to SECONDS for inodes in fuse kernel module [default: 1]</dd> 
<dt><b>--entry-timeout=SECONDS</b></dt> 
<dd>Set entry timeout to SECONDS in fuse kernel module [default: 1]</dd> 
<dt><b>--direct-io-mode=BOOL</b></dt> 
<dd>Enable/Disable direct-io mode in fuse module [default: enable]</dd> 
<dt><b>--resolve-gids</b></dt> 
<dd>Resolve all auxiliary groups in fuse translator (max 32 otherwise)</dd> 
<dt><b>--auto-invalidation=BOOL</b></dt> 
<dd>controls whether fuse-kernel can auto-invalidate attribute, dentry and page-cache. Disable this only if same files/directories are not accessed across two different mounts concurrently [default: on]  </dd>
</dl> <h3>Miscellaneous Options</h3>
<dl> 
<dt><b>-?, </b><b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V, </b><b>--version</b></dt> 
<dd>Print program version  </dd>
</dl> <h2>FILES</h2>
<p>/etc/glusterfs/*.vol</p>
 <h2>EXAMPLES</h2>
<p>Start a GlusterFS server on localhost with volume name foo</p>
<p>glusterfsd -s localhost --volfile-id foo.server.media-disk-1 -p /var/lib/glusterd/vols/foo/run/server-media-disk-1.pid -S /tmp/&lt;uniqueid&gt;.socket --brick-name /media/disk-1 -l /var/log/glusterfs/bricks/media-disk-1.log --brick-port 24009 --xlator-option foo-server.listen-port=24009</p>
 <h2>SEE ALSO</h2>
<pre><b>fusermount</b>(1), <b>mount.glusterfs</b>(8), <b>gluster</b>(8)
</pre> <h2>COPYRIGHT</h2>
<pre>Copyright(c) 2006-2011  Gluster, Inc.  &lt;http://www.gluster.com&gt;
</pre>
