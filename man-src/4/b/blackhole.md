---
title: "blackhole(4)"
name: "blackhole"
section: "4"
letter: "b"
url: "/docs/linux/man/4-blackhole/"
description: "blackhole – a sysctl(8) MIB for manipulating behaviour in respect of refused SCTP, TCP, or UDP connection attempts"
---

<p><code>blackhole</code> – a <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIB for manipulating behaviour in respect of refused SCTP, TCP, or UDP connection attempts</p> <h2>SYNOPSIS</h2>
<pre><code>sysctl net.inet.sctp.blackhole[={0 | 1 | 2}]
sysctl net.inet.tcp.blackhole[={0 | 1 | 2}]
sysctl net.inet.udp.blackhole[={0 | 1}]</code></pre><h2>DESCRIPTION</h2>
<p>The <code>blackhole</code> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIB is used to control system behaviour when connection requests are received on SCTP, TCP, or UDP ports where there is no socket listening.</p>
<p>The blackhole behaviour is useful to slow down an attacker who is port-scanning a system in an attempt to detect vulnerable services. It might also slow down an attempted denial of service attack.</p> <h3>SCTP</h3>
<p>Setting the SCTP blackhole MIB to a numeric value of one will prevent sending an ABORT packet in response to an incoming INIT. A MIB value of two will do the same, but will also prevent sending an ABORT packet when unexpected packets are received.</p> <h3>TCP</h3>
<p>Normal behaviour, when a TCP SYN segment is received on a port where there is no socket accepting connections, is for the system to return a RST segment, and drop the connection. The connecting system will see this as a “Connection refused”. By setting the TCP blackhole MIB to a numeric value of one, the incoming SYN segment is merely dropped, and no RST is sent, making the system appear as a blackhole. By setting the MIB value to two, any segment arriving on a closed port is dropped without returning a RST. This provides some degree of protection against stealth port scans.</p> <h3>UDP</h3>
<p>Enabling blackhole behaviour turns off the sending of an ICMP port unreachable message in response to a UDP datagram which arrives on a port where there is no socket listening. It must be noted that this behaviour will prevent remote systems from running <a href="/docs/linux/man/8-traceroute/">traceroute</a>(8) to a system.</p> <h2>WARNING</h2>
<p>The SCTP, TCP, and UDP blackhole features should not be regarded as a replacement for firewall solutions. Better security would consist of the <code>blackhole</code> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIB used in conjunction with one of the available firewall packages.</p>
<p>This mechanism is not a substitute for securing a system. It should be used together with other security mechanisms.</p> <h2>SEE ALSO</h2>
<p>ip(4), sctp(4), tcp(4), udp(4), ipf(8), ipfw(8), pfctl(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The TCP and UDP <code>blackhole</code> MIBs first appeared in FreeBSD 4.0.</p>
<p>The SCTP <code>blackhole</code> MIB first appeared in FreeBSD 9.1.</p> <h2>AUTHORS</h2>
<p>Geoffrey M. Rehmet</p>
