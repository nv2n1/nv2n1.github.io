---
title: "gnunet-nat-server(1)"
name: "gnunet-nat-server"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-nat-server/"
description: "gnunet-nat-server – help GNUnet setup test network setup with NAT"
---

<p><code>gnunet-nat-server</code> – help GNUnet setup test network setup with NAT</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-nat-server</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-d</code> | <code>--daemonize</code>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var>] [<code>-v</code> | <code>--version</code>] ⟨<var>PORT</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Running a gnunet-nat-server is similar to running a hostlist server: it is a special service to the community with special requirements and no benefit to those running the service.</p>
<p>This program will listen on the specified <var>PORT</var> for incoming requests to test a peer's network connectivity. Incoming requests can ask it to connect to a given IPv4 address (and port) using TCP or UDP and to send a 2-byte test message using the specified address. The program can also be asked to send a &quot;fake&quot; ICMP response message to a given IPv4 address (for autonomous NAT traversal --- see the description in the respective research paper).</p>
<p>The idea is that gnunet-nat-server will be run on some trusted hosts with unrestricted connectivity to allow GNUnet users to test their network configuration. As written, the code allows any user on the Internet to cause the gnunet-nat-server to send 2-bytes of arbitrary data to any TCP or UDP port at any address. We believe that this is generally harmless.</p>
<p>When running gnunet-nat-server, make sure to use a configuration that disables most NAT options but enables 'enable_nat_client' and sets 'internal_address' to the global IP address of your local host. Also, the gnunet-helper-nat-client should be installed locally and run with root privileges (SUID), otherwise the gnunet-nat-server will not work properly.</p>
<p>Note that gnunet-nat-server could be run via gnunet-arm but typically is not. Also, the name of the host and port that gnunet-nat-server is run on should be specified in the NATSERVER option in the [setup] section of the configuration file of hosts that are supposed to autoconfigure with this server.</p>
<p>Normal GNUnet end-users should not concern themselves with gnunet-nat-server. In fact, distributions are encouraged to consider not shipping it at all.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file <var>FILENAME</var>.</dd> 
<dt><code>-d</code> | <code>--daemonize</code></dt> 
<dd>Daemonize gnunet-nat-server (detach from terminal).</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--log=</code><var>LOGLEVEL</var></dt> 
<dd>Configure logging to use <var>LOGLEVEL</var>.</dd> 
<dt><code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var></dt> 
<dd>Configure logging to write logs to <var>FILENAME</var>.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print the GNUnet version.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet-transport(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
