---
title: "if_stf(4)"
name: "if_stf"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_stf/"
description: "stf – 6to4 tunnel interface"
---

<p><code>stf</code> – 6to4 tunnel interface</p> <h2>SYNOPSIS</h2>
<pre><code>device stf</code></pre><h2>DESCRIPTION</h2>
<p>The <code>stf</code> interface supports “6to4” IPv6 in IPv4 encapsulation. It can tunnel IPv6 traffic over IPv4, as specified in <code>RFC3056</code>.</p>
<p>For ordinary nodes in 6to4 site, you do not need <code>stf</code> interface. The <code>stf</code> interface is necessary for site border router (called “6to4 router” in the specification).</p>
<p>Each <code>stf</code> interface is created at runtime using interface cloning. This is most easily done with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>create</code> command or using the <var>cloned_interfaces</var> variable in rc.conf(5).</p>
<p>Due to the way 6to4 protocol is specified, <code>stf</code> interface requires certain configuration to work properly. Single (no more than 1) valid 6to4 address needs to be configured to the interface. “A valid 6to4 address” is an address which has the following properties. If any of the following properties are not satisfied, <code>stf</code> raises runtime error on packet transmission. Read the specification for more details.</p>
<ul> <li>matches <code>2002:xxyy:zzuu::/48</code> where <code>xxyy:zzuu</code> is a hexadecimal notation of an IPv4 address for the node. IPv4 address can be taken from any of interfaces your node has. Since the specification forbids the use of IPv4 private address, the address needs to be a global IPv4 address.</li> <li>Subnet identifier portion (48th to 63rd bit) and interface identifier portion (lower 64 bits) are properly filled to avoid address collisions.</li>
</ul>
<p>If you would like the node to behave as a relay router, the prefix length for the IPv6 interface address needs to be 16 so that the node would consider any 6to4 destination as “on-link”. If you would like to restrict 6to4 peers to be inside certain IPv4 prefix, you may want to configure IPv6 prefix length as “16 + IPv4 prefix length”. <code>stf</code> interface will check the IPv4 source address on packets, if the IPv6 prefix length is larger than 16.</p>
<p><code>stf</code> can be configured to be ECN friendly. This can be configured by <code>IFF_LINK1</code>. See gif(4) for details.</p>
<p>Please note that 6to4 specification is written as “accept tunnelled packet from everyone” tunnelling device. By enabling <code>stf</code> device, you are making it much easier for malicious parties to inject fabricated IPv6 packet to your node. Also, malicious party can inject an IPv6 packet with fabricated source address to make your node generate improper tunnelled packet. Administrators must take caution when enabling the interface. To prevent possible attacks, <code>stf</code> interface filters out the following packets. Note that the checks are no way complete:</p>
<ul> <li>Packets with IPv4 unspecified address as outer IPv4 source/destination (<code>0.0.0.0/8</code>)</li> <li>Packets with loopback address as outer IPv4 source/destination (<code>127.0.0.0/8</code>)</li> <li>Packets with IPv4 multicast address as outer IPv4 source/destination (<code>224.0.0.0/4</code>)</li> <li>Packets with limited broadcast address as outer IPv4 source/destination (<code>255.0.0.0/8</code>)</li> <li>Packets with private address as outer IPv4 source/destination (<code>10.0.0.0/8</code>, <code>172.16.0.0/12</code>, <code>192.168.0.0/16</code>)</li> <li>Packets with subnet broadcast address as outer IPv4 source/destination. The check is made against subnet broadcast addresses for all of the directly connected subnets.</li> <li>Packets that does not pass ingress filtering. Outer IPv4 source address must meet the IPv4 topology on the routing table. Ingress filter can be turned off by <code>IFF_LINK2</code> bit.</li> <li>The same set of rules are applied against the IPv4 address embedded into inner IPv6 address, if the IPv6 address matches 6to4 prefix.</li>
</ul>
<p>It is recommended to filter/audit incoming IPv4 packet with IP protocol number 41, as necessary. It is also recommended to filter/audit encapsulated IPv6 packets as well. You may also want to run normal ingress filter against inner IPv6 address to avoid spoofing.</p>
<p>By setting the <code>IFF_LINK0</code> flag on the <code>stf</code> interface, it is possible to disable the input path, making the direct attacks from the outside impossible. Note, however, there are other security risks exist. If you wish to use the configuration, you must not advertise your 6to4 address to others.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables can be used to control the behavior of the <code>stf</code>. The default value is shown next to each variable.</p>
<dl> 
<dt><var>net.link.stf.permit_rfc1918</var>: 0</dt> 
<dd>The RFC3056 requires the use of globally unique 32-bit IPv4 addresses. This sysctl variable controls the behaviour of this requirement. When it set to not 0, <code>stf</code> allows the use of private IPv4 addresses described in the RFC1918. This may be useful for an Intranet environment or when some mechanisms of network address translation (NAT) are used.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Note that <code>8504:0506</code> is equal to <code>133.4.5.6</code>, written in hexadecimals.</p> <pre># ifconfig ne0 inet 133.4.5.6 netmask 0xffffff00
# ifconfig stf0 inet6 2002:8504:0506:0000:a00:5aff:fe38:6f86 \
	prefixlen 16 alias</pre> <p>The following configuration accepts packets from IPv4 source <code>9.1.0.0/16</code> only. It emits 6to4 packet only for IPv6 destination 2002:0901::/32 (IPv4 destination will match <code>9.1.0.0/16</code>).</p> <pre># ifconfig ne0 inet 9.1.2.3 netmask 0xffff0000
# ifconfig stf0 inet6 2002:0901:0203:0000:a00:5aff:fe38:6f86 \
	prefixlen 32 alias</pre> <p>The following configuration uses the <code>stf</code> interface as an output-only device. You need to have alternative IPv6 connectivity (other than 6to4) to use this configuration. For outbound traffic, you can reach other 6to4 networks efficiently via <code>stf</code>. For inbound traffic, you will not receive any 6to4-tunneled packets (less security drawbacks). Be careful not to advertise your 6to4 prefix to others (<code>2002:8504:0506::/48</code>), and not to use your 6to4 prefix as a source.</p> <pre># ifconfig ne0 inet 133.4.5.6 netmask 0xffffff00
# ifconfig stf0 inet6 2002:8504:0506:0000:a00:5aff:fe38:6f86 \
	prefixlen 16 alias deprecated link0
# route add -inet6 2002:: -prefixlen 16 ::1
# route change -inet6 2002:: -prefixlen 16 ::1 -ifp stf0</pre> <h2>SEE ALSO</h2>
<p>gif(4), inet(4), inet6(4)</p>
<p>http://www.ipv6day.org/action.php?n=En.IPv6day</p>
<p><cite>Brian Carpenter and Keith Moore, Connection of IPv6 Domains via IPv4 Clouds, RFC, 3056, February 2001.</cite></p>
<p><cite>Jun-ichiro itojun Hagino, Possible abuse against IPv6 transition technologies, draft-itojun-ipv6-transition-abuse-01.txt, July 2000, work in progress.</cite></p> <h2>HISTORY</h2>
<p>The <code>stf</code> device first appeared in WIDE/KAME IPv6 stack.</p> <h2>BUGS</h2>
<p>No more than one <code>stf</code> interface is allowed for a node, and no more than one IPv6 interface address is allowed for an <code>stf</code> interface. It is to avoid source address selection conflicts between IPv6 layer and IPv4 layer, and to cope with ingress filtering rule on the other side. This is a feature to make <code>stf</code> work right for all occasions.</p>
