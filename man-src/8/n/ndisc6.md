---
title: "ndisc6(8)"
name: "ndisc6"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ndisc6/"
description: "ndisc6 – ICMPv6 Neighbor Discovery tool"
---

<p>ndisc6 – ICMPv6 Neighbor Discovery tool</p> <h2>SYNOPSIS</h2>
<pre><code>ndisc6 [-1mnqv] [-r attempts] [-s source_ip] [-w wait_ms] &lt;IPv6 address&gt; &lt;iface&gt;</code></pre><h2>DESCRIPTON</h2>
<p><b>NDisc6</b> is an Unix program which implements the ICMPv6 Neighbor Discovery in userland (it is normally done by the kernel). It is used to lookup the link-layer address (layer 2 address, MAC in the case of Ethernet) of any on-link IPv6 node.</p>
<p>The IPv6 address of the node must be specified, as well as the networking interface on which to perform the lookup.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b> or <b>--single</b></dt> 
<dd>Exit as soon as the first advertisement is received (default).  </dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Display some help and exit.  </dd> 
<dt><b>-m</b> or <b>--multiple</b></dt> 
<dd>Wait for possible duplicate advertisements and print all of them.  </dd> 
<dt><b>-n</b> or <b>--numeric</b></dt> 
<dd>If the first parameter is not a valid IPv6 address, do not try to resolve it as a DNS hostname.  </dd> 
<dt><b>-q</b> or <b>--quiet</b></dt> 
<dd>Only display link-layer address. Display nothing in case of failure. That is mostly useful when calling the program from a shell script.  </dd> 
<dt><b>-r attempts</b> or <b>--retry attempts</b></dt> 
<dd>Send ICMPv6 Neighbor Discovery that many times until a reply is received, or abort. By default, ndisc6 will try 3 times before aborting (MAX_MULTICAST_SOLICIT and MAX_UNICAST_SOLICIT from RFC2461).  </dd> 
<dt><b>-s source_ip</b> or <b>--source source_ip</b></dt> 
<dd>Specify the IPv6 address to be used as the source for the neighbor solicitation packets.  </dd> 
<dt><b>-V</b> or <b>--version</b></dt> 
<dd>Display program version and license and exit.  </dd> 
<dt><b>-v</b> or <b>--verbose</b></dt> 
<dd>Display verbose information. That is the default.  </dd> 
<dt><b>-w wait_ms</b> or <b>--wait wait_ms</b></dt> 
<dd>Wait <i>wait_ms</i> milliseconds for a response before retrying. By default, ndisc6 waits 1 second between each attempts (RETRANS_TIMER from RFC2461).  </dd>
</dl>
<p>If <b>ndisc6</b> does not receive any response after the specified number of attempts waiting for <i>wait_ms</i> milliseconds each time, it will exit with code 2. On error, it exits with code 1. Otherwise it exits with code 0. This makes it possible to use the exit code to see if a host is on-link or not.</p>
 <h2>DIAGNOSTICS</h2>
<p>If you get no response while you know the remote host is up, it is most likely that it is not on-link, that is to say, you must cross one or more routers to reach it. By design, IPv6 nodes ignore ICMPv6 Neighbor Discovery packets received from nodes not on the same link (i.e. Ethernet segment), for the sake of security. Technically, that is done by ensuring that the Hop limit (TTL) is 255.</p>
<p>Note that you cannot use <b>ndisc6</b> to lookup the local host's link-layer address.</p>
 <h2>SECURITY</h2>
<p><b>ndisc6</b> should be <i>setuid</i> <i>root</i> to allow use by non-privileged users. It will drop its root privileges before any attempt is made to send or receive data from the network to reduce the possible impact of a security vulnerability.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ping6/">ping6</a>(8), <a href="/docs/linux/man/8-rdisc6/">rdisc6</a>(8), <a href="/docs/linux/man/7-ipv6/">ipv6</a>(7)</p>
 <h2>AUTHOR</h2>
<p>Rémi Denis-Courmont &lt;remi at remlab dot net&gt;</p>
<p>http://www.remlab.net/ndisc6/</p>
