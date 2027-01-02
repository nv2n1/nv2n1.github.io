---
title: "tcpspy.rules(5)"
name: "tcpspy-rules"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tcpspy-rules/"
description: "tcpspy.rules – configuration file for tcpspy"
---

<p>tcpspy.rules – configuration file for tcpspy</p> <h2>DESCRIPTION</h2>
<p>This file, by default <i>/etc/tcpspy.rules</i>, is read by the <i>/etc/init.d/tcpspy</i> script at init time in order to configure tcpspy (see tcpspy(8)) logger filtering rules.</p>
<p>It might look like:</p>
<dl> 
 
<dd> <pre># /etc/tcpspt.rules example
user &quot;joedoe&quot; and rport 22 and raddr 192.168.1.10
user 1003
lport 22 or lport 21
(lport 23 and user &quot;joedoe&quot;) or raddr 192.168.1.20</pre> </dd>
</dl>
<p>This rules file specifies that tcpspy logs tcp connections according to 4 rules (line 1 to line 4 - one per each line) using the boolean logic (see below) to evaluate each rule.</p>
<p>This particular example logs connections:</p>
<dl> 
<dt>line 1 - for user &quot;joedoe&quot; connecting to 192.168.1.10:22 (remote)</dt> 
 
<dt>line 2 - for user whose UID is 1003</dt> 
 
<dt>line 3 - to *:22 or *:21 (both locally)</dt> 
 
<dt>line 4 - for user &quot;joedoe&quot; to *:23 (local) or to 192.168.1.20 (remote)</dt> 

</dl>
<p>Everything from an &quot;#&quot; signal and the end of the line will not be evaluated.</p> <h3>Rule Syntax - just extracted from tcpspy(8)</h3>
<p>A rule may be specified with the following comparison operators:</p>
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
<dd>True if the full filename (including directory) of the executable that created/accepted the connection matches <i>pattern</i>, a <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)-style wildcard pattern.</dd>
<dd>The pattern &quot;&quot; (an empty string) matches connections created/accepted by processes whose executable filename is unknown.</dd> 
 
<dd>If the <b>-p</b> option is not specified, a warning message will be printed, and the result of this comparison will always be true.</dd></dl>
<p>Expressions (including the comparisons listed above) may be joined together with the following logical operations:</p>
<dl> 
<dt><i>expr1</i><b> or </b><i>expr2</i></dt> 
<dd>True if either of <i>expr1</i> or <i>expr2</i> are true (logical OR).</dd> 
<dt><i>expr1</i><b> and </b><i>expr2</i></dt> 
<dd>True if both <i>expr1</i> and <i>expr2</i> are true (logical AND).</dd> 
<dt><b>not</b><i> expr</i></dt> 
<dd>True if <i>expr</i> is false (logical NOT).</dd>
</dl>
<p>Rules are evaluated from left to right. Whitespace (space, tab and newline) characters are ignored between &quot;words&quot;. Rules consisting of only whitespace match no connections, but do not cause an error. Parentheses, '(' and ')' may be placed around expressions to affect the order of evaluation.</p> <h3>Examples</h3>
<dl> 
<dt>These are some sample rules which further demonstrate how they are constructed:</dt> 
 
<dt>user &quot;joe&quot; and rport &quot;ssh&quot;</dt> 
<dd>  Log connections made by user &quot;joe&quot; for the service &quot;ssh&quot;.  </dd> 
<dt>not raddr 10.0.0.0/255.0.0.0 and rport 25 and (user &quot;bob&quot; or user &quot;joe&quot;)</dt> 
<dd>  Log connections made by users &quot;bob&quot; and &quot;joe&quot; to remote port 25 on machines not on a fictional &quot;intranet&quot;.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Tim J. Robbins (tcpspy), Pablo Lorenzzoni (this manpage) and Mats Erik Andersson (changes for IPv6)</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-glob/">glob</a></b>(7), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/5-services/">services</a></b>(5), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>tcpspy</b>(8)</p>
