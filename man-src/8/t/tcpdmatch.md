---
title: "tcpdmatch(8)"
name: "tcpdmatch"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tcpdmatch/"
description: "tcpdmatch – tcp wrapper oracle"
---

<p>tcpdmatch – tcp wrapper oracle</p> <h2>SYNOPSIS</h2>
<p>tcpdmatch [-d] [-i inet_conf] daemon client</p><p>tcpdmatch [-d] [-i inet_conf] daemon[@server] [user@]client</p><h2>DESCRIPTION</h2>
<p><i>tcpdmatch</i> predicts how the tcp wrapper would handle a specific request for service. Examples are given below.</p>
<p>The program examines the <i>tcpd</i> access control tables (default <i>/etc/hosts.allow</i> and <i>/etc/hosts.deny</i>) and prints its conclusion. For maximal accuracy, it extracts additional information from your <i>inetd</i> network configuration file.</p>
<p>When <i>tcpdmatch</i> finds a match in the access control tables, it identifies the matched rule. In addition, it displays the optional shell commands or options in a pretty-printed format; this makes it easier for you to spot any discrepancies between what you want and what the program understands.</p> <h2>ARGUMENTS</h2>
<p>The following two arguments are always required:</p>
<dl> 
<dt>daemon</dt> 
<dd>A daemon process name. Typically, the last component of a daemon executable pathname.</dd> 
<dt>client</dt> 
<dd>A host name or network address, or one of the `unknown´ or `paranoid´ wildcard patterns. <p>When a client host name is specified, <i>tcpdmatch</i> gives a prediction for each address listed for that client.</p> <p>When a client address is specified, <i>tcpdmatch</i> predicts what <i>tcpd</i> would do when client name lookup fails.</p> </dd>
</dl>
<p>Optional information specified with the <i>daemon@server</i> form:</p>
<dl> 
<dt>server</dt> 
<dd>A host name or network address, or one of the `unknown´ or `paranoid´ wildcard patterns. The default server name is `unknown´.</dd>
</dl>
<p>Optional information specified with the <i>user@client</i> form:</p>
<dl> 
<dt>user</dt> 
<dd>A client user identifier. Typically, a login name or a numeric userid. The default user name is `unknown´.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Examine <i>hosts.allow</i> and <i>hosts.deny</i> files in the current directory instead of the default ones.</dd> 
<dt>-i inet_conf</dt> 
<dd>Specify this option when <i>tcpdmatch</i> is unable to find your <i>inetd.conf</i> network configuration file, or when you suspect that the program uses the wrong one.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To predict how <i>tcpd</i> would handle a telnet request from the local system:</p>
<p>tcpdmatch in.telnetd localhost</p>
<p>The same request, pretending that hostname lookup failed:</p>
<p>tcpdmatch in.telnetd 127.0.0.1</p>
<p>To predict what tcpd would do when the client name does not match the client address:</p>
<p>tcpdmatch in.telnetd paranoid</p>
<p>On some systems, daemon names have no `in.´ prefix, or <i>tcpdmatch</i> may need some help to locate the inetd configuration file.</p> <h2>FILES</h2>
<p>The default locations of the <i>tcpd</i> access control tables are:</p>
<p>/etc/hosts.allow <br/> /etc/hosts.deny</p> <h2>SEE ALSO</h2>
<pre>tcpdchk(8), tcpd configuration checker
hosts_access(5), format of the tcpd access control tables.
hosts_options(5), format of the language extensions.
inetd.conf(5), format of the inetd control file.</pre> <h2>AUTHORS</h2>
<pre>Wietse Venema (wietse@wzv.win.tue.nl),
Department of Mathematics and Computing Science,
Eindhoven University of Technology
Den Dolech 2, P.O. Box 513, 
5600 MB Eindhoven, The Netherlands
</pre>
