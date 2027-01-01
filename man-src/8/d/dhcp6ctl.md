---
title: "dhcp6ctl(8)"
name: "dhcp6ctl"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dhcp6ctl/"
description: "dhcp6ctl – DHCPv6 client and server control utility"
---

<p><code>dhcp6ctl</code> – DHCPv6 client and server control utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dhcp6ctl</code></td> <td>[<code>-C</code> <code>-|</code> <code>-S</code>] [<code>-k</code> <var>keyfile</var>] [<code>-p</code> <var>port</var>] [<code>-s</code> <var>address</var>] <code>command</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dhcp6ctl</code> controls the operation of a DHCPv6 process, which is either <code>dhcp6c</code> or <code>dhcp6s</code>, a DHCPv6 client or a server. By default, <code>dhcp6ctl</code> controls a client. The type of the process can also be specified explicitly by the <code>-C</code> or <code>-S</code> options.</p>
<p><code>dhcp6ctl</code> communicates with the DHCPv6 process over a TCP connection, sending commands authenticated with digital signatures. Currently, the only supported authentication algorithm is HMAC-MD5, which uses a shared secret on each end of the connection.</p>
<p>Command line options are as below:</p>
<dl> 
<dt><code>-C</code></dt> 
<dd>Control a DHCPv6 client. This option is exclusive with the <code>-S</code> option.</dd> 
<dt><code>-S</code></dt> 
<dd>Control a DHCPv6 server. This option is exclusive with the <code>-C</code> option.</dd> 
<dt><code>-k</code> <var>keyfile</var></dt> 
<dd>Use <var>keyfile</var> to provide the shared secret to communicate with the process. The default file name used when unspecified is /etc/wide-dhcpv6/dhcp6cctlkey with a client, and /etc/wide-dhcpv6/dhcp6sctlkey with a server.</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Specify <var>port</var> as the listening port of the process. The default port number used when unspecified is 5546 for a client, and 5547 for a server.</dd> 
<dt><code>-s</code> <var>address</var></dt> 
<dd>Specify <var>address</var> as the listening address of the process. The default address used when unspecified is ::1.</dd>
</dl> <h2>KEY FILE</h2>
<p>Since the operation available with the <code>dhcp6ctl</code> command is powerful, the communication between the command and <code>dhcp6c</code> or <code>dhcp6s</code> must be authenticated. The supported algorithm for authentication is HMAC-MD5, which requires a shared secret, and the secret is stored in the key file. The key file must consist of a single line, in which the secret value is written in the form of BASE-64 encoding.</p> <h2>COMMANDS</h2>
<p>Each <code>command</code> specifies a single control operation. Supported commands are as follows:</p>

<dl> 
<dt><code>reload</code></dt> 
<dd>This command specifies the process to reload the configuration file. Existing bindings, if any, are intact.</dd> 
<dt><code>remove</code> <var>arguments</var></dt> 
<dd>This command is only applicable to a server. This specifies the server to remove a run-time object specified by <var>arguments</var> from the server. Currently, the only possible object is one particular IA_NA or IA_PD binding, which is specified as ‘<code><code>binding IA</code> <code>IA_NA</code> <var>IAID</var> <var>DUID</var></code>’ or ‘<code><code>binding IA</code> <code>IA_PD</code> <var>IAID</var> <var>DUID</var></code>’ where <var>IAID</var> is a decimal number specifying the IAID of the IA, and <var>DUID</var> is a DHCP Unique Identifier of the binding. The format of <var>DUID</var> is the same as that specified in <a href="/docs/linux/man/5-dhcp6s-conf/">dhcp6s.conf</a>(5).</dd> 
<dt><code>start</code> <code>interface</code> <var>ifname</var></dt> 
<dd>This command is only applicable to a client. It tells the client to release the current configuration information (if any) on the interface <var>ifname</var> and restart the DHCPv6 configuration process on the interface.</dd> 
<dt><code>stop</code> <code>interface</code> <var>ifname</var></dt> 
<dd>This command is only applicable to a client. It tells the client to release the current configuration information (if any) on the interface <var>ifname</var>. Any timer running for the interface will be stopped, and no more DHCPv6 messages will be sent on the interface. The configuration process can later be restarted by the <code>start</code> command.</dd> 
<dt><code>stop</code></dt> 
<dd>This command stops the specified process. If the process is a client, it will release all configuration information (if any) and exits.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/wide-dhcpv6/dhcp6cctlkey</dt> 
<dd>is the default key file to communicate with a client.</dd> 
<dt>/etc/wide-dhcpv6/dhcp6sctlkey</dt> 
<dd>is the default key file to communicate with a server.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dhcp6s-conf/">dhcp6s.conf</a>(5) <a href="/docs/linux/man/8-dhcp6s/">dhcp6s</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>dhcp6ctl</code> command first appeared in WIDE/KAME IPv6 protocol stack kit.</p>
