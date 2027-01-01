---
title: "send(4)"
name: "send"
section: "4"
letter: "s"
url: "/docs/linux/man/4-send/"
description: "send – Kernel side support for Secure Neighbor Discovery (SeND)"
---

<p><code>send</code> – Kernel side support for Secure Neighbor Discovery (SeND)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netinet6/send.h&gt;
int
socket(PF_INET6, SOCK_RAW, IPPROTO_SEND);</code></pre><p>To load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>send_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>IPv6 nodes use the Neighbor Discovery Protocol (NDP) to discover other nodes on the link, to determine their link-layer addresses to find routers, and to maintain reachability information about the paths to active members. NDP is vulnerable to various attacks [RFC3756]. Secure Neighbor Discovery is a set of extensions to NDP that counter threats to NDP [RFC3971].</p>
<p>Kernel side support for SeND consists of a kernel module with hooks that divert relevant packets (Neighbor Solicitations, Neighbor Advertisements, Router Solicitations, Router Advertisements and Redirects) from the NDP stack, send them to user space on a dedicated socket and reinject them back for further processing. Hooks are triggered only if the <code>send</code> module is loaded.</p>
<p>The native SeND socket is similar to a raw IP socket, but with its own, internal pseudo-protocol (IPPROTO_SEND). Struct sockaddr_send is defined in <code>&lt;netinet6/send.h&gt;</code>. It defines the total length of the structure, the address family, packet's incoming or outgoing direction from the interface's point of view, and the interface index.</p> <pre>struct sockaddr_send {
        unsigned char           send_len;       /* total length */
        sa_family_t             send_family;    /* address family */
        int                     send_direction;
        int                     send_ifidx;
        char                    send_zero[8];
};</pre> <p>The address family is always <var>AF_INET6</var>. The <var>send_direction</var> variable denotes the direction of the packet from the interface's point of view and has either the value <code>SND_IN</code> or <code>SND_OUT</code>. The <var>send_ifidx</var> variable is the interface index of the receiving or sending interface. The <var>send_zero</var> variable is padding and must always be zero.</p>
<p>In case that no user space application is connected to the send socket, processing continues normally as if the module was not loaded.</p> <h2>INPUT HOOK</h2>
<p>The input hook is named after the input path of the incoming or outgoing NDP packets, on the way from the wire, through the nd6 stack, to user space. Relevant packets are identified by adding an mbuf_tag (see mbuf_tags(9)) to the mbuf(9), if the <code>send</code> module is loaded. It is then passed on to the kernel-userland interface for either cryptographic protection or validation by the SeND application. The hook takes an argument that describes the direction of the packet, both in case of incoming and outgoing packets. <code>SND_IN</code> is the direction of the incoming packets that are usually protected by the SeND options and then sent to user space for cryptographic validation. <code>SND_OUT</code> is the outgoing direction. It describes both reply and locally originated outgoing packets that are sent to user space for the addition of SeND options.</p> <h2>INCOMING PACKETS</h2>
<p>The incoming ND packet from the wire:</p> <pre>                                        kernelspace ( userspace
                                                    )
 incoming SeND/ND packet                            (
            |                                       )
            v                 ( SND_IN )            (
           icmp6_input() -&gt; send_input_hook ---&gt; send socket ----+
            :                                       )            |
            :             #                 #       (            |
   normal   :             #                 #       )            v
 processing :             #     send.ko     #       (    SeND application
    path    :             #                 #       )            |
            :             #                 #       (            |
            v                                       )            |
   icmp6/nd6_??_input() &lt;- protocol switch  &lt;--- send socket &lt;---+
            |         structure (IPPPROTO_SEND)     )
            |                ( SND_IN )             (
            v                                       )
 continue normal ND processing                      (</pre> <h2>OUTGOING PACKETS</h2>
<p>Outgoing ND packet (reply or locally triggered):</p> <pre>                                        kernelspace ( userspace
                                                    )
 nd6_na_input()                                     (
 +PACKET_TAG_ND_OUTGOING                            )
 |                                                  )
 |   outgoing packet                                (
 |          |                                       )
 |          v                                       (
 |   icmp6_redirect_output()                        )
 |   nd6_ns_output()                                (
 |   nd6_na_output()                                )
 |   +PACKET_TAG_ND_OUTGOING                        (
 |          |                                       )
 |          +-----------&lt;- rip6_output() &lt;----------)----- rtsol/rtadvd/..
 |          |              +PACKET_TAG_ND_OUTGOING  (
 |          v                                       )
 |       ip6_output()                               (
 |          |                                       )
 +--------&gt;-+                                       (
            |                                       )
            v                ( SND_OUT )            (
        nd6_output_lle() -&gt; send_input_hook ---&gt; send socket ----+
 -PACKET_TAG_ND_OUTGOING                            )            |
            :             #                 #       (            |
   normal   :             #                 #       )            v
 processing :             #     send.ko     #       (    SeND application
    path    :             #                 #       )            |
            :             #                 #       (            |
            v                                       )            |
    (*ifp-&gt;if_output)() &lt;- protocol switch  &lt;--- send socket &lt;---+
            |         structure (IPPPROTO_SEND)     )
            |                ( SND_OUT )            (
            v                                       )
 continue with normal packet output                 (</pre> <h2>ERRORS</h2>
<p>A socket operation may fail with one of the following errors returned:</p>
<dl> 
<dt>[<code>EEXIST</code>]</dt> 
<dd>Another user space SeND application is bound to the socket.</dd> 
<dt>[<code>ENOBUFS</code>]</dt> 
<dd>Shortage of space to receive the incoming (SeND-protected) or outgoing (SeND-validated) packet from the SeND application.</dd> 
<dt>[<code>ENOSYS</code>]</dt> 
<dd>A packet received from user space and passed to the NDP stack for further processing is neither Neighbor Solicitation, Neighbor Advertisement, Router Solicitation, Router Advertisement nor Redirect.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>Occurs if interface output routines fail to send the packet out of the interface.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2), <a href="/docs/linux/man/2-sendto/">sendto</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5)</p> <h2>HISTORY</h2>
<p>The <code>send</code> module first appeared in FreeBSD 9.0.</p> <h2>AUTHORS</h2>
<p>Ana Kukec &lt;<a href="mailto:anchie@FreeBSD.org">anchie@FreeBSD.org</a>&gt;, University of Zagreb</p> <h2>BUGS</h2>
<p>Due to the lack of NDP locking, it is currently not possible to unload the <code>send</code> module.</p>
