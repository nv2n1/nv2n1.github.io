---
title: "nbd-client(8)"
name: "nbd-client"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nbd-client/"
description: "nbd-client – connect to a server running nbd-server(1), to use its exported block device"
---

<p>nbd-client – connect to a server running <a href="/docs/linux/man/1-nbd-server/">nbd-server</a>(1), to use its exported block device</p> <h2>SYNOPSIS</h2>
<p>nbd-client host [ port ] nbd-device [ -connections num ] [ -sdp ] [ -swap ] [ -persist ] [ -nofork ] [ -nonetlink ] [ -systemd-mark ] [ -readonly ] [ -preinit ] [ -block-size block size ] [ -size bytes ] [ -timeout seconds ] [ -name name ] [ -certfile certfile ] [ -keyfile keyfile ] [ -cacertfile cacertfile ] [ -tlshostname hostname ] [ -priority gnutls-priority-string ]</p><p>nbd-client -unix path nbd-device [ -connections num ] [ -sdp ] [ -swap ] [ -persist ] [ -nofork ] [ -nonetlink ] [ -systemd-mark ] [ -readonly ] [ -preinit ] [ -block-size block size ] [ -size bytes ] [ -timeout seconds ] [ -name name ]</p><p>nbd-client nbd-device</p><p>nbd-client -d nbd-device</p><p>nbd-client -c nbd-device</p><p>nbd-client -l host [ port ]</p><p>nbd-client [ -netlink ] -l host</p><h2>DESCRIPTION</h2>
<p>With <b>nbd-client</b>, you can connect to a server running <b>nbd-server</b>, thus using raw diskspace from that server as a blockdevice on the local client.</p>
<p>To do this, support from the Linux Kernel is necessary, in the form of the Network Block Device (NBD). When you have that, either in the kernel, or as a module, you can connect to an NBD server and use its exported file through a block special file with major mode 43.</p>
<p>Optionally, long options can also be specified with two leading dashes.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-block-size </b><i>block size</i><b></b></dt> 
 
<dt><b>-b</b></dt> 
<dd>Use a blocksize of &quot;block size&quot;. Default is 512; allowed values are either 512, 1024, 2048 or 4096</dd> 
<dt><b>-connections </b><i>num</i><b></b></dt> 
 
<dt><b>-C</b></dt> 
<dd>Use <i>num</i> connections to the server, to allow speeding up request handling, at the cost of higher resource usage on the server. Use of this option requires kernel support available first with Linux 4.9.</dd> 
<dt><b>host</b></dt> 
<dd>The hostname or IP address of the machine running <b>nbd-server</b>. Since 2.9.15, the NBD utilities support IPv6.</dd> 
<dt><b>-timeout </b><i>seconds</i><b></b></dt> 
 
<dt><b>-t</b></dt> 
<dd>Set the connection timeout to &quot;seconds&quot;. For this to work, you need a kernel with support for the NBD_SET_TIMEOUT ioctl; this was introduced into Linus' tree on 2007-10-11, and will be part of kernel 2.6.24.</dd> 
<dt><b>port</b></dt> 
<dd>The TCP port on which <b>nbd-server</b> is running at the server. <p>The port number defaults to 10809, the IANA-assigned port number for the NBD protocol.</p> <p>Previous versions of the nbd tools supported an older version of the negotiation protocol known as &quot;oldstyle&quot;. This protocol version is no longer supported as of version 3.11 of the nbd support tools.</p> </dd> 
<dt><b>nbd-device</b></dt> 
<dd>The block special file (<i>/dev</i> entry) which this nbd-client should connect to, specified as a full path. <p>When the mode is used wherein no hostname or export name is specified, nbd-client will look up the necessary configuration in the <i>nbdtab</i> file. For more information, see <a href="/docs/linux/man/5-nbdtab/">nbdtab</a>(5).</p> </dd> 
<dt><b>-check</b></dt> 
 
<dt><b>-c</b></dt> 
<dd>Check whether the specified nbd device is connected. <p>If the device is connected, nbd-client will exit with an exit state of 0 and print the PID of the nbd-client instance that connected it to stdout.</p> <p>If the device is not connected or does not exist (for example because the nbd module was not loaded), nbd-client will exit with an exit state of 1 and not print anything on stdout.</p> <p>If an error occurred, nbd-client will exit with an exit state of 2, and not print anything on stdout either.</p> </dd> 
<dt><b>-disconnect</b></dt> 
 
<dt><b>-d</b></dt> 
<dd>Disconnect the specified nbd device from the server</dd> 
<dt><b>-list</b></dt> 
 
<dt><b>-l</b></dt> 
<dd>Ask the server for a list of available exports. If the server is exporting over IPv6 as well as over IPv4, this will list all exports twice; otherwise, it should list them all only once. <p>Note that this option <b>only</b> works with nbd-server processes running version 3.1 or above, and must be enabled in server configuration (with the &quot;allowlist&quot; option) before it can be used.</p> </dd> 
<dt><b>-nonetlink</b></dt> 
 
<dt><b>-L</b></dt> 
<dd>Starting with version 3.17, nbd-client will default to using the netlink interface to configure an NBD device. This option allows to use the older ioctl() interface to configure the device. <p>This option is only available if nbd-client was compiled against libnl-genl. If that is not the case, nbd-client will only be able to use the ioctl interface (and the option will not be available).</p> <p>Note that a future version of nbd-client will <b>require</b> the use of netlink, but it has not yet been decided when that will be the case.</p> </dd> 
<dt><b>-identifier </b><i>ident</i><b></b></dt> 
 
<dt><b>-i</b></dt> 
<dd>Added in 3.27, this tells nbd-client to set the netlink identifier (requires kernel 5.14 or newer), which can later be viewed at <b>/sys/block/nbdN/backend</b>. This prevents any process from using netlink to silently reconfigure the device to a different backend, making it easier to write idempotent code that is safe in the presence of configuration races. <p>This option is only available if nbd-client was compiled against libnl-genl. If that is not the case, nbd-client will only be able to use the ioctl interface (and the option will not be available).</p> <p>Note that a future version of nbd-client will <b>require</b> the use of netlink, but it has not yet been decided when that will be the case.</p> </dd> 
<dt><b>-persist</b></dt> 
 
<dt><b>-p</b></dt> 
<dd>When this option is specified, nbd-client will immediately try to reconnect an nbd device if the connection ever drops unexpectedly due to a lost server or something similar.</dd> 
<dt><b>-preinit</b></dt> 
 
<dt><b>-P</b></dt> 
<dd>When this option is specified, nbd-client will skip the usual negotiation with the server, and hand the socket to the kernel immediately after connecting. Only use this when connecting to specialized NBD servers specifically designed for it. This requires specifying the size of the device via the -B option, and does not support TLS.</dd> 
<dt><b>-readonly</b></dt> 
 
<dt><b>-R</b></dt> 
<dd>When this option is specified, nbd-client will tell the kernel to treat the device as read-only, even if the server would allow writes.</dd> 
<dt><b>-size </b><i>bytes</i><b></b></dt> 
 
<dt><b>-B </b><i>bytes</i><b></b></dt> 
<dd>Force the device size to the specified number of bytes, rather than using the value from server negotiation. Must be a multiple of the block size. If using preinit (-P) to skip negotiation, this option is required.</dd> 
<dt><b>-sdp</b></dt> 
 
<dt><b>-S</b></dt> 
<dd>Connect to the server using the Socket Direct Protocol (SDP), rather than IP. See <a href="/docs/linux/man/5-nbd-server/">nbd-server</a>(5) for details.</dd> 
<dt><b>-swap</b></dt> 
 
<dt><b>-s</b></dt> 
<dd>Specifies that this NBD device will be used as swapspace. This option attempts to prevent deadlocks by performing mlockall() and adjusting the oom-killer score at an appropriate time. It does not however guarantee that such deadlocks can be avoided.</dd> 
<dt><b>-systemd-mark</b></dt> 
 
<dt><b>-m</b></dt> 
<dd>The systemd init system requires that processes which should not be killed at shutdown time be marked appropriately by replacing the first letter of their argv[0] with an '@' sign. <p>This option will cause nbd-client to do so.</p> <p>Note that this only works if nbd-client is run from an initrd; i.e., systemd will ignore such a mark if run from a systemd unit file or from the command line.</p> </dd> 
<dt><b>-nofork</b></dt> 
 
<dt><b>-n</b></dt> 
<dd>Specifies that the NBD client should not detach and daemonize itself. This is mostly useful for debugging. <p>Note that nbd-client will still fork once to trigger an update to the device node's partition table. It is not possible to disable this.</p> </dd> 
<dt><b>-no-optgo</b></dt> 
 
<dt><b>-g</b></dt> 
<dd>Disable the use of the NBD_OPT_GO protocol message, and force the use of NBD_OPT_EXPORT_NAME instead. <p>The NBD protocol has two phases: the negotiation phase, and the transmission phase. To move from negotation to transmission, older clients sent the NBD_OPT_EXPORT_NAME message, for which the server could not produce an error message in case the export name did not exist (or the client had insufficient permissions to access it). Due to those limitations, a replacement message NBD_OPT_GO was created instead, which allows the server to reply with an error in case of any problems.</p> <p>The protocol allows for a server to discard a message which it does not understand; however, unfortunately some implementations (including older versions of nbd-server) did not handle that situation correctly and would get out of sync with the client when it sent a message which the server did not understand.</p> <p>When sending NBD_OPT_GO, nbd-client will try to do the right thing and fall back to NBD_OPT_EXPORT_NAME. However, when the server has the above-described bug, then this does not work. In such a situation, the client will issue a diagnostic suggesting the use of this option.</p> <p>Note that there is a corresponding option for nbdtab, too.</p> </dd> 
<dt><b>-name</b></dt> 
 
<dt><b>-N</b></dt> 
<dd>Specifies the name of the export that we want to use. If not specified, nbd-client will ask for a &quot;default&quot; export, if one exists on the server.</dd> 
<dt><b>-unix</b></dt> 
 
<dt><b>-u</b></dt> 
<dd>Connect to the server over a unix domain socket at <i>path</i>, rather than to a server over a TCP socket. The server must be listening on the given socket.</dd> 
<dt><b>-certfile </b><i>file</i><b></b></dt> 
 
<dt><b>-F</b></dt> 
<dd>Use the specified file as the client certificate for TLS authentication to the server.</dd> 
<dt><b>-keyfile </b><i>file</i><b></b></dt> 
 
<dt><b>-K</b></dt> 
<dd>Use the specified file as the private key for the client cerificate.</dd> 
<dt><b>-cacertfile </b><i>file</i><b></b></dt> 
 
<dt><b>-A</b></dt> 
<dd>Use the specified file as the CA certificate for TLS authentication to the server.</dd> 
<dt><b>-tlshostname </b><i>hostname</i><b></b></dt> 
 
<dt><b>-H</b></dt> 
<dd>Use the specified hostname for the TLS context. If not specified, the hostname used to connect to the server will be used.</dd> 
<dt><b>-priority </b><i>gnutls priority string</i><b></b></dt> 
 
<dt><b>-y</b></dt> 
<dd>Pass the specified priority string to GnuTLS. This can be used to configure the TLS connection; see the GnuTLS documentation for details. <p>The default value for this option is NORMAL:-VERS-TLS-ALL:+VERS-TLS1.2.</p> </dd>
</dl> <h3>TLS SUPPORT</h3>
<p>Enabling any of the TLS-related options causes the client to use the NBD_OPT_STARTTLS command to upgrade the connection to TLS. Since negotiating TLS support from userspace for a kernel socket would be very involved (if passing keys to kernel space were even possible, which it isn't), the way this is implemented is that the nbd-client process creates a socketpair, one side of which it hands to the kernel, and the other side of which is handed to an encrypting/decrypting proxy. This has the effect that all communication will be encrypted before being sent over the wire; however, doing so is not safe in combination with swapping over an NBD device:</p>
<p>In order to free memory by swapping, the kernel needs to be sure that the write to the nbd device has finalized. For this, it needs to be able to receive an NBD_CMD_WRITE reply which informs it that the write has completed successfully and that the memory may be released. Receiving data over the network, however, requires that the kernel <b>allocate</b> memory first, which is impossible if we're low on memory (a likely situation when trying to swap). This is likely to cause a deadlock when we're low on memory and there are high amounts of network traffic.</p>
<p>To remedy this situation, the kernel sets the PF_MEMALLOC option on the nbd socket; when low on memory, it will throw away all packets except for those destined to a socket with that option set, relying on the normal TCP retransmit system to ensure that data is not lost. This avoids the deadlock described above.</p>
<p>However, the PF_MEMALLOC option is set on the socket that is connected to the nbd device, not the encrypted socket connected to the encrypting/decrypting proxy. As such, when using TLS, the PF_MEMALLOC option is not set on the socket that actually receives data from the network, which means that the deadlock reappears.</p>
<p>For this reason, if the <b>-swap</b> option is used when TLS is in use, nbd-client will issue an appropriate warning.</p> <h2>EXAMPLES</h2>
<p>Some examples of nbd-client usage:</p>
<dl> 
<dt>•</dt> 
<dd>To connect to a server running on port 2000 at host &quot;server.domain.com&quot;, using the client's block special file &quot;/dev/nbd0&quot;: <p><b>nbd-client server.domain.com 2000</b> <b>/dev/nbd0</b></p> </dd> 
<dt>•</dt> 
<dd>To connect to a server running on port 2001 at host &quot;swapserver.domain.com&quot;, using the client's block special file &quot;/dev/nbd1&quot;, for swap purposes: <p><b>nbd-client swapserver.domain.com 2001 /dev/nbd1</b> <b>-swap</b></p> </dd> 
<dt>•</dt> 
<dd>To disconnect the above connection again (after making sure the block special file is not in use anymore): <p><b>nbd-client -d /dev/nbd1</b></p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>nbd-server (1).</p> <h2>AUTHOR</h2>
<p>The NBD kernel module and the NBD tools have been written by Pavel Macheck (pavel@ucw.cz).</p>
<p>The kernel module is now maintained by Paul Clements (Paul.Clements@steeleye.com), while the userland tools are maintained by Wouter Verhelst (wouter@debian.org)</p>
<p>This manual page was written by Wouter Verhelst (&lt;wouter@debian.org&gt;) for the Debian GNU/Linux system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, version 2, as published by the Free Software Foundation.</p>
