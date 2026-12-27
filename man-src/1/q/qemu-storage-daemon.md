---
title: "qemu-storage-daemon(1)"
name: "qemu-storage-daemon"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qemu-storage-daemon/"
description: "qemu-storage-daemon – QEMU storage daemon"
---

<p>qemu-storage-daemon – QEMU storage daemon</p> <h2>SYNOPSIS</h2>
<pre><code>qemu-storage-daemon [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>qemu-storage-daemon</b> provides disk image functionality from QEMU, <b>qemu-img</b>, and <b>qemu-nbd</b> in a long-running process controlled via QMP commands without running a virtual machine. It can export disk images, run block job operations, and perform other disk-related operations. The daemon is controlled via a QMP monitor and initial configuration from the command-line.</p>
<p>The daemon offers the following subset of QEMU features:</p> <ul> <li>Block nodes</li> <li>Block jobs</li> <li>Block exports</li> <li>Throttle groups</li> <li>Character devices</li> <li>Crypto and secrets</li> <li>QMP</li> <li>IOThreads</li>
</ul><p>Commands can be sent over a QEMU Monitor Protocol (QMP) connection. See the <b>qemu-storage-daemon-qmp-ref(7)</b> manual page for a description of the commands.</p>
<p>The daemon runs until it is stopped using the <b>quit</b> QMP command or SIGINT/SIGHUP/SIGTERM.</p>
<p><b>Warning:</b> Never modify images in use by a running virtual machine or any other process; this may destroy the image. Also, be aware that querying an image that is being modified by another process may encounter inconsistent state.</p> <h2>OPTIONS</h2>
<p>Standard options:</p> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help and exit</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information and exit</dd>
</dl><dl> 
<dt><b>-T, --trace [[enable=]PATTERN][,events=FILE][,file=FILE]</b></dt> 
<dd>Specify tracing options. <p><b>[enable=]PATTERN</b></p> </dd>
</dl> <p>Immediately enable events matching <i>PATTERN</i> (either event name or a globbing pattern). This option is only available if QEMU has been compiled with the <b>simple</b>, <b>log</b> or <b>ftrace</b> tracing backend. To specify multiple events or patterns, specify the <b>-trace</b> option multiple times.</p><p>Use <b>-trace help</b> to print a list of names of trace points.</p>
<p><b>events=FILE</b></p> <p>Immediately enable events listed in <i>FILE</i>. The file must contain one event name (as listed in the <b>trace-events-all</b> file) per line; globbing patterns are accepted too. This option is only available if QEMU has been compiled with the <b>simple</b>, <b>log</b> or <b>ftrace</b> tracing backend.</p><p><b>file=FILE</b></p> <p>Log output traces to <i>FILE</i>. This option is only available if QEMU has been compiled with the <b>simple</b> tracing backend.</p><dl> 
<dt><b>--blockdev BLOCKDEVDEF</b></dt> 
<dd>is a block node definition. See the <b><a href="/docs/linux/man/1-qemu-system/">qemu-system</a>(1)</b> manual page (in qemu-system-common package) for a description of block node properties and the <b><a href="/docs/linux/man/7-qemu-block-drivers/">qemu-block-drivers</a>(7)</b> manual page for a description of driver-specific parameters.</dd>
</dl><dl> 
<dt><b>--chardev CHARDEVDEF</b></dt> 
<dd>is a character device definition. See the <b><a href="/docs/linux/man/1-qemu-system/">qemu-system</a>(1)</b> manual page (in qemu-system-common package) for a description of character device properties. A common character device definition configures a UNIX domain socket:</dd>
</dl> 
<pre>--chardev socket,id=char1,path=/var/run/qsd-qmp.sock,server=on,wait=off
</pre>
<dl> 
<dt><b>--export [type=]nbd,id=&lt;id&gt;,node-name=&lt;node-name&gt;[,name=&lt;export-name&gt;][,writable=on|off][,bitmap=&lt;name&gt;]</b></dt> 
 
<dt><b>--export [type=]vhost-user-blk,id=&lt;id&gt;,node-name=&lt;node-name&gt;,addr.type=unix,addr.path=&lt;socket-path&gt;[,writable=on|off][,logical-block-size=&lt;block-size&gt;][,num-queues=&lt;num-queues&gt;]</b></dt> 
 
<dt><b>--export [type=]vhost-user-blk,id=&lt;id&gt;,node-name=&lt;node-name&gt;,addr.type=fd,addr.str=&lt;fd&gt;[,writable=on|off][,logical-block-size=&lt;block-size&gt;][,num-queues=&lt;num-queues&gt;]</b></dt> 
 
<dt><b>--export [type=]fuse,id=&lt;id&gt;,node-name=&lt;node-name&gt;,mountpoint=&lt;file&gt;[,growable=on|off][,writable=on|off][,allow-other=on|off|auto]</b></dt> 
 
<dt><b>--export [type=]vduse-blk,id=&lt;id&gt;,node-name=&lt;node-name&gt;,name=&lt;vduse-name&gt;[,writable=on|off][,num-queues=&lt;num-queues&gt;][,queue-size=&lt;queue-size&gt;][,logical-block-size=&lt;block-size&gt;][,serial=&lt;serial-number&gt;]</b></dt> 
<dd>is a block export definition. <b>node-name</b> is the block node that should be exported. <b>writable</b> determines whether or not the export allows write requests for modifying data (the default is off). <p>The <b>nbd</b> export type requires <b>--nbd-server</b> (see below). <b>name</b> is the NBD export name (if not specified, it defaults to the given <b>node-name</b>). <b>bitmap</b> is the name of a dirty bitmap reachable from the block node, so the NBD client can use NBD_OPT_SET_META_CONTEXT with the metadata context name &quot;qemu:dirty-bitmap:BITMAP&quot; to inspect the bitmap.</p> <p>The <b>vhost-user-blk</b> export type takes a vhost-user socket address on which it accept incoming connections. Both <b>addr.type=unix,addr.path=&lt;socket-path&gt;</b> for UNIX domain sockets and <b>addr.type=fd,addr.str=&lt;fd&gt;</b> for file descriptor passing are supported. <b>logical-block-size</b> sets the logical block size in bytes (the default is 512). <b>num-queues</b> sets the number of virtqueues (the default is 1).</p> <p>The <b>fuse</b> export type takes a mount point, which must be a regular file, on which to export the given block node. That file will not be changed, it will just appear to have the block node's content while the export is active (very much like mounting a filesystem on a directory does not change what the directory contains, it only shows a different content while the filesystem is mounted). Consequently, applications that have opened the given file before the export became active will continue to see its original content. If <b>growable</b> is set, writes after the end of the exported file will grow the block node to fit. The <b>allow-other</b> option controls whether users other than the user running the process will be allowed to access the export. Note that enabling this option as a non-root user requires enabling the user_allow_other option in the global fuse.conf configuration file. Setting <b>allow-other</b> to auto (the default) will try enabling this option, and on error fall back to disabling it.</p> <p>The <b>vduse-blk</b> export type takes a <b>name</b> (must be unique across the host) to create the VDUSE device. <b>num-queues</b> sets the number of virtqueues (the default is 1). <b>queue-size</b> sets the virtqueue descriptor table size (the default is 256).</p> <p>The instantiated VDUSE device must then be added to the vDPA bus using the <a href="/docs/linux/man/8-vdpa/">vdpa</a>(8) command from the iproute2 project:</p> </dd>
</dl> 
<pre># vdpa dev add name &lt;id&gt; mgmtdev vduse
</pre>
<p>The device can be removed from the vDPA bus later as follows:</p> 
<pre># vdpa dev del &lt;id&gt;
</pre>
<p>For more information about attaching vDPA devices to the host with virtio_vdpa.ko or attaching them to guests with vhost_vdpa.ko, see &lt;https://vdpa-dev.gitlab.io/&gt;.</p>
<p>For more information about VDUSE, see &lt;https://docs.kernel.org/userspace-api/vduse.html&gt;.</p><dl> 
<dt><b>--monitor MONITORDEF</b></dt> 
<dd>is a QMP monitor definition. See the <b><a href="/docs/linux/man/1-qemu-system/">qemu-system</a>(1)</b> manual page (in qemu-system-common package) for a description of QMP monitor properties. A common QMP monitor definition configures a monitor on character device <b>char1</b>:</dd>
</dl> 
<pre>--monitor chardev=char1
</pre>
<dl> 
<dt><b>--nbd-server addr.type=inet,addr.host=&lt;host&gt;,addr.port=&lt;port&gt;[,tls-creds=&lt;id&gt;][,tls-authz=&lt;id&gt;][,max-connections=&lt;n&gt;]</b></dt> 
 
<dt><b>--nbd-server addr.type=unix,addr.path=&lt;path&gt;[,tls-creds=&lt;id&gt;][,tls-authz=&lt;id&gt;][,max-connections=&lt;n&gt;]</b></dt> 
 
<dt><b>--nbd-server addr.type=fd,addr.str=&lt;fd&gt;[,tls-creds=&lt;id&gt;][,tls-authz=&lt;id&gt;][,max-connections=&lt;n&gt;]</b></dt> 
<dd>is a server for NBD exports. Both TCP and UNIX domain sockets are supported. A listen socket can be provided via file descriptor passing (see Examples below). TLS encryption can be configured using <b>--object</b> tls-creds-* and authz-* secrets (see below). <p>To configure an NBD server on UNIX domain socket path <b>/var/run/qsd-nbd.sock</b>:</p> </dd>
</dl> 
<pre>--nbd-server addr.type=unix,addr.path=/var/run/qsd-nbd.sock
</pre>
<dl> 
<dt><b>--object help</b></dt> 
 
<dt><b>--object &lt;type&gt;,help</b></dt> 
 
<dt><b>--object &lt;type&gt;[,&lt;property&gt;=&lt;value&gt;...]</b></dt> 
<dd>is a QEMU user creatable object definition. List object types with <b>help</b>. List object properties with <b>&lt;type&gt;,help</b>. See the <b><a href="/docs/linux/man/1-qemu/">qemu</a>(1)</b> manual page for a description of the object properties.</dd>
</dl><dl> 
<dt><b>--pidfile PATH</b></dt> 
<dd>is the path to a file where the daemon writes its pid. This allows scripts to stop the daemon by sending a signal:</dd>
</dl> 
<pre>$ kill -SIGTERM $(&lt;path/to/qsd.pid)
</pre>
<p>A file lock is applied to the file so only one instance of the daemon can run with a given pid file path. The daemon unlinks its pid file when terminating.</p>
<p>The pid file is written after chardevs, exports, and NBD servers have been created but before accepting connections. The daemon has started successfully when the pid file is written and clients may begin connecting.</p><dl> 
<dt><b>--daemonize</b></dt> 
<dd>Daemonize the process. The parent process will exit once startup is complete (i.e., after the pid file has been or would have been written) or failure occurs. Its exit code reflects whether the child has started up successfully or failed to do so.</dd>
</dl><h2>EXAMPLES</h2>
<p>Launch the daemon with QMP monitor socket <b>qmp.sock</b> so clients can execute QMP commands:</p> 
<pre>$ qemu-storage-daemon \
    --chardev socket,path=qmp.sock,server=on,wait=off,id=char1 \
    --monitor chardev=char1
</pre>
<p>Launch the daemon from Python with a QMP monitor socket using file descriptor passing so there is no need to busy wait for the QMP monitor to become available:</p> 
<pre>#!/usr/bin/env python3
import subprocess
import socket
sock_path = '/var/run/qmp.sock'
with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as listen_sock:
    listen_sock.bind(sock_path)
    listen_sock.listen()
    fd = listen_sock.fileno()
    subprocess.Popen(
        ['qemu-storage-daemon',
         '--chardev', f'socket,fd={fd},server=on,id=char1',
         '--monitor', 'chardev=char1'],
        pass_fds=[fd],
    )
# listen_sock was automatically closed when leaving the 'with' statement
# body. If the daemon process terminated early then the following connect()
# will fail with &quot;Connection refused&quot; because no process has the listen
# socket open anymore. Launch errors can be detected this way.
qmp_sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
qmp_sock.connect(sock_path)
...QMP interaction...
</pre>
<p>The same socket spawning approach also works with the <b>--nbd-server</b> <b>addr.type=fd,addr.str=&lt;fd&gt;</b> and <b>--export</b> <b>type=vhost-user-blk,addr.type=fd,addr.str=&lt;fd&gt;</b> options.</p>
<p>Export raw image file <b>disk.img</b> over NBD UNIX domain socket <b>nbd.sock</b>:</p> 
<pre>$ qemu-storage-daemon \
    --blockdev driver=file,node-name=disk,filename=disk.img \
    --nbd-server addr.type=unix,addr.path=nbd.sock \
    --export type=nbd,id=export,node-name=disk,writable=on
</pre>
<p>Export a qcow2 image file <b>disk.qcow2</b> as a vhost-user-blk device over UNIX domain socket <b>vhost-user-blk.sock</b>:</p> 
<pre>$ qemu-storage-daemon \
    --blockdev driver=file,node-name=file,filename=disk.qcow2 \
    --blockdev driver=qcow2,node-name=qcow2,file=file \
    --export type=vhost-user-blk,id=export,addr.type=unix,addr.path=vhost-user-blk.sock,node-name=qcow2
</pre>
<p>Export a qcow2 image file <b>disk.qcow2</b> via FUSE on itself, so the disk image file will then appear as a raw image:</p> 
<pre>$ qemu-storage-daemon \
    --blockdev driver=file,node-name=file,filename=disk.qcow2 \
    --blockdev driver=qcow2,node-name=qcow2,file=file \
    --export type=fuse,id=export,node-name=qcow2,mountpoint=disk.qcow2,writable=on
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-qemu/">qemu</a>(1)</b>, <b><a href="/docs/linux/man/7-qemu-block-drivers/">qemu-block-drivers</a>(7)</b>, <b>qemu-storage-daemon-qmp-ref(7)</b></p> <h2>Copyright</h2>
<p>2026, The QEMU Project Developers</p>
