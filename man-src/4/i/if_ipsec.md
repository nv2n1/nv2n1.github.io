---
title: "if_ipsec(4)"
name: "if_ipsec"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_ipsec/"
description: "if_ipsec – IPsec virtual tunneling interface"
---

<p><code>if_ipsec</code> – IPsec virtual tunneling interface</p> <h2>SYNOPSIS</h2>
<p>The if_ipsec network interface is a part of the FreeBSD IPsec implementation. To compile it into the kernel, place this line in the kernel configuration file:</p><p>options IPSEC</p><p>It can also be loaded as part of the ipsec kernel module if the kernel was compiled with</p><p>options IPSEC_SUPPORT</p><h2>DESCRIPTION</h2>
<p>The <code>if_ipsec</code> network interface is targeted for creating route-based VPNs. It can tunnel IPv4 and IPv6 traffic over either IPv4 or IPv6 and secure it with ESP.</p>
<p><code>if_ipsec</code> interfaces are dynamically created and destroyed with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>create</code> and <code>destroy</code> subcommands. The administrator must configure IPsec <code>tunnel</code> endpoint addresses. These addresses will be used for the outer IP header of ESP packets. The administrator can also configure the protocol and addresses for the inner IP header with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), and modify the routing table to route the packets through the <code>if_ipsec</code> interface.</p>
<p>When the <code>if_ipsec</code> interface is configured, it automatically creates special security policies. These policies can be used to acquire security associations from the IKE daemon, which are needed for establishing an IPsec tunnel. It is also possible to create needed security associations manually with the <a href="/docs/linux/man/8-setkey/">setkey</a>(8) utility.</p>
<p>Each <code>if_ipsec</code> interface has an additional numeric configuration option <code>reqid</code> <var>id</var>. This <var>id</var> is used to distinguish traffic and security policies between several <code>if_ipsec</code> interfaces. The <code>reqid</code> can be specified on interface creation and changed later. If not specified, it is automatically assigned. Note that changing <code>reqid</code> will lead to generation of new security policies, and this may require creating new security associations.</p> <h2>EXAMPLES</h2>
<p>The example below shows manual configuration of an IPsec tunnel between two FreeBSD hosts. Host A has the IP address 192.168.0.3, and host B has the IP address 192.168.0.5.</p>
<p>On host A:</p> <pre>ifconfig ipsec0 create reqid 100
ifconfig ipsec0 inet tunnel 192.168.0.3 192.168.0.5
ifconfig ipsec0 inet 172.16.0.3/16 172.16.0.5
setkey -c
add 192.168.0.3 192.168.0.5 esp 10000 -m tunnel -u 100 -E rijndael-cbc &quot;VerySecureKey!!1&quot;;
add 192.168.0.5 192.168.0.3 esp 10001 -m tunnel -u 100 -E rijndael-cbc &quot;VerySecureKey!!2&quot;;
^D</pre> <p>On host B:</p> <pre>ifconfig ipsec0 create reqid 200
ifconfig ipsec0 inet tunnel 192.168.0.5 192.168.0.3
ifconfig ipsec0 inet 172.16.0.5/16 172.16.0.3
setkey -c
add 192.168.0.3 192.168.0.5 esp 10000 -m tunnel -u 200 -E rijndael-cbc &quot;VerySecureKey!!1&quot;;
add 192.168.0.5 192.168.0.3 esp 10001 -m tunnel -u 200 -E rijndael-cbc &quot;VerySecureKey!!2&quot;;
^D</pre> <p>Note the value 100 on host A and value 200 on host B are used as reqid. The same value must be used as identifier of the policy entry in the <a href="/docs/linux/man/8-setkey/">setkey</a>(8) command.</p> <h2>SEE ALSO</h2>
<p>gif(4), gre(4), ipsec(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), <a href="/docs/linux/man/8-setkey/">setkey</a>(8)</p> <h2>AUTHORS</h2>
<p>Andrey V. Elsukov &lt;<a href="mailto:ae@FreeBSD.org">ae@FreeBSD.org</a>&gt;</p>
