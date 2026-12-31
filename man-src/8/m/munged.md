---
title: "munged(8)"
name: "munged"
section: "8"
letter: "m"
url: "/docs/linux/man/8-munged/"
description: "munged – MUNGE daemon"
---

<p>munged – MUNGE daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>munged [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>munged</b> daemon is responsible for authenticating local MUNGE clients and servicing their credential encode &amp; decode requests.</p>
<p>All <b>munged</b> daemons within a security realm share a common key. All hosts within this realm are expected to have common users/UIDs and groups/GIDs. The key is used to cryptographically protect the credentials; it is created with the <b>mungekey</b> command.</p>
<p>When a credential is created, <b>munged</b> embeds metadata within it including the effective UID and GID of the requesting client (as determined by <b>munged</b>) and the current time (as determined by the local clock). It then compresses the data, computes a message authentication code, encrypts the data, and base64-encodes the result before returning the credential to the client.</p>
<p>When a credential is validated, <b>munged</b> first checks the message authentication code to ensure the credential has not been subsequently altered. Next, it checks the embedded UID/GID restrictions to determine whether the requesting client is allowed to decode it. Then, it checks the embedded encode time against the current time; if this difference exceeds the embedded time-to-live, the credential has expired. Finally, it checks whether this credential has been previously decoded on this host; if so, the credential has been replayed. If all checks pass, the credential metadata and payload are returned to the client.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a summary of the command-line options.</dd> 
<dt><b>-L, --license</b></dt> 
<dd>Display license information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Force the daemon to run if at all possible. This overrides warnings for an existing local domain socket, a lack of entropy for the PRNG, and insecure file/directory permissions. Use with caution as overriding these warnings can affect security.</dd> 
<dt><b>-F, --foreground</b></dt> 
<dd>Run the daemon in the foreground.</dd> 
<dt><b>-M, --mlockall</b></dt> 
<dd>Lock all current and future pages in the virtual memory address space. Access to locked pages will never be delayed by a page fault. This can improve performance and help the daemon remain responsive when the system is under heavy memory pressure. This typically requires root privileges or the CAP_IPC_LOCK capability.</dd> 
<dt><b>-s, --stop</b></dt> 
<dd>Stop the daemon bound to the socket and wait for it to shut down. Use with the <b>--socket</b> option to target a daemon bound to a non-default socket location. This option exits with a zero status if the specified daemon was successfully stopped, or a non-zero status otherwise.</dd> 
<dt><b>-S, --socket </b><i>path</i></dt> 
<dd>Specify the local domain socket for communicating with clients.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>--auth-server-dir </b><i>directory</i></dt> 
<dd>Specify an alternate directory in which the daemon will create the pipe used to authenticate clients. The recommended permissions for this directory are 0711. This option is only valid on platforms where client authentication is performed via a file-descriptor passing mechanism.</dd> 
<dt><b>--auth-client-dir </b><i>directory</i></dt> 
<dd>Specify an alternate directory in which clients will create the file used to authenticate themselves to the daemon. The recommended permissions for this directory are 1733. This option is only valid on platforms where client authentication is performed via a file-descriptor passing mechanism.</dd> 
<dt><b>--benchmark</b></dt> 
<dd>Disable recurring timers in order to reduce some noise while benchmarking. This affects the PRNG entropy pool, supplementary group mapping, and credential replay hash. Do not enable this option when running in production.</dd> 
<dt><b>--group-check-mtime </b><i>boolean</i></dt> 
<dd>Specify whether the modification time of <i>/etc/group</i> should be checked before updating the supplementary group membership mapping. If this value is non-zero, the check will be enabled and the mapping will not be updated unless the file has been modified since the last update.</dd> 
<dt><b>--group-update-time </b><i>seconds</i></dt> 
<dd>Specify the number of seconds between updates to the supplementary group membership mapping; this mapping is used when restricting credentials by GID. A value of 0 causes it to be computed initially but never updated (unless triggered by a <b>SIGHUP</b>). A value of -1 causes it to be disabled.</dd> 
<dt><b>--key-file </b><i>path</i></dt> 
<dd>Specify an alternate pathname to the key file.</dd> 
<dt><b>--listen-backlog </b><i>integer</i></dt> 
<dd>Specify the socket's listen backlog limit; note that the kernel may impose a lower limit. A value of 0 uses the software default. A value of -1 specifies <b>SOMAXCONN</b>, the maximum listen backlog queue length defined in <i>&lt;sys/socket.h&gt;</i>.</dd> 
<dt><b>--log-file </b><i>path</i></dt> 
<dd>Specify an alternate pathname to the log file.</dd> 
<dt><b>--max-ttl </b><i>integer</i></dt> 
<dd>Specify the maximum allowable time-to-live value (in seconds) for a credential. This setting has an upper-bound imposed by the hard-coded MUNGE_MAXIMUM_TTL value. Reducing it will limit the maximum growth of the credential replay cache. This is viable if clocks within the MUNGE realm can be kept in sync with minimal skew.</dd> 
<dt><b>--num-threads </b><i>integer</i></dt> 
<dd>Specify the number of threads to spawn for processing credential requests.</dd> 
<dt><b>--origin </b><i>address</i></dt> 
<dd>Specify the origin address that will be encoded into credential metadata. This can be a hostname or IPv4 address; it can also be the name of a local network interface, in which case the first IPv4 address found assigned to that interface will be used. The default value is the IPv4 address of the hostname returned by <b>gethostname()</b>. Failure to lookup the address will result in an error; if overridden, the origin will be set to the null address.</dd> 
<dt><b>--pid-file </b><i>path</i></dt> 
<dd>Specify an alternate pathname for storing the Process ID of the daemon.</dd> 
<dt><b>--seed-file </b><i>path</i></dt> 
<dd>Specify an alternate pathname to the PRNG seed file.</dd> 
<dt><b>--syslog</b></dt> 
<dd>Redirect log messages to syslog when the daemon is running in the background.</dd> 
<dt><b>--trusted-group </b><i>group</i></dt> 
<dd>Specify the group name or GID of the &quot;trusted group&quot;. This is used for permission checks on a directory hierarchy. Directories with group write permissions are allowed if they are owned by the trusted group (or the sticky bit is set).  </dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Immediately update the supplementary group membership mapping instead of waiting for the next scheduled update; this mapping is used when restricting credentials by GID.</dd> 
<dt><b>SIGTERM</b></dt> 
<dd>Terminate the daemon.   </dd>
</dl> <h2>NOTES</h2>
<p>All clocks within a security realm must be kept in sync within the credential time-to-live setting.</p>
<p>While <b>munged</b> prevents a given credential from being decoded on a particular host more than once, nothing prevents a credential from being decoded on multiple hosts within the security realm before it expires.</p>
 <h2>AUTHOR</h2>
<p>Chris Dunlap &lt;cdunlap@llnl.gov&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2024 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2002-2007 The Regents of the University of California.</p>
<p>MUNGE is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Additionally for the MUNGE library (libmunge), you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-munge/">munge</a></b>(1), <b><a href="/docs/linux/man/1-remunge/">remunge</a></b>(1), <b><a href="/docs/linux/man/1-unmunge/">unmunge</a></b>(1), <b><a href="/docs/linux/man/3-munge/">munge</a></b>(3), <b><a href="/docs/linux/man/3-munge_ctx/">munge_ctx</a></b>(3), <b><a href="/docs/linux/man/3-munge_enum/">munge_enum</a></b>(3), <b><a href="/docs/linux/man/7-munge/">munge</a></b>(7), <b>mungekey</b>(8).</p>
<p><b>https://github.com/dun/munge</b></p>
