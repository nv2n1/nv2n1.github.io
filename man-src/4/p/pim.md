---
title: "pim(4)"
name: "pim"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pim/"
description: "pim – Protocol Independent Multicast"
---

<p><code>pim</code> – Protocol Independent Multicast</p> <h2>SYNOPSIS</h2>
<p>options MROUTING</p><pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netinet/ip_mroute.h&gt;
#include &lt;netinet/pim.h&gt;
int
getsockopt(int s, IPPROTO_IP, MRT_PIM, void *optval, socklen_t *optlen);
int
setsockopt(int s, IPPROTO_IP, MRT_PIM, const void *optval, socklen_t optlen);
int
getsockopt(int s, IPPROTO_IPV6, MRT6_PIM, void *optval, socklen_t *optlen);
int
setsockopt(int s, IPPROTO_IPV6, MRT6_PIM, const void *optval, socklen_t optlen);</code></pre><h2>DESCRIPTION</h2>
<p>PIM is the common name for two multicast routing protocols: Protocol Independent Multicast - Sparse Mode (PIM-SM) and Protocol Independent Multicast - Dense Mode (PIM-DM).</p>
<p>PIM-SM is a multicast routing protocol that can use the underlying unicast routing information base or a separate multicast-capable routing information base. It builds unidirectional shared trees rooted at a Rendezvous Point (RP) per group, and optionally creates shortest-path trees per source.</p>
<p>PIM-DM is a multicast routing protocol that uses the underlying unicast routing information base to flood multicast datagrams to all multicast routers. Prune messages are used to prevent future datagrams from propagating to routers with no group membership information.</p>
<p>Both PIM-SM and PIM-DM are fairly complex protocols, though PIM-SM is much more complex. To enable PIM-SM or PIM-DM multicast routing in a router, the user must enable multicast routing and PIM processing in the kernel (see SYNOPSIS about the kernel configuration options), and must run a PIM-SM or PIM-DM capable user-level process. From developer's point of view, the programming guide described in the Programming Guide section should be used to control the PIM processing in the kernel.</p> <h3>Programming Guide</h3>
<p>After a multicast routing socket is open and multicast forwarding is enabled in the kernel (see multicast(4)), one of the following socket options should be used to enable or disable PIM processing in the kernel. Note that those options require certain privilege (i.e., root privilege):</p> <pre>/* IPv4 */
int v = 1;        /* 1 to enable, or 0 to disable */
setsockopt(mrouter_s4, IPPROTO_IP, MRT_PIM, (void *)&amp;v, sizeof(v));</pre> <pre>/* IPv6 */
int v = 1;        /* 1 to enable, or 0 to disable */
setsockopt(mrouter_s6, IPPROTO_IPV6, MRT6_PIM, (void *)&amp;v, sizeof(v));</pre> <p>After PIM processing is enabled, the multicast-capable interfaces should be added (see multicast(4)). In case of PIM-SM, the PIM-Register virtual interface must be added as well. This can be accomplished by using the following options:</p> <pre>/* IPv4 */
struct vifctl vc;
memset(&amp;vc, 0, sizeof(vc));
/* Assign all vifctl fields as appropriate */
...
if (is_pim_register_vif)
    vc.vifc_flags |= VIFF_REGISTER;
setsockopt(mrouter_s4, IPPROTO_IP, MRT_ADD_VIF, (void *)&amp;vc,
           sizeof(vc));</pre> <pre>/* IPv6 */
struct mif6ctl mc;
memset(&amp;mc, 0, sizeof(mc));
/* Assign all mif6ctl fields as appropriate */
...
if (is_pim_register_vif)
    mc.mif6c_flags |= MIFF_REGISTER;
setsockopt(mrouter_s6, IPPROTO_IPV6, MRT6_ADD_MIF, (void *)&amp;mc,
           sizeof(mc));</pre> <p>Sending or receiving of PIM packets can be accomplished by opening first a “raw socket” (see <a href="/docs/linux/man/2-socket/">socket</a>(2)), with protocol value of <code>IPPROTO_PIM</code>:</p> <pre>/* IPv4 */
int pim_s4;
pim_s4 = socket(AF_INET, SOCK_RAW, IPPROTO_PIM);</pre> <pre>/* IPv6 */
int pim_s6;
pim_s6 = socket(AF_INET6, SOCK_RAW, IPPROTO_PIM);</pre> <p>Then, the following system calls can be used to send or receive PIM packets: <a href="/docs/linux/man/2-sendto/">sendto</a>(2), <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2), <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2), <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2), <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2), <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2), <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2), <a href="/docs/linux/man/2-sendto/">sendto</a>(2), <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ip(4), multicast(4)</p> <h2>STANDARDS</h2>
<p>The PIM-SM protocol is specified in RFC 2362 (to be replaced by draft-ietf-pim-sm-v2-new-*). The PIM-DM protocol is specified in draft-ietf-pim-dm-new-v2-*).</p> <h2>AUTHORS</h2>
<p>The original IPv4 PIM kernel support for IRIX and SunOS-4.x was implemented by Ahmed Helmy (USC and SGI). Later the code was ported to various BSD flavors and modified by George Edmond Eddy (Rusty) (ISI), Hitoshi Asaeda (WIDE Project), and Pavlin Radoslavov (USC/ISI and ICSI). The IPv6 PIM kernel support was implemented by the KAME project (http://www.kame.net), and was based on the IPv4 PIM kernel support.</p>
<p>This manual page was written by Pavlin Radoslavov (ICSI).</p>
