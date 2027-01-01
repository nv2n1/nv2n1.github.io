---

title: "remctl(1)"
name: "remctl"
section: "1"
letter: "r"
url: "/docs/linux/man/1-remctl/"
description: "remctl – Remote execution tool"
---

<p>remctl – Remote execution tool</p> <h2>SYNOPSIS</h2>
<pre><code>remctl [-dhv] [-b source-ip] [-p port] [-s service]
[-t timeout] host command [subcommand [parameters ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl</b> is a program that allows a user to execute commands remotely on a server that is running the remctld daemon. <b>remctl</b> does not interpret the commands given to it. It passes them to the server and displays the return message. The commands must be defined on the server-side before a <b>remctl</b> client can execute them, and the user running <b>remctl</b> must be authorized to execute the particular command on the server.</p>
<p>Access to remote commands is authenticated via Kerberos GSS-API, so a user must have a ticket granting ticket to use <b>remctl</b>. All transmissions to and from the remctld server are encrypted using GSS-API's security layer.</p>
<p><i>host</i> is the hostname of the target server. <i>command</i> and <i>subcommand</i> together specify the command to run and correspond to the command names in the configuration file on the server. <i>parameters</i> are any additional command-line parameters to pass to the remote command.</p> <h2>OPTIONS</h2>
<p>The start of each option description is annotated with the version of <b>remctl</b> in which that option was added with its current meaning.</p>
<dl> 
<dt><b>-b</b> <i>source-ip</i></dt> 
<dd>[3.0] When connecting to the remote remctl server, use <i>source-ip</i> as the source IP address. This can be useful on multihomed systems where the remctl connections need to be made over a particular network. <i>source-ip</i> must be an IP address, not a hostname, and can be either an IPv4 or IPv6 address (assuming IPv6 is supported).</dd> 
<dt><b>-d</b></dt> 
<dd>[1.10] Turn on extra debugging output of the client-server interaction.</dd> 
<dt><b>-h</b></dt> 
<dd>[1.10] Show a brief usage message and then exit.</dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>[1.0] Connect to the server on <i>port</i>. If this option isn't given, the client first tries the registered remctl port (4373) and then falls back on the legacy port (4444) if that fails.</dd> 
<dt><b>-s</b> <i>service</i></dt> 
<dd>[1.0] Authenticate to the server with a service ticket for <i>service</i> rather than the default server identity of host/<i>hostname</i>. This may be necessary with, for instance, a server where <b>remctld</b> is not running as root.</dd> 
<dt><b>-t</b> <i>timeout</i></dt> 
<dd>[3.16] Set the timeout for all network operations to <i>timeout</i> (in seconds). <p>This is a timeout on network activity, not on a complete operation; for example, a timeout of ten seconds just requires that the server send some data at least every ten seconds. If the server sends only tiny amounts of data at a time, the complete operation could take much longer without triggering the timeout.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>[1.10] Print the version of <b>remctl</b> and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>remctl</b> will exit with the exit status returned by the remote command. If some network or authentication error occurred and <b>remctl</b> was unable to run the remote command or retrieve its exit status, or if <b>remctl</b> was called with invalid arguments, <b>remctl</b> will exit with status 1.</p> <h2>EXAMPLES</h2>
<p>Release an AFS volume called ls.tripwire:</p>

<pre>    remctl lsdb afs release ls.tripwire
</pre> <h2>COMPATIBILITY</h2>
<p>The default port was changed to the IANA-registered port of 4373 in version 2.11.</p>
<p>Support for IPv6 was added in version 2.4.</p> <h2>CAVEATS</h2>
<p>If no principal is specified with <b>-s</b>, <b>remctl</b> canonicalizes the server host name using DNS before connecting. This ensures that the network connection and the GSS-API authentication use the same server name even if some common DNS-based load-balancing schemes are in use. To disable this canonicalization, specify the server principal using <b>-s</b>.</p>
<p>The default behavior, when the port is not specified, of trying 4373 and falling back to 4444 will be removed in a future version of <b>remctl</b> in favor of using the &quot;remctl&quot; service in <i>/etc/services</i> if set and then falling back on only 4373. 4444 was the poorly-chosen original remctl port and should be phased out.</p>
<p>When using Heimdal with triple-DES keys and talking to old servers that only speak version one of the remctl protocol, <b>remctl</b> may have problems with MIC verification. This doesn't affect new clients and servers since the version two protocol doesn't use MICs. If you are using Heimdal and run into MIC verification problems, see the COMPATIBILITY section of <b><a href="/docs/linux/man/3-gssapi/">gssapi</a></b>(3).</p> <h2>NOTES</h2>
<p>The remctl port number, 4373, was derived by tracing the diagonals of a QWERTY keyboard up from the letters &quot;remc&quot; to the number row.</p> <h2>AUTHOR</h2>
<p><b>remctl</b> was originally written by Anton Ushakov. Updates and current maintenance are done by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2018 Russ Allbery &lt;eagle@eyrie.org&gt;</p>
<p>Copyright 2002-2011, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1), <b><a href="/docs/linux/man/8-remctld/">remctld</a></b>(8)</p>
<p>The current version of this program is available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
