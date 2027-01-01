---
title: "nfsdctl(8)"
name: "nfsdctl"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfsdctl/"
description: "nfsdctl – control program for the Linux kernel NFS server"
---

<p>nfsdctl – control program for the Linux kernel NFS server</p> <h2>SYNOPSIS</h2>
<pre><code>nfsdctl [ OPTION ] COMMAND ...</code></pre><h2>DESCRIPTION</h2>
<p>nfsdctl is a control and query program for the in-kernel NFS server. There are several subcommands (documented below) that allow the admin to configure or query different aspects of the NFS server.</p>
<p>To get information about different subcommand usage, pass the subcommand the --help parameter. For example:</p>
 <pre>nfsdctl listener --help</pre> <h2>OPTIONS</h2>
<p><b>-d, --debug</b></p>
<p>Enable debug logging</p>
<p><b>-h, --help</b></p>
<p>Print program help text</p>
<p><b>-s, --syslog</b></p>
<p>Log to syslog instead of to stderr (the default)</p>
<p><b>-V, --version</b></p>
<p>Print program version</p> <h2>SUBCOMMANDS</h2>
<p>Each subcommand can also accept its own set of options and arguments. The --help option is standard for all subcommands:</p>
<p><b>autostart</b></p>
<p>Start the server using the settings in the [nfsd] section of /etc/nfs.conf. This subcommand takes no arguments. Note that if a &quot;threads=&quot; value is not set in nfs.conf, 16 server threads will be brought online.</p>
<p><b>listener</b></p>
<p>Get/set the listening sockets for the server. Run this without arguments to get a list of the sockets on which the server is currently listening. To add or remove sockets, pass it whitespace-separated strings in the format:</p> <pre>{ +|- }{ protocol }:{ address }:{ port }</pre>  <pre>The fields are:</pre>  <pre>+ to add a listener, - to remove one
protocol: protocol name (e.g. tcp, udp, rdma)
address: hostname or address
port: port number or service name</pre>  <pre>All fields are required, except for the address. If address is an empty string,
then the listeners will be opened for INADDR_ANY and IN6ADDR_ANY_INIT for ipv6
(if enabled). The address can be either a hostname or an IP address. IPv4
addresses must be in dotted-quad form. IPv6 addresses should be in standard
colon separated form, and must be enclosed in square brackets.</pre> <p><b>nlm</b></p>
<p>Get information about NLM (lockd) settings in the current net namespace. This subcommand takes no arguments.</p>
<p><b>status</b></p>
<p>Get information about RPCs currently executing in the server. This subcommand takes no arguments.</p>
<p><b>threads</b></p>
<p>Get/set the number of running nfsd threads in each pool. Pass a list of integers to change the currently active number of threads. Passing it a value of 0 will shut down the NFS server. Run this without arguments to get the current number of running threads in each pool.</p>
 <pre>These options are specific to the &quot;threads&quot; subcommand:
-m, --min-threads=
    If set to a positive, non-zero value, then dynamic threading is enabled for
    nfsd.  In this mode, the traditional &quot;threads&quot; values are treated as a maximum
    number of threads. This specifies the minimum number of threads per pool. The
    kernel will start the minimum number and dynamically start and stop threads as
    needed. If the minimum is larger than the maximum, then dynamic threadis is
    disabled, and the maximum number is started.
-k, --fh-key-file=
    If set to the path of a file, use the first 128 bits of the sha1 hash
    of the file's contents as the server's filehandle signing key.
    Exports with the &quot;sign_fh&quot; export option will use this key to append an
    a signature to guard against filehandle guessing attacks.</pre> <p><b>version</b></p>
<p>Get/set the enabled NFS versions for the server. Run without arguments to get a list of supported versions and whether they are currently enabled or disabled. To enable or disable a version, pass it a string in the format:</p> <pre>{ +|- }{ MAJOR }{.{ MINOR }}</pre>  <pre>The fields are:</pre>  <pre>+ to enable a version, - to disable
MAJOR: the major version integer value
MINOR: the minor version integer value</pre>  <pre>The minorversion field is optional. If not given, it will disable or enable
all minorversions for that major version.</pre>  <pre>Note that versions can only be set when there are no nfsd threads running.</pre> <p><b>pool-mode</b></p>
<p>Get/set the host’s pool mode. This will cause the server to start threads that are pinned to either the CPU or the NUMA node. This can only be set when there are no nfsd threads running.</p> <pre>The available options are:
  global:  single large pool
  percpu:  pool per CPU
  pernode: pool per NUMA node
  auto:    choose a mode based on host configuration</pre> <h2>EXAMPLES</h2>
<p>Start the server with the settings in nfs.conf:</p>
 <pre>nfsdctl autostart</pre> <p>Get a list of current listening sockets:</p>
 <pre>nfsdctl listener</pre> <p>Show the supported and enabled NFS versions:</p>
 <pre>nfsdctl version</pre> <p>Add TCP listener on all addresses (both v4 and v6), port 2049:</p>
 <pre>nfsdctl listener +tcp::2049</pre> <p>Add RDMA listener on 1.2.3.4 port 20049:</p>
 <pre>nfsdctl listener +rdma:1.2.3.4:20049</pre> <p>Add same listener on IPv6 address f00::ba4 port 20050:</p>
 <pre>nfsdctl listener +rdma:[f00::ba4]:20050</pre> <p>Enable NFS version 3, disable v4.0:</p>
 <pre>nfsdctl version +3 -4.0</pre> <p>Change the number of running threads in first pool to 256:</p>
 <pre>nfsdctl threads 256</pre> <p>Set the pool-mode to &quot;pernode&quot;:</p>
 <pre>nfsdctl pool-mode pernode</pre> <h2>NOTES</h2>
<p>nfsdctl is intended to supersede rpc.nfsd(8), which controls the nfs server using the files under /proc/fs/nfsd. nfsdctl instead uses a <a href="/docs/linux/man/7-netlink/">netlink</a>(7) interface to achieve the same goals.</p>
<p>Most of the commands that query the NFS server can be run as an unprivileged user, but configuring the server typically requires an account with elevated privileges.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-nfs-conf/">nfs.conf</a>(5), rpc.nfsd(8), rpc.mountd(8), <a href="/docs/linux/man/5-exports/">exports</a>(5), <a href="/docs/linux/man/8-exportfs/">exportfs</a>(8), <a href="/docs/linux/man/8-rpc-rquotad/">rpc.rquotad</a>(8), <a href="/docs/linux/man/8-nfsstat/">nfsstat</a>(8), <a href="/docs/linux/man/5-netconfig/">netconfig</a>(5)</p> <h2>AUTHOR</h2>
<p>Jeff Layton</p>
