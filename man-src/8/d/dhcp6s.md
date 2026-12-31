---
title: "dhcp6s(8)"
name: "dhcp6s"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dhcp6s/"
description: "dhcp6s – DHCPv6 server"
---

<p><code>dhcp6s</code> – DHCPv6 server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dhcp6s</code></td> <td>[<code>-c</code> <var>configfile</var>] [<code>-Ddf</code>] [<code>-k</code> <var>ctlkeyfile</var>] [<code>-p</code> <var>ctlport</var>] [<code>-P</code> <var>pid-file</var>] <var>interface</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dhcp6s</code> replies to DHCPv6 client as DHCPv6 server. <code>dhcp6s</code> can give the following information to clients.</p>
<ul> <li>IPv6 prefixes for the requesting site</li> <li>Non-temporary IPv6 addresses</li> <li>A list of the DNS server addresses</li> <li>DNS Domain Search List</li> <li>A list of the NTP server addresses</li> <li>A list of the SIP server addresses</li> <li>SIP Server domain name</li> <li>A list of the NIS server addresses</li> <li>NIS domain name</li> <li>A list of the NIS+ server addresses</li> <li>NIS+ domain name</li> <li>A list of the BCMCS server addresses</li> <li>BCMCS Server domain name</li>
</ul>
<p>Command line options are as below:</p>
<dl> 
<dt><code>-c</code> <var>configfile</var></dt> 
<dd>Use <var>configfile</var> as the configuration file.</dd> 
<dt><code>-d</code></dt> 
<dd>Print debugging messages.</dd> 
<dt><code>-D</code></dt> 
<dd>Even more debugging information is printed.</dd> 
<dt><code>-f</code></dt> 
<dd>Foreground mode (useful when debugging). Although <code>dhcp6s</code> usually prints warning, debugging, or error messages to syslog(8), it prints the messages to standard error if this option is specified.</dd> 
<dt><code>-k</code> <var>ctlkeyfile</var></dt> 
<dd>Use <var>ctlkeyfile</var> to store the shared secret to authenticate the communication with <code>dhcp6ctl</code>. The default file name used when unspecified is /etc/wide-dhcpv6/dhcp6sctlkey. The default name is intentionally same as that for <code>dhcp6ctl</code> so that the server and the control command can share the file when <code>dhcp6ctl</code> controls the server on the same node, which should be the typical case.</dd> 
<dt><code>-p</code> <var>ctlport</var></dt> 
<dd>Use <var>ctlport</var> as the port number listening on to communicate with <code>dhcp6ctl</code>.</dd> 
<dt><code>-P</code> <var>pid-file</var></dt> 
<dd>Use <var>pid-file</var> to dump the process ID of <code>dhcp6s</code>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/wide-dhcpv6/dhcp6s.conf</dt> 
<dd>is the default configuration file.</dd> 
<dt>/var/lib/dhcpv6/dhcp6s_duid</dt> 
<dd>is the default file to store the server's DUID.</dd> 
<dt>/etc/wide-dhcpv6/dhcp6sctlkey</dt> 
<dd>is the default key file to communicate with the control command. See <a href="/docs/linux/man/8-dhcp6ctl/">dhcp6ctl</a>(8) for the file format.</dd> 
<dt>/var/run/dhcp6s.pid</dt> 
<dd>is the default file that contains pid of the currently running <code>dhcp6s</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dhcp6s-conf/">dhcp6s.conf</a>(5), <a href="/docs/linux/man/8-dhcp6ctl/">dhcp6ctl</a>(8), <a href="/docs/linux/man/8-dhcp6c/">dhcp6c</a>(8)</p>
<p><cite>Ralph Droms, Editor, Dynamic Host Configuration Protocol for IPv6 (DHCPv6), RFC 3315, 2003.</cite></p> <h2>HISTORY</h2>
<p>The <code>dhcp6s</code> command first appeared in WIDE/KAME IPv6 protocol stack kit.</p>
<p>The <code>-n</code> <var>dnsserv</var> command-line option was obsoleted by introducing a configuration file.</p> <h2>BUGS</h2>
<p><code>dhcp6s</code> is incomplete and violates DHCPv6 protocol spec, in several aspects. To name a few:</p>
<ol> <li>it does not assign temporary IPv6 addresses (nor will).</li>
</ol>
