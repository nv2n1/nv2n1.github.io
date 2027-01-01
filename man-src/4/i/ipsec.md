---
title: "ipsec(4)"
name: "ipsec"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ipsec/"
description: "ipsec – Internet Protocol Security protocol"
---

<p><code>ipsec</code> – Internet Protocol Security protocol</p> <h2>SYNOPSIS</h2>
<p>options IPSEC options IPSEC_SUPPORT device crypto</p><pre><code>#include &lt;sys/types.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netipsec/ipsec.h&gt;
#include &lt;netipsec/ipsec6.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><code>ipsec</code> is a security protocol implemented within the Internet Protocol layer of the networking stack. <code>ipsec</code> is defined for both IPv4 and IPv6 (inet(4) and inet6(4)). <code>ipsec</code> is a set of protocols, ESP (for Encapsulating Security Payload) AH (for Authentication Header), and IPComp (for IP Payload Compression Protocol) that provide security services for IP datagrams. AH both authenticates and guarantees the integrity of an IP packet by attaching a cryptographic checksum computed using one-way hash functions. ESP, in addition, prevents unauthorized parties from reading the payload of an IP packet by also encrypting it. IPComp tries to increase communication performance by compressing IP payload, thus reducing the amount of data sent. This will help nodes on slow links but with enough computing power. <code>ipsec</code> operates in one of two modes: transport mode or tunnel mode. Transport mode is used to protect peer-to-peer communication between end nodes. Tunnel mode encapsulates IP packets within other IP packets and is designed for security gateways such as VPN endpoints.</p>
<p>System configuration requires the crypto(4) subsystem.</p>
<p>The packets can be passed to a virtual enc(4) interface, to perform packet filtering before outbound encryption and after decapsulation inbound.</p>
<p>To properly filter on the inner packets of an <code>ipsec</code> tunnel with firewalls, you can change the values of the following sysctls</p>
<table> <tr> <td><b>Name</b></td> <td>Default</td> <td>Enable</td> </tr> <tr> <td>net.inet.ipsec.filtertunnel</td> <td>0</td> <td>1</td> </tr> <tr> <td>net.inet6.ipsec6.filtertunnel</td> <td>0</td> <td>1</td> </tr>
</table> <h3>Kernel interface</h3>
<p><code>ipsec</code> is controlled by a key management and policy engine, that reside in the operating system kernel. Key management is the process of associating keys with security associations, also know as SAs. Policy management dictates when new security associations created or destroyed.</p>
<p>The key management engine can be accessed from userland by using <code>PF_KEY</code> sockets. The <code>PF_KEY</code> socket API is defined in RFC2367.</p>
<p>The policy engine is controlled by an extension to the <code>PF_KEY</code> API, <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) operations, and sysctl(3) interface. The kernel implements an extended version of the <code>PF_KEY</code> interface and allows the programmer to define IPsec policies which are similar to the per-packet filters. The <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) interface is used to define per-socket behavior, and sysctl(3) interface is used to define host-wide default behavior.</p>
<p>The kernel code does not implement a dynamic encryption key exchange protocol such as IKE (Internet Key Exchange). Key exchange protocols are beyond what is necessary in the kernel and should be implemented as daemon processes which call the <code>APIs.</code></p> <h3>Policy management</h3>
<p>IPsec policies can be managed in one of two ways, either by configuring per-socket policies using the <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) system calls, or by configuring kernel level packet filter-based policies using the <code>PF_KEY</code> interface, via the <a href="/docs/linux/man/8-setkey/">setkey</a>(8) you can define IPsec policies against packets using rules similar to packet filtering rules. Refer to <a href="/docs/linux/man/8-setkey/">setkey</a>(8) on how to use it.</p>
<p>Depending on the socket's address family, IPPROTO_IP or IPPROTO_IPV6 transport level and IP_IPSEC_POLICY or IPV6_IPSEC_POLICY socket options may be used to configure per-socket security policies. A properly-formed IPsec policy specification structure can be created using ipsec_set_policy(3) function and used as socket option value for the <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) call.</p>
<p>When setting policies using the <a href="/docs/linux/man/8-setkey/">setkey</a>(8) command, the “<code>default</code>” option instructs the system to use its default policy, as explained below, for processing packets. The following sysctl variables are available for configuring the system's IPsec behavior. The variables can have one of two values. A <code>1</code> means “<code>use</code>”, which means that if there is a security association then use it but if there is not then the packets are not processed by IPsec. The value <code>2</code> is synonymous with “<code>require</code>”, which requires that a security association must exist for the packets to move, and not be dropped. These terms are defined in ipsec_set_policy(8).</p>
<table> <tr> <td><b>Name</b></td> <td>Type</td> <td>Changeable</td> </tr> <tr> <td>net.inet.ipsec.esp_trans_deflev</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet.ipsec.esp_net_deflev</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet.ipsec.ah_trans_deflev</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet.ipsec.ah_net_deflev</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet6.ipsec6.esp_trans_deflev</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet6.ipsec6.esp_net_deflev</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet6.ipsec6.ah_trans_deflev</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet6.ipsec6.ah_net_deflev</td> <td>integer</td> <td>yes</td> </tr>
</table>
<p>If the kernel does not find a matching, system wide, policy then the default value is applied. The system wide default policy is specified by the following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables. <code>0</code> means “<code>discard</code>” which asks the kernel to drop the packet. <code>1</code> means “<code>none</code>”.</p>
<table> <tr> <td><b>Name</b></td> <td>Type</td> <td>Changeable</td> </tr> <tr> <td>net.inet.ipsec.def_policy</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet6.ipsec6.def_policy</td> <td>integer</td> <td>yes</td> </tr>
</table> <h3>Miscellaneous sysctl variables</h3>
<p>When the <code>ipsec</code> protocols are configured for use, all protocols are included in the system. To selectively enable/disable protocols, use <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p>
<table> <tr> <td><b>Name</b></td> <td>Default</td> </tr> <tr> <td>net.inet.esp.esp_enable</td> <td>On</td> </tr> <tr> <td>net.inet.ah.ah_enable</td> <td>On</td> </tr> <tr> <td>net.inet.ipcomp.ipcomp_enable</td> <td>On</td> </tr>
</table>
<p>In addition the following variables are accessible via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), for tweaking the kernel's IPsec behavior:</p>
<table> <tr> <td><b>Name</b></td> <td>Type</td> <td>Changeable</td> </tr> <tr> <td>net.inet.ipsec.ah_cleartos</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet.ipsec.ah_offsetmask</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet.ipsec.dfbit</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet.ipsec.ecn</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet.ipsec.debug</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet.ipsec.natt_cksum_policy</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet.ipsec.check_policy_history</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet6.ipsec6.ecn</td> <td>integer</td> <td>yes</td> </tr> <tr> <td>net.inet6.ipsec6.debug</td> <td>integer</td> <td>yes</td> </tr>
</table>
<p>The variables are interpreted as follows:</p>
<dl> 
<dt><code>ipsec.ah_cleartos</code></dt> 
<dd>If set to non-zero, the kernel clears the type-of-service field in the IPv4 header during AH authentication data computation. This variable is used to get current systems to inter-operate with devices that implement RFC1826 AH. It should be set to non-zero (clear the type-of-service field) for RFC2402 conformance.</dd> 
<dt><code>ipsec.ah_offsetmask</code></dt> 
<dd>During AH authentication data computation, the kernel will include a 16bit fragment offset field (including flag bits) in the IPv4 header, after computing logical AND with the variable. The variable is used for inter-operating with devices that implement RFC1826 AH. It should be set to zero (clear the fragment offset field during computation) for RFC2402 conformance.</dd> 
<dt><code>ipsec.dfbit</code></dt> 
<dd>This variable configures the kernel behavior on IPv4 IPsec tunnel encapsulation. If set to 0, the DF bit on the outer IPv4 header will be cleared while 1 means that the outer DF bit is set regardless from the inner DF bit and 2 indicates that the DF bit is copied from the inner header to the outer one. The variable is supplied to conform to RFC2401 chapter 6.1.</dd> 
<dt><code>ipsec.ecn</code></dt> 
<dd>If set to non-zero, IPv4 IPsec tunnel encapsulation/decapsulation behavior will be friendly to ECN (explicit congestion notification), as documented in <code>draft-ietf-ipsec-ecn-02.txt</code>. gif(4) talks more about the behavior.</dd> 
<dt><code>ipsec.debug</code></dt> 
<dd>If set to non-zero, debug messages will be generated via <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</dd> 
<dt><code>ipsec.natt_cksum_policy</code></dt> 
<dd>Controls how the kernel handles TCP and UDP checksums when ESP in UDP encapsulation is used for IPsec transport mode. If set to a non-zero value, the kernel fully recomputes checksums for inbound TCP segments and UDP datagrams after they are decapsulated and decrypted. If set to 0 and original addresses were configured for corresponding SA by the IKE daemon, the kernel incrementally recomputes checksums for inbound TCP segments and UDP datagrams. If addresses were not configured, the checksums are ignored.</dd> 
<dt><code>ipsec.check_policy_history</code></dt> 
<dd>Enables strict policy checking for inbound packets. By default, inbound security policies check that packets handled by IPsec have been decrypted and authenticated. If this variable is set to a non-zero value, each packet handled by IPsec is checked against the history of IPsec security associations. The IPsec security protocol, mode, and SA addresses must match.</dd>
</dl>
<p>Variables under the <code>net.inet6.ipsec6</code> tree have similar meanings to those described above.</p> <h2>PROTOCOLS</h2>
<p>The <code>ipsec</code> protocol acts as a plug-in to the inet(4) and inet6(4) protocols and therefore supports most of the protocols defined upon those IP-layer protocols. The icmp(4) and icmp6(4) protocols may behave differently with <code>ipsec</code> because <code>ipsec</code> can prevent icmp(4) or icmp6(4) routines from looking into the IP payload.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), ipsec_set_policy(3), crypto(4), enc(4), if_ipsec(4), icmp6(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ip6(4), <a href="/docs/linux/man/8-setkey/">setkey</a>(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p>
<p><cite>S. Kent and R. Atkinson, IP Authentication Header, RFC 2404.</cite></p>
<p><cite>S. Kent and R. Atkinson, IP Encapsulating Security Payload (ESP), RFC 2406.</cite></p> <h2>STANDARDS</h2>
<p><cite>Daniel L. McDonald, Craig Metz, and Bao G. Phan, PF_KEY Key Management API, Version 2, RFC, 2367.</cite></p>
<p><cite>D. L. McDonald, A Simple IP Security API Extension to BSD Sockets, internet draft, draft-mcdonald-simple-ipsec-api-03.txt, work in progress material.</cite></p> <h2>HISTORY</h2>
<p>The original <code>ipsec</code> implementation appeared in the WIDE/KAME IPv6/IPsec stack.</p>
<p>For FreeBSD 5.0 a fully locked IPsec implementation called fast_ipsec was brought in. The protocols drew heavily on the OpenBSD implementation of the IPsec protocols. The policy management code was derived from the KAME implementation found in their IPsec protocols. The fast_ipsec implementation lacked ip6(4) support but made use of the crypto(4) subsystem.</p>
<p>For FreeBSD 7.0 ip6(4) support was added to fast_ipsec. After this the old KAME IPsec implementation was dropped and fast_ipsec became what now is the only <code>ipsec</code> implementation in FreeBSD.</p> <h2>BUGS</h2>
<p>There is no single standard for the policy engine API, so the policy engine API described herein is just for this implementation.</p>
<p>AH and tunnel mode encapsulation may not work as you might expect. If you configure inbound “require” policy with an AH tunnel or any IPsec encapsulating policy with AH (like “<code>esp/tunnel/A-B/use ah/transport/A-B/require</code>”), tunnelled packets will be rejected. This is because the policy check is enforced on the inner packet on reception, and AH authenticates encapsulating (outer) packet, not the encapsulated (inner) packet (so for the receiving kernel there is no sign of authenticity). The issue will be solved when we revamp our policy engine to keep all the packet decapsulation history.</p>
<p>When a large database of security associations or policies is present in the kernel the <code>SADB_DUMP</code> and <code>SADB_SPDDUMP</code> operations on <code>PF_KEY</code> sockets may fail due to lack of space. Increasing the socket buffer size may alleviate this problem.</p>
<p>The IPcomp protocol may occasionally error because of <a href="/docs/linux/man/3-zlib/">zlib</a>(3) problems.</p>
<p>This documentation needs more review.</p>
