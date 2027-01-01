---
title: "ng_mppc(4)"
name: "ng_mppc"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_mppc/"
description: "ng_mppc – Microsoft MPPC/MPPE compression and encryption netgraph node type"
---

<p><code>ng_mppc</code> – Microsoft MPPC/MPPE compression and encryption netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_mppc.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mppc</code> node type implements the Microsoft Point-to-Point Compression (MPPC) and Microsoft Point-to-Point Encryption (MPPE) sub-protocols of the PPP protocol. These protocols are often used in conjunction with the Point-to-Point Tunneling Protocol (PPTP).</p>
<p>The node has two hooks, <code>comp</code> for compression and <code>decomp</code> for decompression. Typically one or both of these hooks would be connected to the ng_ppp(4) node type hook of the same name. Each direction of traffic flow is independent of the other.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>comp</var></dt> 
<dd>Connection to ng_ppp(4) <code>comp</code> hook. Incoming frames are compressed and/or encrypted, and sent back out the same hook.</dd> 
<dt><var>decomp</var></dt> 
<dd>Connection to ng_ppp(4) <code>decomp</code> hook. Incoming frames are decompressed and/or decrypted, and sent back out the same hook.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_MPPC_CONFIG_COMP</code></dt> 
<dd>This command resets and configures the node for a session in the outgoing traffic direction (i.e., for compression and/or encryption). This command takes a <code>struct ng_mppc_config</code> as an argument: <pre>/* Length of MPPE key */
#define MPPE_KEY_LEN      16

/* MPPC/MPPE PPP negotiation bits */
#define MPPC_BIT          0x00000001      /* mppc compression bits */
#define MPPE_40           0x00000020      /* use 40 bit key */
#define MPPE_56           0x00000080      /* use 56 bit key */
#define MPPE_128          0x00000040      /* use 128 bit key */
#define MPPE_BITS         0x000000e0      /* mppe encryption bits */
#define MPPE_STATELESS    0x01000000      /* use stateless mode */
#define MPPC_VALID_BITS   0x010000e1      /* possibly valid bits */

/* Configuration for a session */
struct ng_mppc_config {
    u_char    enable;                 /* enable */
    uint32_t  bits;                   /* config bits */
    u_char    startkey[MPPE_KEY_LEN]; /* start key */
};

    </pre> The <code>enabled</code> field enables traffic flow through the node. The <code>bits</code> field contains the bits as negotiated by the Compression Control Protocol (CCP) in PPP. The <code>startkey</code> is only necessary if MPPE was negotiated, and must be equal to the session start key as defined for MPPE. This key is based on the MS-CHAP credentials used at link authentication time.</dd> 
<dt><code>NGM_MPPC_CONFIG_DECOMP</code></dt> 
<dd>This command resets and configures the node for a session in the incoming traffic direction (i.e., for decompression and/or decryption). This command takes a <code>struct ng_mppc_config</code> as an argument.</dd> 
<dt><code>NGM_MPPC_RESETREQ</code></dt> 
<dd>This message contains no arguments, and is bi-directional. If an error is detected during decompression, this message is sent by the node to the originator of the <code>NGM_MPPC_CONFIG_DECOMP</code> message that initiated the session. The receiver should respond by sending a PPP CCP Reset-Request to the peer. <p>This message may also be received by this node type when a CCP Reset-Request is received by the local PPP entity. The node will respond by flushing its outgoing compression and encryption state so the remote side can resynchronize.</p> </dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when both hooks have been disconnected.</p> <h2>COMPILATION</h2>
<p>The kernel options <code>NETGRAPH_MPPC_COMPRESSION</code> and <code>NETGRAPH_MPPC_ENCRYPTION</code> are supplied to selectively compile in either or both capabilities. At least one of these must be defined, or else this node type is useless.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_ppp(4), ngctl(8)</p>
<p><cite>G. Pall, Microsoft Point-To-Point Compression (MPPC) Protocol, RFC 2118.</cite></p>
<p><cite>G. S. Pall and G. Zorn, Microsoft Point-To-Point Encryption (MPPE) Protocol, draft-ietf-pppext-mppe-04.txt.</cite></p>
<p><cite>K. Hamzeh, G. Pall, W. Verthein, J. Taarud, W. Little, and G. Zorn, Point-to-Point Tunneling Protocol (PPTP), RFC 2637.</cite></p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>In PPP, encryption should be handled by the Encryption Control Protocol (ECP) rather than CCP. However, Microsoft combined both compression and encryption into their ``compression'' algorithm, which is confusing.</p>
