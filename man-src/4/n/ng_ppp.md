---
title: "ng_ppp(4)"
name: "ng_ppp"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_ppp/"
description: "ng_ppp – PPP protocol netgraph node type"
---

<p><code>ng_ppp</code> – PPP protocol netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_ppp.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ppp</code> node type performs multiplexing for the PPP protocol. It handles only packets that contain data, and forwards protocol negotiation and control packets to a separate controlling entity (e.g., a user-land daemon). This approach combines the fast dispatch of kernel implementations with the configuration flexibility of a user-land implementations. The PPP node type directly supports multi-link PPP, Van Jacobson compression, PPP compression, PPP encryption, and the IP, IPX, and AppleTalk protocols. A single PPP node corresponds to one PPP multi-link bundle.</p>
<p>There is a separate hook for each PPP link in the bundle, plus several hooks corresponding to the directly supported protocols. For compression and encryption, separate attached nodes are required to do the actual work. The node type used will of course depend on the algorithm negotiated. There is also a <code>bypass</code> hook which is used to handle any protocol not directly supported by the node. This includes all of the control protocols: LCP, IPCP, CCP, etc. Typically this node is connected to a user-land daemon via a ng_socket(4) type node.</p> <h2>ENABLING FUNCTIONALITY</h2>
<p>In general, the PPP node enables a specific link or functionality when (a) a <code>NGM_PPP_SET_CONFIG</code> message has been received which enables it, and (b) the corresponding hook(s) are connected. This allows the controlling entity to use either method (a) or (b) (or both) to control the node's behavior. When a link is connected but disabled, traffic can still flow on the link via the <code>bypass</code> hook (see below).</p> <h2>LINK HOOKS</h2>
<p>During normal operation, the individual PPP links are connected to hooks <code>link0</code>, <code>link1</code>, etc. Up to <code>NG_PPP_MAX_LINKS</code> links are supported. These device-independent hooks transmit and receive full PPP frames, which include the PPP protocol, address, control, and information fields, but no checksum or other link-specific fields.</p>
<p>On outgoing frames, when protocol compression has been enabled and the protocol number is suitable for compression, the protocol field will be compressed (i.e., sent as one byte instead of two). Either compressed or uncompressed protocol fields are accepted on incoming frames. Similarly, if address and control field compression has been enabled for the link, the address and control fields will be omitted (except for LCP frames as required by the standards). Incoming frames have the address and control fields stripped automatically if present.</p>
<p>Since all negotiation is handled outside the PPP node, the links should not be connected and enabled until the corresponding link has reached the network phase (i.e., LCP negotiation and authentication have completed successfully) and the PPP node has been informed of the link parameters via the <code>NGM_PPP_LINK_CONFIG</code> message.</p>
<p>When a link is connected but disabled, all received frames are forwarded directly out the <code>bypass</code> hook, and conversely, frames may be transmitted via the <code>bypass</code> hook as well. This mode is appropriate for the link authentication phase. As soon as the link is enabled, the PPP node will begin processing frames received on the link.</p> <h2>COMPRESSION AND ENCRYPTION</h2>
<p>Compression is supported via two hooks, <code>compress</code> and <code>decompress</code>. Compression and decompression can be enabled by toggling the <var>enableCompression</var> and <var>enableDecompression</var> fields of the node configuration structure. (See below.) If <var>enableCompression</var> is set to <code>NG_PPP_COMPRESS_SIMPLE</code>, then all outgoing frames are sent to the <code>compress</code> hook and all packets received on this hook are expected to be compressed, so the COMPD tag is put on them unconditionally. If <var>enableCompression</var> is set to <code>NG_PPP_COMPRESS_FULL</code>, then packets received on the <code>compress</code> hook are resent as is. The compressor node should put the tag, if the packet was compressed. If <var>enableDecompression</var> is set to <code>NG_PPP_DECOMPRESS_SIMPLE</code>, then the node will sent to the <code>decompress</code> hook only those frames, that are marked with the COMPD tag. If <var>enableDecompression</var> is set to <code>NG_PPP_DECOMPRESS_FULL</code>, then the node will sent all incoming packets to the <code>decompress</code> hook. Compression and decompression can be completely disabled by setting the <var>enableCompression</var> and <var>enableDecompression</var> fields to the <code>NG_PPP_COMPRESS_NONE</code> and <code>NG_PPP_DECOMPRESS_NONE</code>, respectively.</p>
<p>Encryption works exactly analogously via the <code>encrypt</code> and <code>decrypt</code> nodes. Data is always compressed before being encrypted, and decrypted before being decompressed.</p>
<p>Only bundle-level compression and encryption is directly supported; link-level compression and encryption can be handled transparently by downstream nodes.</p> <h2>VAN JACOBSON COMPRESSION</h2>
<p>When all of the <code>vjc_ip</code>, <code>vjc_vjcomp</code>, <code>vjc_vjuncomp</code>, and <code>vjc_vjip</code> hooks are connected, and the corresponding configuration flag is enabled, Van Jacobson compression and/or decompression will become active. Normally these hooks connect to the corresponding hooks of a single ng_vjc(4) node. The PPP node is compatible with the “pass through” modes of the ng_vjc(4) node type.</p> <h2>BYPASS HOOK</h2>
<p>When a frame is received on a link with an unsupported protocol, or a protocol which is disabled or for which the corresponding hook is unconnected, the PPP node forwards the frame out the <code>bypass</code> hook, prepended with a four byte prefix. This first two bytes of the prefix indicate the link number on which the frame was received (in network order). For such frames received over the bundle (i.e., encapsulated in the multi-link protocol), the special link number <code>NG_PPP_BUNDLE_LINKNUM</code> is used. After the two byte link number is the two byte PPP protocol number (also in network order). The PPP protocol number is two bytes long even if the original frame was protocol compressed.</p>
<p>Conversely, any data written to the <code>bypass</code> hook is assumed to be in this same format. The four byte header is stripped off, the PPP protocol number is prepended (possibly compressed), and the frame is delivered over the desired link. If the link number is <code>NG_PPP_BUNDLE_LINKNUM</code> the frame will be delivered over the multi-link bundle; or, if multi-link is disabled, over the (single) PPP link.</p>
<p>Typically when the controlling entity receives an unexpected packet on the <code>bypass</code> hook it responds either by dropping the frame (if it is not ready for the protocol) or with an LCP protocol reject (if it does not recognize or expect the protocol).</p> <h2>MULTILINK OPERATION</h2>
<p>To enable multi-link PPP, the corresponding configuration flag must be set and at least one link connected. The PPP node will not allow more than one link to be connected if multi-link is not enabled, nor will it allow certain multi-link settings to be changed while multi-link operation is active (e.g., short sequence number header format).</p>
<p>Since packets are sent as fragments across multiple individual links, it is important that when a link goes down the PPP node is notified immediately, either by disconnecting the corresponding hook or disabling the link via the <code>NGM_PPP_SET_CONFIG</code> control message.</p>
<p>Each link has configuration parameters for latency (specified in milliseconds) and bandwidth (specified in tens of bytes per second). The PPP node can be configured for <i>round-robin</i> or <i>optimized</i> packet delivery.</p>
<p>When configured for round-robin delivery, the latency and bandwidth values are ignored and the PPP node simply sends each frame as a single fragment, alternating frames across all the links in the bundle. This scheme has the advantage that even if one link fails silently, some packets will still get through. It has the disadvantage of sub-optimal overall bundle latency, which is important for interactive response time, and sub-optimal overall bundle bandwidth when links with different bandwidths exist in the same bundle.</p>
<p>When configured for optimal delivery, the PPP node distributes the packet across the links in a way that minimizes the time it takes for the completed packet to be received by the far end. This involves taking into account each link's latency, bandwidth, and current queue length. Therefore these numbers should be configured as accurately as possible. The algorithm does require some computation, so may not be appropriate for very slow machines and/or very fast links.</p>
<p>As a special case, if all links have identical latency and bandwidth, then the above algorithm is disabled (because it is unnecessary) and the PPP node simply fragments frames into equal sized portions across all of the links.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>link&lt;N&gt;</var></dt> 
<dd>Individual PPP link number <code>&lt;N&gt;</code></dd> 
<dt><var>compress</var></dt> 
<dd>Connection to compression engine</dd> 
<dt><var>decompress</var></dt> 
<dd>Connection to decompression engine</dd> 
<dt><var>encrypt</var></dt> 
<dd>Connection to encryption engine</dd> 
<dt><var>decrypt</var></dt> 
<dd>Connection to decryption engine</dd> 
<dt><var>vjc_ip</var></dt> 
<dd>Connection to ng_vjc(4) <code>ip</code> hook</dd> 
<dt><var>vjc_vjcomp</var></dt> 
<dd>Connection to ng_vjc(4) <code>vjcomp</code> hook</dd> 
<dt><var>vjc_vjuncomp</var></dt> 
<dd>Connection to ng_vjc(4) <code>vjuncomp</code> hook</dd> 
<dt><var>vjc_vjip</var></dt> 
<dd>Connection to ng_vjc(4) <code>vjip</code> hook</dd> 
<dt><var>inet</var></dt> 
<dd>IP packet data</dd> 
<dt><var>ipv6</var></dt> 
<dd>IPv6 packet data</dd> 
<dt><var>atalk</var></dt> 
<dd>AppleTalk packet data</dd> 
<dt><var>ipx</var></dt> 
<dd>IPX packet data</dd> 
<dt><var>bypass</var></dt> 
<dd>Bypass hook; frames have a four byte header consisting of a link number and a PPP protocol number.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_PPP_SET_CONFIG</code> (<code>setconfig</code>)</dt> 
<dd>This command configures all aspects of the node. This includes enabling multi-link PPP, encryption, compression, Van Jacobson compression, and IP, IPv6, AppleTalk, and IPX packet delivery. It includes per-link configuration, including enabling the link, setting latency and bandwidth parameters, and enabling protocol field compression. Note that no link or functionality is active until the corresponding hook is also connected. This command takes a <code>struct ng_ppp_node_conf</code> as an argument: <pre>/* Per-link config structure */
struct ng_ppp_link_conf {
  u_char    enableLink;     /* enable this link */
  u_char    enableProtoComp;/* enable protocol field compression */
  u_char    enableACFComp;  /* enable addr/ctrl field compression */
  uint16_t  mru;            /* peer MRU */
  uint32_t  latency;        /* link latency (in milliseconds) */
  uint32_t  bandwidth;      /* link bandwidth (in bytes/sec/10) */
};

/* Bundle config structure */
struct ng_ppp_bund_conf {
  uint16_t  mrru;                   /* multilink peer MRRU */
  u_char    enableMultilink;        /* enable multilink */
  u_char    recvShortSeq;           /* recv multilink short seq # */
  u_char    xmitShortSeq;           /* xmit multilink short seq # */
  u_char    enableRoundRobin;       /* xmit whole packets */
  u_char    enableIP;               /* enable IP data flow */
  u_char    enableIPv6;             /* enable IPv6 data flow */
  u_char    enableAtalk;            /* enable AppleTalk data flow */
  u_char    enableIPX;              /* enable IPX data flow */
  u_char    enableCompression;      /* enable PPP compression */
  u_char    enableDecompression;    /* enable PPP decompression */
  u_char    enableEncryption;       /* enable PPP encryption */
  u_char    enableDecryption;       /* enable PPP decryption */
  u_char    enableVJCompression;    /* enable VJ compression */
  u_char    enableVJDecompression;  /* enable VJ decompression */
};

struct ng_ppp_node_conf {
  struct ng_ppp_bund_conf   bund;
  struct ng_ppp_link_conf   links[NG_PPP_MAX_LINKS];
};</pre> </dd> 
<dt><code>NGM_PPP_GET_CONFIG</code> (<code>getconfig</code>)</dt> 
<dd>Returns the current configuration as a <code>struct ng_ppp_node_conf</code>.</dd> 
<dt><code>NGM_PPP_GET_LINK_STATS</code> (<code>getstats</code>)</dt> 
<dd>This command takes a two byte link number as an argument and returns a <code>struct ng_ppp_link_stat</code> containing statistics for the corresponding link. Here <code>NG_PPP_BUNDLE_LINKNUM</code> is a valid link number corresponding to the multi-link bundle.</dd> 
<dt><code>NGM_PPP_GET_LINK_STATS64</code> (<code>getstats64</code>)</dt> 
<dd>Same as NGM_PPP_GET_LINK_STATS but returns <code>struct ng_ppp_link_stat64</code> containing 64bit counters.</dd> 
<dt><code>NGM_PPP_CLR_LINK_STATS</code> (<code>clrstats</code>)</dt> 
<dd>This command takes a two byte link number as an argument and clears the statistics for that link.</dd> 
<dt><code>NGM_PPP_GETCLR_LINK_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>Same as <code>NGM_PPP_GET_LINK_STATS</code>, but also atomically clears the statistics as well.</dd> 
<dt><code>NGM_PPP_GETCLR_LINK_STATS64</code> (<code>getclrstats64</code>)</dt> 
<dd>Same as NGM_PPP_GETCLR_LINK_STATS but returns <code>struct ng_ppp_link_stat64</code> containing 64bit counters.</dd>
</dl>
<p>This node type also accepts the control messages accepted by the ng_vjc(4) node type. When received, these messages are simply forwarded to the adjacent ng_vjc(4) node, if any. This is particularly useful when the individual PPP links are able to generate <code>NGM_VJC_RECV_ERROR</code> messages (see ng_vjc(4) for a description).</p> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_async(4), ng_iface(4), ng_mppc(4), ng_pppoe(4), ng_vjc(4), ngctl(8)</p>
<p><cite>W. Simpson, The Point-to-Point Protocol (PPP), RFC 1661.</cite></p>
<p><cite>K. Sklower, B. Lloyd, G. McGregor, D. Carr, and T. Coradetti, The PPP Multilink Protocol (MP), RFC 1990.</cite></p> <h2>HISTORY</h2>
<p>The <code>ng_ppp</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p>
