---
title: "rpc.sm-notify(8)"
name: "rpc-sm-notify"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpc-sm-notify/"
description: "sm-notify – send reboot notifications to NFS peers"
---

<p>sm-notify – send reboot notifications to NFS peers</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/sbin/sm-notify [-dfn] [-m minutes] [-v
    name] [-p notify-port] [-P
    path]</code></pre><h2>DESCRIPTION</h2>
<p>File locks are not part of persistent file system state. Lock state is thus lost when a host reboots.</p>
<p>Network file systems must also detect when lock state is lost because a remote host has rebooted. After an NFS client reboots, an NFS server must release all file locks held by applications that were running on that client. After a server reboots, a client must remind the server of file locks held by applications running on that client.</p>
<p>For NFS version 2 and version 3, the <i>Network Status Monitor</i> protocol (or NSM for short) is used to notify NFS peers of reboots. On Linux, two separate user-space components constitute the NSM service:</p>
<dl> 
<dt><b>sm-notify</b></dt> 
<dd>A helper program that notifies NFS peers after the local system reboots</dd> 
<dt><b>rpc.statd</b></dt> 
<dd>A daemon that listens for reboot notifications from other hosts, and manages the list of hosts to be notified when the local system reboots</dd>
</dl>
<p>The local NFS lock manager alerts its local <b>rpc.statd</b> of each remote peer that should be monitored. When the local system reboots, the <b>sm-notify</b> command notifies the NSM service on monitored peers of the reboot. When a remote reboots, that peer notifies the local <b>rpc.statd</b>, which in turn passes the reboot notification back to the local NFS lock manager.</p> <h2>NSM OPERATION IN DETAIL</h2>
<p>The first file locking interaction between an NFS client and server causes the NFS lock managers on both peers to contact their local NSM service to store information about the opposite peer. On Linux, the local lock manager contacts <b>rpc.statd</b>.</p>
<p><b>rpc.statd</b> records information about each monitored NFS peer on persistent storage. This information describes how to contact a remote peer in case the local system reboots, how to recognize which monitored peer is reporting a reboot, and how to notify the local lock manager when a monitored peer indicates it has rebooted.</p>
<p>An NFS client sends a hostname, known as the client's <i>caller_name</i>, in each file lock request. An NFS server can use this hostname to send asynchronous GRANT calls to a client, or to notify the client it has rebooted.</p>
<p>The Linux NFS server can provide the client's <i>caller_name</i> or the client's network address to <b>rpc.statd</b>. For the purposes of the NSM protocol, this name or address is known as the monitored peer's <i>mon_name</i>. In addition, the local lock manager tells <b>rpc.statd</b> what it thinks its own hostname is. For the purposes of the NSM protocol, this hostname is known as <i>my_name</i>.</p>
<p>There is no equivalent interaction between an NFS server and a client to inform the client of the server's <i>caller_name</i>. Therefore NFS clients do not actually know what <i>mon_name</i> an NFS server might use in an SM_NOTIFY request. The Linux NFS client records the server's hostname used on the mount command to identify rebooting NFS servers.</p> <h3>Reboot notification</h3>
<p>When the local system reboots, the <b>sm-notify</b> command reads the list of monitored peers from persistent storage and sends an SM_NOTIFY request to the NSM service on each listed remote peer. It uses the <i>mon_name</i> string as the destination. To identify which host has rebooted, the <b>sm-notify</b> command normally sends <i>my_name</i> string recorded when that remote was monitored. The remote <b>rpc.statd</b> matches incoming SM_NOTIFY requests using this string, or the caller's network address, to one or more peers on its own monitor list.</p>
<p>If <b>rpc.statd</b> does not find a peer on its monitor list that matches an incoming SM_NOTIFY request, the notification is not forwarded to the local lock manager. In addition, each peer has its own <i>NSM state number</i>, a 32-bit integer that is bumped after each reboot by the <b>sm-notify</b> command. <b>rpc.statd</b> uses this number to distinguish between actual reboots and replayed notifications.</p>
<p>Part of NFS lock recovery is rediscovering which peers need to be monitored again. The <b>sm-notify</b> command clears the monitor list on persistent storage after each reboot.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Keeps <b>sm-notify</b> attached to its controlling terminal and running in the foreground so that notification progress may be monitored directly.</dd> 
<dt><b>-f</b></dt> 
<dd>Send notifications even if <b>sm-notify</b> has already run since the last system reboot.</dd> 
<dt><b>-m</b><i> retry-time</i></dt> 
<dd>Specifies the length of time, in minutes, to continue retrying notifications to unresponsive hosts. If this option is not specified, <b>sm-notify</b> attempts to send notifications for 15 minutes. Specifying a value of 0 causes <b>sm-notify</b> to continue sending notifications to unresponsive peers until it is manually killed.</dd>
<dd>Notifications are retried if sending fails, the remote does not respond, the remote's NSM service is not registered, or if there is a DNS failure which prevents the remote's <i>mon_name</i> from being resolved to an address.</dd> 
 
<dd>Hosts are not removed from the notification list until a valid reply has been received. However, the SM_NOTIFY procedure has a void result. There is no way for <b>sm-notify</b> to tell if the remote recognized the sender and has started appropriate lock recovery.</dd></dl>
<dl> 
<dt><b>-n</b></dt> 
<dd>Prevents <b>sm-notify</b> from updating the local system's NSM state number.</dd> 
<dt><b>-p</b><i> port</i></dt> 
<dd>Specifies the source port number <b>sm-notify</b> should use when sending reboot notifications. If this option is not specified, a randomly chosen ephemeral port is used.</dd>
<dd>This option can be used to traverse a firewall between client and server.</dd></dl>
<dl> 
<dt><b>-P, </b><i></i><b>--state-directory-path</b><i> pathname</i></dt> 
<dd>Specifies the pathname of the parent directory where NSM state information resides. If this option is not specified, <b>sm-notify</b> uses <i>/var/lib/nfs</i> by default.</dd>
<dd>After starting, <b>sm-notify</b> attempts to set its effective UID and GID to the owner and group of the subdirectory <b>sm</b> of this directory. After changing the effective ids, <b>sm-notify</b> only needs to access files in <b>sm</b> and <b>sm.bak</b> within the state-directory-path.</dd></dl>
<dl> 
<dt><b>-v</b><i> ipaddr </i><b>|</b><i> hostname</i></dt> 
<dd>Specifies the network address from which to send reboot notifications, and the <i>mon_name</i> argument to use when sending SM_NOTIFY requests. If this option is not specified, <b>sm-notify</b> uses a wildcard address as the transport bind address, and uses the <i>my_name</i> recorded when the remote was monitored as the <i>mon_name</i> argument when sending SM_NOTIFY requests.</dd>
<dd>The <i>ipaddr</i> form can be expressed as either an IPv4 or an IPv6 presentation address. If the <i>ipaddr</i> form is used, the <b>sm-notify</b> command converts this address to a hostname for use as the <i>mon_name</i> argument when sending SM_NOTIFY requests.</dd> 
 
<dd>This option can be useful in multi-homed configurations where the remote requires notification from a specific network address.</dd></dl> <h2>CONFIGURATION FILE</h2>
<p>Many of the options that can be set on the command line can also be controlled through values set in the <b>[sm-notify]</b> or, in one case, the <b>[statd]</b> section of the <i>/etc/nfs.conf</i> configuration file.</p>
<p>Values recognized in the <b>[sm-notify]</b> section include: <b>retry-time</b>, <b>outgoing-port</b>, and <b>outgoing-addr</b>. These have the same effect as the command line options <b>m</b>, <b>p</b>, and <b>v</b> respectively.</p>
<p>An additional value recognized in the <b>[sm-notify]</b> section is <b>lift-grace</b>. By default, <b>sm-notify</b> will lift lockd's grace period early if it has no hosts to notify. Some high availability configurations will run one <b>sm-notify</b> per floating IP address. In these configurations, lifting the grace period early may prevent clients from reclaiming locks. Setting <b>lift-grace</b> to <b>n</b> will prevent <b>sm-notify</b> from ending the grace period early. <b>lift-grace</b> has no corresponding command line option.</p>
<p>The value recognized in the <b>[statd]</b> section is <b>state-directory-path</b>.</p>
 <h2>SECURITY</h2>
<p>The <b>sm-notify</b> command is, generally, started as root to acquire privileges needed to access the state information database. It drops root privileges as soon as it starts up to reduce the risk of a privilege escalation attack.</p>
<p>During normal operation, the effective user ID it chooses is the owner of the state directory. This allows it to continue to access files in that directory after it has dropped its root privileges. To control which user ID <b>rpc.statd</b> chooses, simply use <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1) to set the owner of the state directory.</p>
<p>The <b>sm-notify</b> command can also be started by the user ID that owns the state directory. That is useful for the situation when it is called from an rpc-stat ha-callout program that is already running as the non-privileged user. The non-root user will not have the capabilities to drop the root privileges as described above.</p> <h2>ADDITIONAL NOTES</h2>
<p>Lock recovery after a reboot is critical to maintaining data integrity and preventing unnecessary application hangs.</p>
<p>To help <b>rpc.statd</b> match SM_NOTIFY requests to NLM requests, a number of best practices should be observed, including:</p>
<dl> 
 
<dd>The UTS nodename of your systems should match the DNS names that NFS peers use to contact them</dd> 
 
<dd>The UTS nodenames of your systems should always be fully qualified domain names</dd> 
 
<dd>The forward and reverse DNS mapping of the UTS nodenames should be consistent</dd> 
 
<dd>The hostname the client uses to mount the server should match the server's <i>mon_name</i> in SM_NOTIFY requests it sends</dd>
</dl>
<p>Unmounting an NFS file system does not necessarily stop either the NFS client or server from monitoring each other. Both may continue monitoring each other for a time in case subsequent NFS traffic between the two results in fresh mounts and additional file locking.</p>
<p>On Linux, if the <b>lockd</b> kernel module is unloaded during normal operation, all remote NFS peers are unmonitored. This can happen on an NFS client, for example, if an automounter removes all NFS mount points due to inactivity.</p> <h3>IPv6 and TI-RPC support</h3>
<p>TI-RPC is a pre-requisite for supporting NFS on IPv6. If TI-RPC support is built into the <b>sm-notify</b> command ,it will choose an appropriate IPv4 or IPv6 transport based on the network address returned by DNS for each remote peer. It should be fully compatible with remote systems that do not support TI-RPC or IPv6.</p>
<p>Currently, the <b>sm-notify</b> command supports sending notification only via datagram transport protocols.</p> <h2>FILES</h2>
<dl> 
<dt><i>/var/lib/nfs/sm</i></dt> 
<dd>directory containing monitor list</dd> 
<dt><i>/var/lib/nfs/sm.bak</i></dt> 
<dd>directory containing notify list</dd> 
<dt><i>/var/lib/nfs/state</i></dt> 
<dd>NSM state number for this host</dd> 
<dt><i>/proc/sys/fs/nfs/nsm_local_state</i></dt> 
<dd>kernel's copy of the NSM state number</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rpc.statd</b>(8), <b><a href="/docs/linux/man/5-nfs/">nfs</a></b>(5), <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2), <b><a href="/docs/linux/man/7-hostname/">hostname</a></b>(7)</p>
<p>RFC 1094 - &quot;NFS: Network File System Protocol Specification&quot; <br/> RFC 1813 - &quot;NFS Version 3 Protocol Specification&quot; <br/> OpenGroup Protocols for Interworking: XNFS, Version 3W - Chapter 11</p> <h2>AUTHORS</h2>
<p>Olaf Kirch &lt;okir@suse.de&gt; <br/> Chuck Lever &lt;chuck.lever@oracle.com&gt;</p>
