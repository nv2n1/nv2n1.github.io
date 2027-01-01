---
title: "ng_pred1(4)"
name: "ng_pred1"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_pred1/"
description: "ng_pred1 – Predictor-1 PPP compression (RFC 1978) netgraph node type"
---

<p><code>ng_pred1</code> – Predictor-1 PPP compression (RFC 1978) netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_pred1.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pred1</code> node type implements the Predictor-1 sub-protocols of the Compression Control Protocol (CCP).</p>
<p>The node has two hooks, <var>comp</var> for compression and <var>decomp</var> for decompression. Only one of them can be connected at the same time, specifying node's operation mode. Typically that hooks would be connected to the ng_ppp(4) node type hook of the same name.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>

<dl> 
<dt><var>comp</var></dt> 
<dd>Connection to ng_ppp(4) <var>compress</var> hook. Incoming frames are compressed and sent back out the same hook.</dd> 
<dt><var>decomp</var></dt> 
<dd>Connection to ng_ppp(4) <var>decompress</var> hook. Incoming frames are decompressed and sent back out the same hook.</dd>
</dl>
<p>Only one hook can be connected at the same time, specifying node's operation mode.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_PRED1_CONFIG</code> (<code>config</code>)</dt> 
<dd>This command resets and configures the node for a session (i.e., for compression or decompression). This command takes a <var>struct ng_pred1_config</var> as an argument: <pre>struct ng_pred1_config {
	u_char		enable;			/* node enabled */
};</pre> The <var>enable</var> field enables traffic flow through the node.</dd> 
<dt><code>NGM_PRED1_RESETREQ</code> (<code>resetreq</code>)</dt> 
<dd>This message contains no arguments, and is bi-directional. If an error is detected during decompression, this message is sent by the node to the originator of the <code>NGM_PRED1_CONFIG</code> message that initiated the session. The receiver should respond by sending a PPP CCP Reset-Request to the peer. <p>This message may also be received by this node type when a CCP Reset-Request or Reset-Ack is received by the local PPP entity. The node will respond by flushing its compression state so the sides can resynchronize.</p> </dd> 
<dt><code>NGM_PRED1_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>This control message obtains statistics for a given hook. The statistics are returned in <var>struct ng_pred1_stats</var>: <pre>struct ng_pred1_stats {
	uint64_t	FramesPlain;
	uint64_t	FramesComp;
	uint64_t	FramesUncomp;
	uint64_t	InOctets;
	uint64_t	OutOctets;
	uint64_t	Errors;
};</pre> </dd> 
<dt><code>NGM_PRED1_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>This control message clears statistics for a given hook.</dd> 
<dt><code>NGM_PRED1_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>This control message obtains and clears statistics for a given hook.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when hook have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_ppp(4), ngctl(8)</p>
<p><cite>D. Rand, PPP Predictor Compression Protocol, RFC 1978.</cite></p>
<p><cite>W. Simpson, The Point-to-Point Protocol (PPP), RFC 1661.</cite></p> <h2>AUTHORS</h2>
<p>Alexander Motin &lt;<a href="mailto:mav@alkar.net">mav@alkar.net</a>&gt;</p> <h2>BUGS</h2>
<p>Due to nature of netgraph PPP implementation there are possible race conditions between data packet and ResetAck CCP packet in case of packet loss. As result, packet loss can produce bigger performance degradation than supposed by protocol.</p>
