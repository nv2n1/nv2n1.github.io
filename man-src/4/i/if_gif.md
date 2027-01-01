---
title: "if_gif(4)"
name: "if_gif"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_gif/"
description: "gif – generic tunnel interface"
---

<p><code>gif</code> – generic tunnel interface</p> <h2>SYNOPSIS</h2>
<pre><code>device gif</code></pre><h2>DESCRIPTION</h2>
<p>The <code>gif</code> interface is a generic tunnelling device for IPv4 and IPv6. It can tunnel IPv[46] traffic over IPv[46]. Therefore, there can be four possible configurations. The behavior of <code>gif</code> is mainly based on RFC2893 IPv6-over-IPv4 configured tunnel. On NetBSD, <code>gif</code> can also tunnel ISO traffic over IPv[46] using EON encapsulation. Note that <code>gif</code> does not perform GRE encapsulation; use gre(4) for GRE encapsulation.</p>
<p>Each <code>gif</code> interface is created at runtime using interface cloning. This is most easily done with the “<code>ifconfig</code> <code>create</code>” command or using the <var>ifconfig_</var>⟨<var>interface</var>⟩ variable in rc.conf(5).</p>
<p>To use <code>gif</code>, the administrator needs to configure the protocol and addresses used for the outer header. This can be done by using <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>tunnel</code>, or <code>SIOCSIFPHYADDR</code> ioctl. The administrator also needs to configure the protocol and addresses for the inner header, with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8). Note that IPv6 link-local addresses (those that start with <code>fe80::</code>) will be automatically configured whenever possible. You may need to remove IPv6 link-local addresses manually using <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), if you want to disable the use of IPv6 as the inner header (for example, if you need a pure IPv4-over-IPv6 tunnel). Finally, you must modify the routing table to route the packets through the <code>gif</code> interface.</p>
<p>The <code>gif</code> device can be configured to be ECN friendly. This can be configured by <code>IFF_LINK1</code>.</p> <h3>ECN friendly behavior</h3>
<p>The <code>gif</code> device can be configured to be ECN friendly, as described in <code>draft-ietf-ipsec-ecn-02.txt</code>. This is turned off by default, and can be turned on by the <code>IFF_LINK1</code> interface flag.</p>
<p>Without <code>IFF_LINK1</code>, <code>gif</code> will show normal behavior, as described in RFC2893. This can be summarized as follows:</p> <dl> 
<dt>Ingress</dt> 
<dd>Set outer TOS bit to <code>0</code>.</dd> 
<dt>Egress</dt> 
<dd>Drop outer TOS bit.</dd>
</dl> <p>With <code>IFF_LINK1</code>, <code>gif</code> will copy ECN bits (<code>0x02</code> and <code>0x01</code> on IPv4 TOS byte or IPv6 traffic class byte) on egress and ingress, as follows:</p> <dl> 
<dt>Ingress</dt> 
<dd>Copy TOS bits except for ECN CE (masked with <code>0xfe</code>) from inner to outer. Set ECN CE bit to <code>0</code>.</dd> 
<dt>Egress</dt> 
<dd>Use inner TOS bits with some change. If outer ECN CE bit is <code>1</code>, enable ECN CE bit on the inner.</dd>
</dl> <p>Note that the ECN friendly behavior violates RFC2893. This should be used in mutual agreement with the peer.</p> <h3>Security</h3>
<p>A malicious party may try to circumvent security filters by using tunnelled packets. For better protection, <code>gif</code> performs both martian and ingress filtering against the outer source address on egress. Note that martian/ingress filters are in no way complete. You may want to secure your node by using packet filters. Ingress filtering can break tunnel operation in an asymmetrically routed network. It can be turned off by <code>IFF_LINK2</code> bit.</p> <h3>Miscellaneous</h3>
<p>By default, <code>gif</code> tunnels may not be nested. This behavior may be modified at runtime by setting the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable <var>net.link.gif.max_nesting</var> to the desired level of nesting.</p> <h2>SEE ALSO</h2>
<p>gre(4), inet(4), inet6(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>R. Gilligan and E. Nordmark, Transition Mechanisms for IPv6 Hosts and Routers, <i>RFC2893</i>, <a href="http://tools.ietf.org/html/rfc2893">http://tools.ietf.org/html/rfc2893</a>, August 2000.</cite></p>
<p><cite>Sally Floyd, David L. Black, and K. K. Ramakrishnan, IPsec Interactions with ECN, December 1999, draft-ietf-ipsec-ecn-02.txt.</cite></p> <h2>HISTORY</h2>
<p>The <code>gif</code> device first appeared in the WIDE hydrangea IPv6 kit.</p> <h2>BUGS</h2>
<p>There are many tunnelling protocol specifications, all defined differently from each other. The <code>gif</code> device may not interoperate with peers which are based on different specifications, and are picky about outer header fields. For example, you cannot usually use <code>gif</code> to talk with IPsec devices that use IPsec tunnel mode.</p>
<p>If the outer protocol is IPv4, <code>gif</code> does not try to perform path MTU discovery for the encapsulated packet (DF bit is set to 0).</p>
<p>If the outer protocol is IPv6, path MTU discovery for encapsulated packets may affect communication over the interface. The first bigger-than-pmtu packet may be lost. To avoid the problem, you may want to set the interface MTU for <code>gif</code> to 1240 or smaller, when the outer header is IPv6 and the inner header is IPv4.</p>
<p>The <code>gif</code> device does not translate ICMP messages for the outer header into the inner header.</p>
<p>In the past, <code>gif</code> had a multi-destination behavior, configurable via <code>IFF_LINK0</code> flag. The behavior is obsolete and is no longer supported.</p>
