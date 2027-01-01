---
title: "ng_vjc(4)"
name: "ng_vjc"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_vjc/"
description: "ng_vjc – Van Jacobson compression netgraph node type"
---

<p><code>ng_vjc</code> – Van Jacobson compression netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netinet/in_systm.h&gt;
#include &lt;netinet/ip.h&gt;
#include &lt;net/slcompress.h&gt;
#include &lt;netgraph/ng_vjc.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>vjc</code> node type performs Van Jacobson compression, which is used over PPP, SLIP, and other point-to-point IP connections to compress TCP packet headers. The <code>ip</code> hook represents the uncompressed side of the node, while the <code>vjcomp</code>, <code>vjuncomp</code>, and <code>vjip</code> hooks represent the compressed side of the node. Packets received on the <code>ip</code> will be compressed or passed through as appropriate. Packets received on the other three hooks will be uncompressed as appropriate. This node also supports “always pass through” mode in either direction.</p>
<p>Van Jacobson compression only applies to TCP packets. Only “normal” (i.e., common case) TCP packets are actually compressed. These are output on the <code>vjcomp</code> hook. Other TCP packets are run through the state machine but not compressed; these appear on the <code>vjuncomp</code> hook. Other non-TCP IP packets are forwarded unchanged to <code>vjip</code>.</p>
<p>When connecting to a ng_ppp(4) node, the <code>ip</code>, <code>vjuncomp</code>, <code>vjcomp</code>, and <code>vjip</code> hooks should be connected to the ng_ppp(4) node's <code>vjc_ip</code>, <code>vjc_vjcomp</code>, <code>vjc_vjuncomp</code>, and <code>vjc_ip</code> hooks, respectively.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>ip</var></dt> 
<dd>Upstream (uncompressed) IP packets.</dd> 
<dt><var>vjcomp</var></dt> 
<dd>Downstream compressed TCP packets.</dd> 
<dt><var>vjuncomp</var></dt> 
<dd>Downstream uncompressed TCP packets.</dd> 
<dt><var>vjip</var></dt> 
<dd>Downstream uncompressed IP packets.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_VJC_SET_CONFIG</code> (<code>setconfig</code>)</dt> 
<dd>This command resets the compression state and configures it according to the supplied <code>struct ngm_vjc_config</code> argument. This structure contains the following fields: <pre>struct ngm_vjc_config {
  u_char   enableComp;    /* Enable compression */
  u_char   enableDecomp;  /* Enable decompression */
  u_char   maxChannel;    /* Number of outgoing channels - 1 */
  u_char   compressCID;   /* OK to compress outgoing CID's */
};</pre> <p>When <code>enableComp</code> is set to zero, all packets received on the <code>ip</code> hook are forwarded unchanged out the <code>vjip</code> hook. Similarly, when <code>enableDecomp</code> is set to zero, all packets received on the <code>vjip</code> hook are forwarded unchanged out the <code>ip</code> hook, and packets are not accepted on the <code>vjcomp</code> and <code>vjuncomp</code> hooks. When a node is first created, both compression and decompression are disabled and the node is therefore operating in bi-directional “pass through” mode.</p> <p>When enabling compression, <code>maxChannel</code> should be set to the number of outgoing compression channels minus one, and is a value between 3 and 15, inclusive. The <code>compressCID</code> field indicates whether it is OK to compress the CID header field for outgoing compressed TCP packets. This value should be zero unless either (a) it is not possible for an outgoing frame to be lost, or (b) lost frames can be reliably detected and immediately reported to the peer's decompression engine (see <code>NGM_VJC_RECV_ERROR</code> below).</p> </dd> 
<dt><code>NGM_VJC_GET_STATE</code> (<code>getstate</code>)</dt> 
<dd>This command returns the node's current state described by the <code>struct slcompress</code> structure, which is defined in <code>&lt;net/slcompress.h&gt;</code>.</dd> 
<dt><code>NGM_VJC_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>Clears the node statistics counters. Statistics are also cleared whenever the <code>enableComp</code> or <code>enableDecomp</code> fields are changed from zero to one by a <code>NGM_VJC_SET_CONFIG</code> control message.</dd> 
<dt><code>NGM_VJC_RECV_ERROR</code> (<code>recverror</code>)</dt> 
<dd>When the peer has CID header field compression enabled, this message must be sent to the local <code>vjc</code> node immediately after detecting that a received frame has been lost, due to a bad checksum or for any other reason. Failing to do this can result in corrupted TCP stream data.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_iface(4), ng_ppp(4), ngctl(8)</p>
<p><cite>V. Jacobson, Compressing TCP/IP Headers, RFC 1144.</cite></p>
<p><cite>G. McGregor, The PPP Internet Control Protocol (IPCP), RFC 1332.</cite></p> <h2>HISTORY</h2>
<p>The <code>ng_vjc</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>As the initialization routine in the kernel implementation of Van Jacobson compression initializes both compression and decompression at once, this node does not allow compression and decompression to be enabled in separate operations. In order to enable one when the other is already enabled, first both must be disabled, then both enabled. This of course resets the node state. This restriction may be lifted in a later version.</p>
<p>When built as a loadable kernel module, this module includes the file net/slcompress.c. Although loading the module should fail if net/slcompress.c already exists in the kernel, currently it does not, and the duplicate copies of the file do not interfere. However, this may change in the future.</p>
