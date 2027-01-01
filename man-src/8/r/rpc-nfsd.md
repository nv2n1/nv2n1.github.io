---
title: "rpc.nfsd(8)"
name: "rpc-nfsd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpc-nfsd/"
description: "rpc.nfsd – NFS server process"
---

<p>rpc.nfsd – NFS server process</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/rpc.nfsd [options] nproc</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rpc.nfsd</b> program implements the user level part of the NFS service. The main functionality is handled by the <b>nfsd</b> kernel module. The user space program merely specifies what sort of sockets the kernel service should listen on, what NFS versions it should support, and how many kernel threads it should use.</p>
<p>The <b>rpc.mountd</b> server provides an ancillary service needed to satisfy mount requests by NFS clients.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d or --debug</b></dt> 
<dd>enable logging of debugging messages</dd> 
<dt><b>-H or --host hostname</b></dt> 
<dd>specify a particular hostname (or address) that NFS requests will be accepted on. By default, <b>rpc.nfsd</b> will accept NFS requests on all known network addresses. Note that <b>lockd</b> (which performs file locking services for NFS) may still accept request on all known network addresses. This may change in future releases of the Linux Kernel. This option can be used multiple times to listen to more than one interface.</dd> 
<dt><b>-S or --scope scope</b></dt> 
<dd>NFSv4.1 and later require the server to report a &quot;scope&quot; which is used by the clients to detect if two connections are to the same server. By default Linux NFSD uses the host name as the scope. <p>It is particularly important for high-availability configurations to ensure that all potential server nodes report the same server scope.</p> </dd> 
<dt><b>-p or --port port</b></dt> 
<dd>specify a different port to listen on for NFS requests. By default, <b>rpc.nfsd</b> will listen on port 2049.</dd> 
<dt><b>-r or --rdma</b></dt> 
<dd>specify that NFS requests on the standard RDMA port (&quot;nfsrdma&quot;, port 20049) should be honored.</dd> 
<dt><b>--rdma=</b><i>port</i></dt> 
<dd>Listen for RDMA requests on an alternate port - may be a number or a name listed in <b>/etc/services</b>.</dd> 
<dt><b>-N or --no-nfs-version vers</b></dt> 
<dd>This option can be used to request that <b>rpc.nfsd</b> does not offer certain versions of NFS. The current version of <b>rpc.nfsd</b> can support major NFS versions 3,4 and the minor versions 4.0, 4.1 and 4.2.</dd> 
<dt><b>-s or --syslog</b></dt> 
<dd>By default, <b>rpc.nfsd</b> logs error messages (and debug messages, if enabled) to stderr. This option makes <b>rpc.nfsd</b> log these messages to syslog instead. Note that errors encountered during option processing will still be logged to stderr regardless of this option.</dd> 
<dt><b>-t or --tcp</b></dt> 
<dd>Instruct the kernel nfs server to open and listen on a TCP socket. This is the default.</dd> 
<dt><b>-T or --no-tcp</b></dt> 
<dd>Instruct the kernel nfs server not to open and listen on a TCP socket.</dd> 
<dt><b>-u or --udp</b></dt> 
<dd>Instruct the kernel nfs server to open and listen on a UDP socket.</dd> 
<dt><b>-U or --no-udp</b></dt> 
<dd>Instruct the kernel nfs server not to open and listen on a UDP socket. This is the default.</dd> 
<dt><b>-V or --nfs-version vers</b></dt> 
<dd>This option can be used to request that <b>rpc.nfsd</b> offer certain versions of NFS. The current version of <b>rpc.nfsd</b> can support major NFS versions 3,4 and the minor versions 4.0, 4.1 and 4.2.</dd> 
<dt><b>-L or --lease-time seconds</b></dt> 
<dd>Set the lease-time used for NFSv4. This corresponds to how often clients need to confirm their state with the server. Valid range is from 10 to 3600 seconds.</dd> 
<dt><b>-G or --grace-time seconds</b></dt> 
<dd>Set the grace-time used for NFSv4 and NLM (for NFSv2 and NFSv3). New file open requests (NFSv4) and new file locks (NLM) will not be allowed until after this time has passed to allow clients to recover state.</dd> 
<dt><i>nproc</i></dt> 
<dd>specify the number of NFS server threads. By default, eight threads are started. However, for optimum performance several threads should be used. The actual figure depends on the number of and the work load created by the NFS clients, but a useful starting point is eight threads. Effects of modifying that number can be checked using the <b><a href="/docs/linux/man/8-nfsstat/">nfsstat</a></b>(8) program.</dd>
</dl>
<p>Note that if the NFS server is already running, then the options for specifying host, port, and protocol will be ignored. The number of processes given will be the only option considered, and the number of active <b>nfsd</b> processes will be increased or decreased to match this number. In particular <b>rpc.nfsd 0</b> will stop all threads and thus close any open connections.</p>
 <h2>CONFIGURATION FILE</h2>
<p>Many of the options that can be set on the command line can also be controlled through values set in the <b>[nfsd]</b> section of the <i>/etc/nfs.conf</i> configuration file. Values recognized include:</p>
<dl> 
<dt><b>threads</b></dt> 
<dd>The number of threads to start.</dd> 
<dt><b>host</b></dt> 
<dd>A host name, or comma separated list of host names, that <i>rpc.nfsd</i> will listen on. Use of the <b>--host</b> option replaces all host names listed here.</dd> 
<dt><b>scope</b></dt> 
<dd>Set the server scope.</dd> 
<dt><b>grace-time</b></dt> 
<dd>The grace time, for both NFSv4 and NLM, in seconds.</dd> 
<dt><b>lease-time</b></dt> 
<dd>The lease time for NFSv4, in seconds.</dd> 
<dt><b>port</b></dt> 
<dd>Set the port for TCP/UDP to bind to.</dd> 
<dt><b>rdma</b></dt> 
<dd>Enable RDMA port (with &quot;on&quot; or &quot;yes&quot; etc) on the standard port (&quot;nfsrdma&quot;, port 20049).</dd> 
<dt><b>rdma-port</b></dt> 
<dd>Set an alternate RDMA port.</dd> 
<dt><b>UDP</b></dt> 
<dd>Enable (with &quot;on&quot; or &quot;yes&quot; etc) or disable (&quot;off&quot;, &quot;no&quot;) UDP support.</dd> 
<dt><b>TCP</b></dt> 
<dd>Enable or disable TCP support.</dd> 
<dt><b>vers3</b></dt> 
 
<dt><b>vers4</b></dt> 
<dd>Enable or disable <b>all</b> NFSv4 versions. All versions are normally enabled by default.</dd> 
<dt><b>vers4.1</b></dt> 
 
<dt><b>vers4.2</b></dt> 
<dd>Setting these to &quot;off&quot; or similar will disable the selected minor versions. Setting to &quot;on&quot; will enable them. The default values are determined by the kernel, and usually minor versions default to being enabled once the implementation is sufficiently complete.  </dd>
</dl> <h2>NOTES</h2>
<p>If the program is built with TI-RPC support, it will enable any protocol and address family combinations that are marked visible in the <b>netconfig</b> database.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-nfsd/">nfsd</a></b>(7), <b>rpc.mountd</b>(8), <b><a href="/docs/linux/man/5-exports/">exports</a></b>(5), <b><a href="/docs/linux/man/8-exportfs/">exportfs</a></b>(8), <b><a href="/docs/linux/man/5-nfs-conf/">nfs.conf</a></b>(5), <b><a href="/docs/linux/man/8-rpc-rquotad/">rpc.rquotad</a></b>(8), <b><a href="/docs/linux/man/8-nfsstat/">nfsstat</a></b>(8), <b><a href="/docs/linux/man/5-netconfig/">netconfig</a>(5).</b></p> <h2>AUTHOR</h2>
<p>Olaf Kirch, Bill Hawes, H. J. Lu, G. Allan Morris III, and a host of others.</p>
