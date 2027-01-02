---
title: "tcpspy(8)"
name: "tcpspy"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpspy/"
description: "tcpspy – TCP/IP Connection Monitor"
---

<p>tcpspy – TCP/IP Connection Monitor</p> <h2>SYNOPSIS</h2>
<pre><code>tcpspy [-dp] [-e rule]... [-f rulefile]... [-F facility] [-I interval] [-U user] [-G group]</code></pre><h2>DESCRIPTION</h2>
<p><i>tcpspy</i> logs information about selected incoming and outgoing TCP/IP connections to syslog. The following information is logged: username, local address and port, remote address, port, and optionally the filename of the executable.</p> <h3>Options</h3>
<dl> 
<dt><b>-e</b><i> 'rule'</i></dt> 
<dd>Log only connections matching the specified rule. Rule syntax is outlined below. If this option is specified more than once, connections matching any of the specified rules are logged. You should quote the rule, as shown above.</dd> 
<dt><b>-f</b><i> rulefile</i></dt> 
<dd>Read rules from <i>rulefile</i>. Each rule is on a new line. The `#' character may be used to add comments; everything from this character to the end of the line is ignored. <p>The <b>-e</b> and <b>-f</b> options may be used together.</p> </dd> 
<dt><b>-F</b><i> facility</i></dt> 
<dd>Log to syslog facility <i>facility</i> instead of the compile-time default setting. See the <b>syslog.conf</b>(5) manual page for a list of facilities.</dd> 
<dt><b>-I</b><i> interval</i></dt> 
<dd>Update the internal state every <i>interval</i> milliseconds, instead of the default of 1000 ms. Connections that last less than <i>interval</i> milliseconds may be missed, so you should experiment to find a value small enough that it catches most connections, but not so small that it causes tcpspy to use too much CPU time.</dd> 
<dt><b>-U</b><i> user</i></dt> 
<dd>Switch to the specified user after startup. <i>user</i> may be a numeric user id or a user name from the system password file.</dd> 
<dt><b>-G</b><i> group</i></dt> 
<dd>Switch to the specified group after startup. <i>group</i> may be a numeric group id or a group name from the system group file. If a username to switch to with the <b>-U</b> option is specified but <b>-G</b> is omitted, tcpspy will switch to that specified user's primary group.</dd> 
<dt><b>-d</b></dt> 
<dd>Debugging mode; if this option is specified, tcpspy will not detach from the console after initialisation, and will log connections to standard output instead of syslog.</dd> 
<dt><b>-p</b></dt> 
<dd>Log the filename of the executable that created/accepted the connection. You may require superuser privileges to obtain this information for processes you do not own (this is a kernel limitation). <p>This option can greatly increase the amount of CPU time required to process each connection/disconnection.</p>  </dd>
</dl> <h3>Rule Syntax</h3>
<p>A rule may be specified with the <b>-e</b> option to log information about connections matching this rule, overriding the default of logging all connections.</p>
<p>The following comparison operations are defined:</p>
<dl> 
<dt><b>user</b><i> uid</i></dt> 
<dd>True if the local user initiating or accepting the connection has the <b>effective</b> user id <i>uid</i>.</dd> 
<dt><b>user</b><i> &quot;username&quot;</i></dt> 
<dd>Same as above, but using a username instead of a user id.</dd> 
<dt><b>ip</b></dt> 
<dd>True if the connection is IPv4.</dd> 
<dt><b>ip6</b></dt> 
<dd>True if the connection is IPv6.</dd> 
<dt><b>lport</b><i> port</i></dt> 
<dd>True if the local end of the connection has port number <i>port</i>.</dd> 
<dt><b>lport</b><i> [low] - [high]</i></dt> 
<dd>True if the local end of the connection has a port number greater than or equal to <i>low</i> and less than or equal to <i>high</i>. If the form <i>low-</i> is used, high is assumed to be 65535. If the form <i>-high</i> is used, low is assumed to be 0. It is an error to omit both <i>low</i> and <i>high</i>.</dd> 
<dt><b>lport</b><i> &quot;service&quot;</i></dt> 
<dd>Same as above, but using a service name from <i>/etc/services</i> instead of a port number.</dd> 
<dt><b>rport</b></dt> 
<dd>Same as <b>lport</b> but compares the port number of the remote end of the connection.</dd> 
<dt><b>laddr</b><i> n.n.n.n[/m.m.m.m]</i></dt> 
 
<dt><b>laddr</b><i> n.n.n.n/m</i></dt> 
 
<dt><b>laddr</b><i> ip6-addr[/m]</i></dt> 
<dd>Interpreted as a &quot;net/mask&quot; expression; true if &quot;net&quot; is equal to the bitwise AND of the local address of the connection and &quot;mask&quot;. If no mask is specified, a default mask with all bits set (255.255.255.255) is used. The CIDR type netmask is also possible. With IPv6 only a prefix length netmask is allowed, and the length defaults to 128. Depending on the address family, these rules contain an implicit match condition &quot;ip&quot; or &quot;ip6&quot;, respectively.</dd> 
<dt><b>raddr</b></dt> 
<dd>Same as <b>laddr</b> but compares the remote address.</dd> 
<dt><b>exe</b><i> &quot;pattern&quot;</i></dt> 
<dd>True if the full filename (including directory) of the executable that created/accepted the connection matches <i>pattern</i>, a <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)-style wildcard pattern. <p>The pattern &quot;&quot; (an empty string) matches connections created/accepted by processes whose executable filename is unknown.</p> <p>If the <b>-p</b> option is not specified, a warning message will be printed, and the result of this comparison will always be true.</p> </dd>
</dl>
<p>Expressions (including the comparisons listed above) may be joined together with the following logical operations:</p>
<dl> 
<dt><i>expr1</i><b> or </b><i>expr2</i></dt> 
<dd>True if either of <i>expr1</i> or <i>expr2</i> are true (logical OR).</dd> 
<dt><i>expr1</i><b> and </b><i>expr2</i></dt> 
<dd>True if both <i>expr1</i> and <i>expr2</i> are true (logical AND).</dd> 
<dt><b>not</b><i> expr</i></dt> 
<dd>True if <i>expr</i> is false (logical NOT).</dd>
</dl>
<p>Rules are evaluated from left to right. Whitespace (space, tab and newline) characters are ignored between &quot;words&quot;. Rules consisting of only whitespace match no connections, but do not cause an error. Parentheses, '(' and ')' may be placed around expressions to affect the order of evaluation.</p>
<p>The Examples section contains some sample rules which further demonstrate how they are constructed.</p>
 <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>The daemon was successfully started</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred  </dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><i>TERM</i></dt> 
<dd>Shut down at most <i>interval</i> milliseconds from now.</dd> 
<dt><i>INT</i></dt> 
<dd>(Debugging mode only) Handled identically to <i>TERM</i>.</dd>
</dl>
<p>All other signals retain their default behaviour, which is documented in <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>tcpspy -e 'user &quot;joe&quot; and rport &quot;ssh&quot;'</dt> 
<dd>Log connections made by user &quot;joe&quot; for the service &quot;ssh&quot;.</dd> 
<dt>tcpspy -e 'not raddr 10.0.0.0/255.0.0.0 and rport 25 and (user &quot;bob&quot; or user &quot;joe&quot;)'</dt> 
<dd>Log connections made by users &quot;bob&quot; and &quot;joe&quot; to remote port 25 on machines not on a fictional &quot;intranet&quot;.</dd> 
<dt>tcpspy -e 'exe &quot;/usr/bin/irc&quot;'</dt> 
<dd>Log connections made by /usr/bin/irc (probably ircII).  </dd>
</dl> <h2>BUGS</h2>
<p>Empty rule files cause <b>tcpspy</b> to log no connections instead of all connections.</p>
 <h2>AUTHOR</h2>
<p>Tim J. Robbins &lt;tim@robbins.dropbear.id.au&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-glob/">glob</a></b>(7), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/5-services/">services</a></b>(5), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>syslog.conf</b>(5), <b>tcpspy.rules</b>(5)</p>
