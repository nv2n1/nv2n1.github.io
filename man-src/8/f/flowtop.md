---
title: "flowtop(8)"
name: "flowtop"
section: "8"
letter: "f"
url: "/docs/linux/man/8-flowtop/"
description: "flowtop – top-like netfilter TCP/UDP/SCTP/DCCP/ICMP(v6) flow tracking"
---

<p>flowtop – top-like netfilter TCP/UDP/SCTP/DCCP/ICMP(v6) flow tracking</p> <h2>SYNOPSIS</h2>
<pre><code>flowtop { [options] }</code></pre><h2>DESCRIPTION</h2>
<p>flowtop is a top-like connection tracking tool that can run on an end host or small home router. It is able to present TCP, UDP/UDP-lite, SCTP, DCCP, and ICMP(v6) flows that have been collected by the kernel's netfilter connection tracking framework, thus no packet capturing in user space needs to be done.</p>
<p>flowtop is able to give you a quick overview of current connections on your local system, e.g. for debugging purposes or to answer questions like:</p>
<p> <br/> * If you access website X, what other connections are being opened in <br/> the background that I'm not aware of? <br/> * What connections are active that pass one's router? <br/> * I have this proprietary binary Y, to where does it connect? <br/> * To which countries am I sending data? <br/> * Are there any suspicious background connections on my machine? <br/> * How many active connections does binary Y have? <br/> * How long are connections active already? <br/> * At which rate am I sending/receiving data?</p>
<p>The following information will be presented in flowtop's output:</p>
<p> <br/> * Application name and PID when run on local machine <br/> * Reverse DNS for source and destination <br/> * Geo-location information (country, city) <br/> * Used protocols (IPv4, IPv6, TCP, UDP, SCTP, ICMP, ...) <br/> * Flow port's service name heuristic <br/> * Transport protocol state machine information <br/> * Byte/packet counters (if they are enabled) <br/> * Connection duration (if timestamping is enabled) <br/> * Flow send/receive rate (if byte/packet counters are enabled)</p>
<p>In order for flowtop to work, netfilter must be active and running on your machine, thus kernel-side connection tracking is active. If netfilter is not running, you can activate it with <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8): <br/>
</p>
<p>iptables -A INPUT -p tcp -m state --state ESTABLISHED -j ACCEPT</p>
<p>iptables -A OUTPUT -p tcp -m state --state NEW,ESTABLISHED -j ACCEPT <br/>
</p>
<p>or by loading the following kernel modules:</p>
<p> <br/> modprobe nf_conntrack_ipv4</p>
<p>modprobe nf_conntrack_ipv6 <br/>
</p>
<p>To dump byte/packet counters flowtop enables the <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8) parameter <b>net.netfilter.nf_conntrack_acct</b> via: <br/>
</p>
<p>echo 1 &gt; /proc/sys/net/netfilter/nf_conntrack_acct</p>
<p> <br/> and resets it to the previously set value on exit. These counters will only be active on connections which were created after accounting was enabled. Thus, to have these counters be active all the time the parameter should be enabled after the system is up. To automatically enable it, <b>sysctl.conf</b>(8) or <b>sysctl.d</b>(8) might be used.</p>
<p>To calculate the connection duration flowtop enables the <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8) parameter <b>net.netfilter.nf_conntrack_timestamp</b> via: <br/>
</p>
<p>echo 1 &gt; /proc/sys/net/netfilter/nf_conntrack_timestamp</p>
<p> <br/> and resets it to the previously set value on exit.</p>
<p>flowtop's intention is just to get a quick look over your active connections. If you want logging support, have a look at netfilter's <b><a href="/docs/linux/man/8-conntrack/">conntrack</a></b>(8) tools instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-4, --ipv4</b></dt> 
<dd>Display IPv4 flows. That is the default when flowtop is started without any arguments.</dd> 
<dt><b>-6, --ipv6</b></dt> 
<dd>Display IPv6 flows. That is the default when flowtop is started without any arguments.</dd> 
<dt><b>-T, --tcp</b></dt> 
<dd>Display TCP flows. That is the default when flowtop is started without any arguments.</dd> 
<dt><b>-U, --udp</b></dt> 
<dd>Display UDP and UDP-lite flows.</dd> 
<dt><b>-D, --dccp</b></dt> 
<dd>Display DCCP flows.</dd> 
<dt><b>-I, --icmp</b></dt> 
<dd>Display ICMP version 4 and version 6 flows.</dd> 
<dt><b>-S, --sctp</b></dt> 
<dd>Display SCTP flows.</dd> 
<dt><b>-n, --no-dns</b></dt> 
<dd>Don't perform hostname lookup. Only numeric addresses will be shown for flow endpoints.</dd> 
<dt><b>-G, --no-geoip</b></dt> 
<dd>Don't perform GeoIP lookup. No geographical information will be shown for flow endpoints.</dd> 
<dt><b>-s, --show-src</b></dt> 
<dd>Also show source information of the flow, not only destination information.</dd> 
<dt><b>-b, --bits</b></dt> 
<dd>Show flow rates in bits per second instead of bytes per second.</dd> 
<dt><b>-u, --update</b></dt> 
<dd>The built-in database update mechanism will be invoked to get Maxmind's latest database. To configure search locations for databases, the file /etc/netsniff-ng/geoip.conf contains possible addresses. Thus, to save bandwidth or for mirroring Maxmind's databases (to bypass their traffic limit policy), different hosts or IP addresses can be placed into geoip.conf, separated by a newline.</dd> 
<dt><b>-t &lt;time&gt;, --interval &lt;time&gt;</b></dt> 
<dd>Flow info refresh interval in seconds, default is 1s.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show user help and exit.</dd>
</dl> <h2>USAGE EXAMPLE</h2>
<dl> 
<dt><b>flowtop</b></dt> 
<dd>Default ncurses output for flowtop that tracks IPv4, IPv6 flows for TCP.</dd> 
<dt><b>flowtop -46UTDISs</b></dt> 
<dd>This example enables the maximum display options for flowtop.</dd>
</dl> <h2>CONFIG FILES</h2>
<p>Files under /etc/netsniff-ng/ can be modified to extend flowtop's service resolution and lookup information.</p>
<p> <br/> * tcp.conf - TCP port/services map <br/> * udp.conf - UDP port/services map <br/> * geoip.conf - GeoIP database mirrors</p> <h2>BUGS</h2>
<p>With a fairly high rate of connection tracking updates, flowtop can become unresponsive for short periods of time while scrolling. The right fix would be to replace flowtop's connection management backend with a better design with respect to the locking approach. This is still on the &quot;todo&quot; list.</p> <h2>LEGAL</h2>
<p>flowtop is licensed under the GNU GPL version 2.0.</p> <h2>HISTORY</h2>
<p><b>flowtop</b> was originally written for the netsniff-ng toolkit by Daniel Borkmann. It is currently maintained by Tobias Klauser &lt;tklauser@distanz.ch&gt; and Daniel Borkmann &lt;dborkma@tik.ee.ethz.ch&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-netsniff-ng/">netsniff-ng</a></b>(8), <b><a href="/docs/linux/man/8-trafgen/">trafgen</a></b>(8), <b>mausezahn</b>(8), <b><a href="/docs/linux/man/8-ifpps/">ifpps</a></b>(8), <b><a href="/docs/linux/man/8-bpfc/">bpfc</a></b>(8), <b><a href="/docs/linux/man/8-astraceroute/">astraceroute</a></b>(8), <b>curvetun</b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8), <b>sysctl.conf</b>(8), <b>sysctl.d</b>(8)</p> <h2>AUTHOR</h2>
<p>Manpage was written by Daniel Borkmann.</p> <h2>COLOPHON</h2>
<p>This page is part of the Linux netsniff-ng toolkit project. A description of the project, and information about reporting bugs, can be found at http://netsniff-ng.org/.</p>
