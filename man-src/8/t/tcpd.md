---
title: "tcpd(8)"
name: "tcpd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpd/"
description: "tcpd – access control facility for internet services"
---

<p>tcpd – access control facility for internet services</p> <h2>DESCRIPTION</h2>
<p>The <i>tcpd</i> program can be set up to monitor incoming requests for <i>telnet</i>, <i>finger</i>, <i>ftp</i>, <i>exec</i>, <i>rsh</i>, <i>rlogin</i>, <i>tftp</i>, <i>talk</i>, <i>comsat</i> and other services that have a one-to-one mapping onto executable files.</p>
<p>The program supports both 4.3BSD-style sockets and System V.4-style TLI. Functionality may be limited when the protocol underneath TLI is not an internet protocol.</p>
<p>There are two possible modes of operation: execution of <i>tcpd</i> before a service started by <i>inetd</i>, or linking a daemon with the <i>libwrap</i> shared library as documented in the <i><a href="/docs/linux/man/3-hosts_access/">hosts_access</a></i>(3) manual page. Operation when started by <i>inetd</i> is as follows: whenever a request for service arrives, the <i>inetd</i> daemon is tricked into running the <i>tcpd</i> program instead of the desired server. <i>tcpd</i> logs the request and does some additional checks. When all is well, <i>tcpd</i> runs the appropriate server program and goes away.</p>
<p>Optional features are: pattern-based access control, client username lookups with the RFC 931 etc. protocol, protection against hosts that pretend to have someone elses host name, and protection against hosts that pretend to have someone elses network address.</p> <h2>LOGGING</h2>
<p>Connections that are monitored by <i>tcpd</i> are reported through the <i><a href="/docs/linux/man/3-syslog/">syslog</a></i>(3) facility. Each record contains a time stamp, the client host name and the name of the requested service. The information can be useful to detect unwanted activities, especially when logfile information from several hosts is merged.</p>
<p>In order to find out where your logs are going, examine the syslog configuration file, usually /etc/syslog.conf.</p> <h2>ACCESS CONTROL</h2>
<p>Optionally, <i>tcpd</i> supports a simple form of access control that is based on pattern matching. The access-control software provides hooks for the execution of shell commands when a pattern fires. For details, see the <i><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></i>(5) manual page.</p> <h2>HOST NAME VERIFICATION</h2>
<p>The authentication scheme of some protocols (<i>rlogin, rsh</i>) relies on host names. Some implementations believe the host name that they get from any random name server; other implementations are more careful but use a flawed algorithm.</p>
<p><i>tcpd</i> verifies the client host name that is returned by the address-&gt;name DNS server by looking at the host name and address that are returned by the name-&gt;address DNS server. If any discrepancy is detected, <i>tcpd</i> concludes that it is dealing with a host that pretends to have someone elses host name.</p>
<p>If the sources are compiled with -DPARANOID, <i>tcpd</i> will drop the connection in case of a host name/address mismatch. Otherwise, the hostname can be matched with the <i>PARANOID</i> wildcard, after which suitable action can be taken.</p> <h2>HOST ADDRESS SPOOFING</h2>
<p>Optionally, <i>tcpd</i> disables source-routing socket options on every connection that it deals with. This will take care of most attacks from hosts that pretend to have an address that belongs to someone elses network. UDP services do not benefit from this protection. This feature must be turned on at compile time.</p> <h2>RFC 931</h2>
<p>When RFC 931 etc. lookups are enabled (compile-time option) <i>tcpd</i> will attempt to establish the name of the client user. This will succeed only if the client host runs an RFC 931-compliant daemon. Client user name lookups will not work for datagram-oriented connections, and may cause noticeable delays in the case of connections from PCs.</p> <h2>EXAMPLES</h2>
<p>The details of using <i>tcpd</i> depend on pathname information that was compiled into the program.</p> <h2>EXAMPLE 1</h2>
<p>This example applies when <i>tcpd</i> expects that the original network daemons will be moved to an &quot;other&quot; place.</p>
<p>In order to monitor access to the <i>finger</i> service, move the original finger daemon to the &quot;other&quot; place and install tcpd in the place of the original finger daemon. No changes are required to configuration files.</p>
<pre># mkdir /other/place
# mv /usr/sbin/in.fingerd /other/place
# cp tcpd /usr/sbin/in.fingerd</pre>
<p>The example assumes that the network daemons live in /usr/sbin. On some systems, network daemons live in /usr/sbin or in /usr/libexec, or have no `in.´ prefix to their name.</p> <h2>EXAMPLE 2</h2>
<p>This example applies when <i>tcpd</i> expects that the network daemons are left in their original place.</p>
<p>In order to monitor access to the <i>finger</i> service, perform the following edits on the <i>inetd</i> configuration file (usually <i>/etc/inetd.conf</i>):</p>
<pre>finger  stream  tcp  nowait  nobody  /usr/sbin/in.fingerd  in.fingerd

becomes:

finger  stream  tcp  nowait  nobody  /usr/sbin/tcpd     in.fingerd

</pre>
<p>The example assumes that the network daemons live in /usr/sbin. On some systems, network daemons live in /usr/sbin or in /usr/libexec, the daemons have no `in.´ prefix to their name, or there is no userid field in the inetd configuration file.</p>
<p>Similar changes will be needed for the other services that are to be covered by <i>tcpd</i>. Send a `kill -HUP´ to the <i>inetd</i>(8) process to make the changes effective.</p> <h2>EXAMPLE 3</h2>
<p>In the case of daemons that do not live in a common directory (&quot;secret&quot; or otherwise), edit the <i>inetd</i> configuration file so that it specifies an absolute path name for the process name field. For example:</p>
<pre>    ntalk  dgram  udp  wait  root  /usr/sbin/tcpd  /usr/local/lib/ntalkd

</pre>
<p>Only the last component (ntalkd) of the pathname will be used for access control and logging.</p> <h2>BUGS</h2>
<p>Some UDP (and RPC) daemons linger around for a while after they have finished their work, in case another request comes in. In the inetd configuration file these services are registered with the <i>wait</i> option. Only the request that started such a daemon will be logged.</p>
<p>The program does not work with RPC services over TCP. These services are registered as <i>rpc/tcp</i> in the inetd configuration file. The only non-trivial service that is affected by this limitation is <i>rexd</i>, which is used by the <i>on(1)</i> command. This is no great loss. On most systems, <i>rexd</i> is less secure than a wildcard in /etc/hosts.equiv.</p>
<p>RPC broadcast requests (for example: <i>rwall, rup, rusers</i>) always appear to come from the responding host. What happens is that the client broadcasts the request to all <i>portmap</i> daemons on its network; each <i>portmap</i> daemon forwards the request to a local daemon. As far as the <i>rwall</i> etc. daemons know, the request comes from the local host.</p> <h2>FILES</h2>
<p>The default locations of the host access control tables are:</p>
<p>/etc/hosts.allow <br/> /etc/hosts.deny</p> <h2>SEE ALSO</h2>
<pre>hosts_access(3), functions provided by the libwrap library.
hosts_access(5), format of the tcpd access control tables.
syslog.conf(5), format of the syslogd control file.
inetd.conf(5), format of the inetd control file.</pre> <h2>AUTHORS</h2>
<pre>Wietse Venema (wietse@wzv.win.tue.nl),
Department of Mathematics and Computing Science,
Eindhoven University of Technology
Den Dolech 2, P.O. Box 513, 
5600 MB Eindhoven, The Netherlands
</pre>
