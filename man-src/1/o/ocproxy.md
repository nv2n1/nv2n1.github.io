---
title: "ocproxy(1)"
name: "ocproxy"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocproxy/"
description: "ocproxy – lwip based proxy for openconnect"
---

<p>ocproxy – lwip based proxy for openconnect</p> <h2>SYNOPSIS</h2>
<pre><code>ocproxy [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ocproxy</b> command.</p>
<p><b>ocproxy</b> is a program that provides a SOCKS and port-forwarding proxy when used in conjunction with <b>openconnect</b>(1). When using ocproxy, OpenConnect only handles network activity that the user specifically asks to proxy, so the VPN tunnel no longer &quot;hijacks&quot; all network traffic on the host.</p>

<p><b>ocproxy</b> accomplishes this by running a lwIP network stack in userland, so the OS kernel is no longer directly handling packets sent to and from the VPN connection.</p>
 <h2>BASIC USAGE</h2>
<p><b>ocproxy</b> should be invoked directly from OpenConnect or another VPN program; a file descriptor number is passed through the <b>VPNFD</b> environment variable to tell <b>ocproxy</b> how to send and receive VPN traffic. For example:</p>

<p>openconnect --script-tun --script &quot;ocproxy -D 11080 -L2222:unix-host:22&quot; vpn.example.com</p>

<p>Commonly used options include:</p>

<dl> 
<dt><b>-D, --dynfw</b> [<i>bind_address</i>:]<i>port</i></dt> 
<dd>Start up a SOCKS5 server on TCP port <i>port</i> to dynamically forward application-level traffic over the VPN proxy. This is intended to resemble the <b>-D</b> option to <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1). If <i>bind_address</i> is unspecified, <b>ocproxy</b> will bind to the loopback interface by default unless <b>--allow-remote</b> is used.  </dd> 
<dt><b>-L, --localfw</b> <i>port:host:hostport</i></dt> 
<dd>Bind to port local TCP port <i>port</i>, and forward incoming connections to <i>host:hostport</i> on the VPN. <i>host</i> can be a DNS name or a dotted-quad IP address. If the VPN supplied a default DNS domain name or <b>--domain</b> was specified on the command line, unqualified hostnames may be used. This is intended to resemble the <b>-L</b> option to <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1).  </dd> 
<dt><b>-g, --allow-remote</b></dt> 
<dd>Local listening sockets opened by the <b>--dynfw</b> and <b>--localfw</b> options, by default, will be bound to the loopback interface only (127.0.0.1) so they are only available on the local machine. If <b>--allow-remote</b> is specified, the sockets will be bound to <b>INADDR_ANY</b> (0.0.0.0) instead, and other hosts may connect to them. This is intended to resemble the <b>-g</b> option to <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1).  </dd> 
<dt><b>-k, --keepalive</b> <i>interval</i></dt> 
<dd>Send a TCP keepalive packet every <i>interval</i> seconds on each open connection, on the VPN side. This can help avoid idle timeouts, both on the VPN gateway and on any stateful firewalls in between the two ends.  </dd>
</dl> <h2>ADVANCED USAGE</h2>
<p>These options may be useful for debugging <b>ocproxy</b> or diagnosing problems:</p>

<dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enable verbose debugging output.  </dd> 
<dt><b>-T, --tcpdump</b></dt> 
<dd>Write a log of all TCP or UDP packets traversing the VPN to <i>/tmp/tcpdump</i>. The format largely mirrors the output of the <a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8) utility.  </dd>
</dl>
<p><b>ocproxy</b> will normally retrieve IP configuration parameters through environment variables provided by OpenConnect. These options may be used to override the autodetected parameters:</p>

<dl> 
<dt><b>-I, --ip</b> <i>local_ip</i></dt> 
<dd>Use <i>local_ip</i> for the VPN side IP address. Example: 192.168.5.20. This is normally set through the <b>INTERNAL_IP4_ADDRESS</b> environment variable.  </dd> 
<dt><b>-M, --mtu</b> <i>mtu_bytes</i></dt> 
<dd>Use <i>mtu_bytes</i> as the maximum transmit unit on the VPN interface; it generally depends on DTLS and UDP packet overhead. Example: 1300. This is normally set through the <b>INTERNAL_IP4_MTU</b> environment variable.  </dd> 
<dt><b>-d, --dns</b> <i>dns_ip</i></dt> 
<dd>Send all VPN side DNS queries to server <i>dns_ip</i>. Example: 192.168.5.2. This is normally set through the <b>INTERNAL_IP4_DNS</b> environment variable.  </dd> 
<dt><b>-o, --domain</b> <i>domain</i></dt> 
<dd>Use <i>domain</i> as the default DNS domain, for unqualified hostnames. This is normally set through the <b>CISCO_DEF_DOMAIN</b> environment variable.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vpnns</b>(1), <b><a href="/docs/linux/man/8-openconnect/">openconnect</a></b>(8), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)</p>
<p><i>http://savannah.nongnu.org/projects/lwip/</i></p>
