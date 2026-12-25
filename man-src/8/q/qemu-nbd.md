---
title: "qemu-nbd(8)"
name: "qemu-nbd"
section: "8"
letter: "q"
url: "/docs/linux/man/8-qemu-nbd/"
description: "qemu-nbd – QEMU Disk Network Block Device Server"
---

<p>qemu-nbd – QEMU Disk Network Block Device Server</p> <h2>SYNOPSIS</h2>
<p>qemu-nbd [OPTION]... filename</p><p>qemu-nbd -L [OPTION]...</p><p>qemu-nbd -d dev</p><h2>DESCRIPTION</h2>
<p>Export a QEMU disk image using the NBD protocol.</p>
<p>Other uses:</p> <ul> <li>Bind a /dev/nbdX block device to a QEMU server (on Linux).</li> <li>As a client to query exports of a remote NBD server.</li>
</ul><h2>OPTIONS</h2>
<p><i>filename</i> is a disk image filename, or a set of block driver options if <b>--image-opts</b> is specified.</p>
<p><i>dev</i> is an NBD device.</p> <dl> 
<dt><b>--object type,id=ID,...</b></dt> 
<dd>Define a new instance of the <i>type</i> object class identified by <i>ID</i>. See the <b><a href="/docs/linux/man/1-qemu/">qemu</a>(1)</b> manual page for full details of the properties supported. The common object types that it makes sense to define are the <b>secret</b> object, which is used to supply passwords and/or encryption keys, and the <b>tls-creds</b> object, which is used to supply TLS credentials for the <b>qemu-nbd</b> server or client.</dd>
</dl><dl> 
<dt><b>-p, --port=PORT</b></dt> 
<dd>TCP port to listen on as a server, or connect to as a client (default <b>10809</b>).</dd>
</dl><dl> 
<dt><b>-o, --offset=OFFSET</b></dt> 
<dd>The offset into the image.</dd>
</dl><dl> 
<dt><b>-b, --bind=IFACE</b></dt> 
<dd>The interface to bind to as a server, or connect to as a client (default <b>0.0.0.0</b>).</dd>
</dl><dl> 
<dt><b>-k, --socket=PATH</b></dt> 
<dd>Use a unix socket with path <i>PATH</i>.</dd>
</dl><dl> 
<dt><b>--image-opts</b></dt> 
<dd>Treat <i>filename</i> as a set of image options, instead of a plain filename. If this flag is specified, the <b>-f</b> flag should not be used, instead the <b>format=</b> option should be set.</dd>
</dl><dl> 
<dt><b>-f, --format=FMT</b></dt> 
<dd>Force the use of the block driver for format <i>FMT</i> instead of auto-detecting.</dd>
</dl><dl> 
<dt><b>-r, --read-only</b></dt> 
<dd>Export the disk as read-only.</dd>
</dl><dl> 
<dt><b>-A, --allocation-depth</b></dt> 
<dd>Expose allocation depth information via the <b>qemu:allocation-depth</b> metadata context accessible through NBD_OPT_SET_META_CONTEXT.</dd>
</dl><dl> 
<dt><b>-B, --bitmap=NAME</b></dt> 
<dd>If <i>filename</i> has a qcow2 persistent bitmap <i>NAME</i>, expose that bitmap via the <b>qemu:dirty-bitmap:NAME</b> metadata context accessible through NBD_OPT_SET_META_CONTEXT.</dd>
</dl><dl> 
<dt><b>-s, --snapshot</b></dt> 
<dd>Use <i>filename</i> as an external snapshot, create a temporary file with <b>backing_file=</b><i>filename</i>, redirect the write to the temporary one.</dd>
</dl><dl> 
<dt><b>-l, --load-snapshot=SNAPSHOT_PARAM</b></dt> 
<dd>Load an internal snapshot inside <i>filename</i> and export it as an read-only device, SNAPSHOT_PARAM format is <b>snapshot.id=[ID],snapshot.name=[NAME]</b> or <b>[ID_OR_NAME]</b></dd>
</dl><dl> 
<dt><b>--cache=CACHE</b></dt> 
<dd>The cache mode to be used with the file. Valid values are: <b>none</b>, <b>writeback</b> (the default), <b>writethrough</b>, <b>directsync</b> and <b>unsafe</b>. See the documentation of the emulator's <b>-drive cache=...</b> option for more info.</dd>
</dl><dl> 
<dt><b>-n, --nocache</b></dt> 
<dd>Equivalent to <b>--cache=none</b>.</dd>
</dl><dl> 
<dt><b>--aio=AIO</b></dt> 
<dd>Set the asynchronous I/O mode between <b>threads</b> (the default), <b>native</b> (Linux only), and <b>io_uring</b> (Linux 5.1+).</dd>
</dl><dl> 
<dt><b>--discard=DISCARD</b></dt> 
<dd>Control whether <b>discard</b> (also known as <b>trim</b> or <b>unmap</b>) requests are ignored or passed to the filesystem. <i>DISCARD</i> is one of <b>ignore</b> (or <b>off</b>), <b>unmap</b> (or <b>on</b>). The default is <b>ignore</b>.</dd>
</dl><dl> 
<dt><b>--detect-zeroes=DETECT_ZEROES</b></dt> 
<dd>Control the automatic conversion of plain zero writes by the OS to driver-specific optimized zero write commands. <i>DETECT_ZEROES</i> is one of <b>off</b>, <b>on</b>, or <b>unmap</b>. <b>unmap</b> converts a zero write to an unmap operation and can only be used if <i>DISCARD</i> is set to <b>unmap</b>. The default is <b>off</b>.</dd>
</dl><dl> 
<dt><b>-c, --connect=DEV</b></dt> 
<dd>Connect <i>filename</i> to NBD device <i>DEV</i> (Linux only).</dd>
</dl><dl> 
<dt><b>-d, --disconnect</b></dt> 
<dd>Disconnect the device <i>DEV</i> (Linux only).</dd>
</dl><dl> 
<dt><b>-e, --shared=NUM</b></dt> 
<dd>Allow up to <i>NUM</i> clients to share the device (default <b>1</b>), 0 for unlimited.</dd>
</dl><dl> 
<dt><b>-t, --persistent</b></dt> 
<dd>Don't exit on the last connection.</dd>
</dl><dl> 
<dt><b>-x, --export-name=NAME</b></dt> 
<dd>Set the NBD volume export name (default of a zero-length string).</dd>
</dl><dl> 
<dt><b>-D, --description=DESCRIPTION</b></dt> 
<dd>Set the NBD volume export description, as a human-readable string.</dd>
</dl><dl> 
<dt><b>--handshake-limit=N</b></dt> 
<dd>Set the timeout for a client to successfully complete its handshake to N seconds (default 10), or 0 for no limit.</dd>
</dl><dl> 
<dt><b>-L, --list</b></dt> 
<dd>Connect as a client and list all details about the exports exposed by a remote NBD server. This enables list mode, and is incompatible with options that change behavior related to a specific export (such as <b>--export-name</b>, <b>--offset</b>, ...).</dd>
</dl><dl> 
<dt><b>--tls-creds=ID</b></dt> 
<dd>Enable mandatory TLS encryption for the server by setting the ID of the TLS credentials object previously created with the <b>--object</b> option; or provide the credentials needed for connecting as a client in list mode.</dd>
</dl><dl> 
<dt><b>--tls-hostname=hostname</b></dt> 
<dd>When validating an x509 certificate received over a TLS connection, the hostname that the NBD client used to connect will be checked against information in the server provided certificate. Sometimes it might be required to override the hostname used to perform this check. For example, if the NBD client is using a tunnel from localhost to connect to the remote server, the <b>--tls-hostname</b> option should be used to set the officially expected hostname of the remote NBD server. This can also be used if accessing NBD over a UNIX socket where there is no inherent hostname available. This is only permitted when acting as a NBD client with the <b>--list</b> option.</dd>
</dl><dl> 
<dt><b>--fork</b></dt> 
<dd>Fork off the server process and exit the parent once the server is running.</dd>
</dl><dl> 
<dt><b>--pid-file=PATH</b></dt> 
<dd>Store the server's process ID in the given file.</dd>
</dl><dl> 
<dt><b>--tls-authz=ID</b></dt> 
<dd>Specify the ID of a qauthz object previously created with the <b>--object</b> option. This will be used to authorize connecting users against their x509 distinguished name.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Display extra debugging information. This option also keeps the original <i>STDERR</i> stream open if the <b>qemu-nbd</b> process is daemonized due to other options like <b>--fork</b> or <b>-c</b>.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display this help and exit.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information and exit.</dd>
</dl><dl> 
<dt><b>-T, --trace [[enable=]PATTERN][,events=FILE][,file=FILE]</b></dt> 
<dd>Specify tracing options. <p><b>[enable=]PATTERN</b></p> </dd>
</dl> <p>Immediately enable events matching <i>PATTERN</i> (either event name or a globbing pattern). This option is only available if QEMU has been compiled with the <b>simple</b>, <b>log</b> or <b>ftrace</b> tracing backend. To specify multiple events or patterns, specify the <b>-trace</b> option multiple times.</p><p>Use <b>-trace help</b> to print a list of names of trace points.</p>
<p><b>events=FILE</b></p> <p>Immediately enable events listed in <i>FILE</i>. The file must contain one event name (as listed in the <b>trace-events-all</b> file) per line; globbing patterns are accepted too. This option is only available if QEMU has been compiled with the <b>simple</b>, <b>log</b> or <b>ftrace</b> tracing backend.</p><p><b>file=FILE</b></p> <p>Log output traces to <i>FILE</i>. This option is only available if QEMU has been compiled with the <b>simple</b> tracing backend.</p><h2>EXAMPLES</h2>
<p>Start a server listening on port 10809 that exposes only the guest-visible contents of a qcow2 file, with no TLS encryption, and with the default export name (an empty string). The command is one-shot, and will block until the first successful client disconnects:</p> 
<pre>qemu-nbd -f qcow2 file.qcow2
</pre>
<p>Start a long-running server listening with encryption on port 10810, and allow clients with a specific X.509 certificate to connect to a 1 megabyte subset of a raw file, using the export name 'subset':</p> 
<pre>qemu-nbd \
  --object tls-creds-x509,id=tls0,endpoint=server,dir=/path/to/qemutls \
  --object 'authz-simple,id=auth0,identity=CN=laptop.example.com,,\
            O=Example Org,,L=London,,ST=London,,C=GB' \
  --tls-creds tls0 --tls-authz auth0 \
  -t -x subset -p 10810 \
  --image-opts driver=raw,offset=1M,size=1M,file.driver=file,file.filename=file.raw
</pre>
<p>Serve a read-only copy of a guest image over a Unix socket with as many as 5 simultaneous readers, with a persistent process forked as a daemon:</p> 
<pre>qemu-nbd --fork --persistent --shared=5 --socket=/path/to/sock \
  --read-only --format=qcow2 file.qcow2
</pre>
<p>Expose the guest-visible contents of a qcow2 file via a block device /dev/nbd0 (and possibly creating /dev/nbd0p1 and friends for partitions found within), then disconnect the device when done. Access to bind <b>qemu-nbd</b> to a /dev/nbd device generally requires root privileges, and may also require the execution of <b>modprobe nbd</b> to enable the kernel NBD client module. <i>CAUTION</i>: Do not use this method to mount filesystems from an untrusted guest image - a malicious guest may have prepared the image to attempt to trigger kernel bugs in partition probing or file system mounting.</p> 
<pre>qemu-nbd -c /dev/nbd0 -f qcow2 file.qcow2
qemu-nbd -d /dev/nbd0
</pre>
<p>Query a remote server to see details about what export(s) it is serving on port 10809, and authenticating via PSK:</p> 
<pre>qemu-nbd \
  --object tls-creds-psk,id=tls0,dir=/tmp/keys,username=eblake,endpoint=client \
  --tls-creds tls0 -L -b remote.example.com
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-qemu/">qemu</a>(1)</b>, <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a>(1)</b></p> <h2>Author</h2>
<p>Anthony Liguori &lt;anthony@codemonkey.ws&gt;</p> <h2>Copyright</h2>
<p>2026, The QEMU Project Developers</p>
