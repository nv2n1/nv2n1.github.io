---
title: "rdisc6(8)"
name: "rdisc6"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdisc6/"
description: "rdisc – ICMPv6 Router Discovery tool"
---

<p>rdisc – ICMPv6 Router Discovery tool</p> <h2>SYNOPSIS</h2>
<pre><code>rdisc6 [-qv] [-r attempts] [-s source_ip] [-w wait_ms] [IPv6 address] &lt;iface&gt;</code></pre><h2>DESCRIPTON</h2>
<p><b>RDisc6</b> is an Unix program which implements the ICMPv6 Router Discovery in userland (it is normally done by the kernel). It is used to lookup the list of on-link routers and IPv6 prefixes.</p>
<p>It can also be used to force the kernel to update the state of a given IPv6-autoconfigured network interface.</p>
<p>The name of the network interface to probe routers for must be specified.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b> or <b>--single</b></dt> 
<dd>Exit as soon as the first advertisement is received.  </dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Display some help and exit.  </dd> 
<dt><b>-m</b> or <b>--multiple</b></dt> 
<dd>Wait for possible multiple advertisements and print all of them (default).  </dd> 
<dt><b>-n</b> or <b>--numeric</b></dt> 
<dd>If the optional parameter is not a valid IPv6 address, do not try to resolve it as a DNS hostname.  </dd> 
<dt><b>-q</b> or <b>--quiet</b></dt> 
<dd>Only display advertised IPv6 prefixes. Display nothing in case of failure. That is mostly useful when calling the program from a shell script.  </dd> 
<dt><b>-r attempts</b> or <b>--retry attempts</b></dt> 
<dd>Send ICMPv6 Router Discovery that many times until a reply is received, or abort. By default, rdisc6 will try 3 times before aborting (MAX_RTR_SOLICITATIONS from RFC2461).  </dd> 
<dt><b>-s source_ip</b> or <b>--source source_ip</b></dt> 
<dd>Specify the IPv6 address to be used as the source for the router solicitation packets.  </dd> 
<dt><b>-V</b> or <b>--version</b></dt> 
<dd>Display program version and license and exit.  </dd> 
<dt><b>-v</b> or <b>--verbose</b></dt> 
<dd>Display verbose information. That is the default.  </dd> 
<dt><b>-w wait_ms</b> or <b>--wait wait_ms</b></dt> 
<dd>Wait <i>wait_ms</i> milliseconds for a response before retrying. By default, rdisc6 waits 4 second between each attempts (RTR_SOLICITATION_INTERVAL from RFC2461).  </dd>
</dl>
<p>If <b>rdisc6</b> does not receive any response after the specified number of attempts waiting for <i>wait_ms</i> milliseconds each time, it will exit with code 2. On error, it exits with code 1. Otherwise it exits with code 0.</p>
 <h2>SECURITY</h2>
<p><b>rdisc6</b> must be <i>setuid</i> <i>root</i> to allow use by non privileged users. It will drop its root privileges before any attempt is made to send or receive data from the network to reduce the possible impact of a security vulnerability.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ndisc6/">ndisc6</a>(8), <a href="/docs/linux/man/7-ipv6/">ipv6</a>(7)</p>
 <h2>AUTHOR</h2>
<p>Rémi Denis-Courmont &lt;remi at remlab dot net&gt;</p>
<p>http://www.remlab.net/ndisc6/</p>
