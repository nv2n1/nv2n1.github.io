---
title: "ng_async(4)"
name: "ng_async"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_async/"
description: "ng_async – asynchronous framing netgraph node type"
---

<p><code>ng_async</code> – asynchronous framing netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_async.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>async</code> node type performs conversion between synchronous frames and asynchronous frames, as defined for the PPP protocol in RFC 1662. Asynchronous framing uses flag bytes and octet-stuffing to simulate a frame oriented connection over an octet-oriented asynchronous serial line.</p>
<p>The node transmits and receives asynchronous data on the <code>async</code> hook. Mbuf boundaries of incoming data are ignored. Once a complete packet has been received, it is decoded and stripped of all framing bytes, and transmitted out the <code>sync</code> hook as a single frame.</p>
<p>Synchronous frames are transmitted and received on the <code>sync</code> hook. Packets received on this hook are encoded as asynchronous frames and sent out on <code>async</code>. Received packets should start with the address and control fields, or the PPP protocol field if address and control field compression is employed, and contain no checksum field. If the first four bytes are <code>0xff 0x03 0xc0 0x21</code> (an LCP protocol frame) then complete control character escaping is enabled for that frame (in PPP, LCP packets are always sent with no address and control field compression and all control characters escaped).</p>
<p>This node supports “flag sharing” for packets transmitted on <code>async</code>. This is an optimization where the trailing flag byte of one frame is shared with the opening flag byte of the next. Flag sharing between frames is disabled after one second of transmit idle time.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>async</var></dt> 
<dd>Asynchronous connection. Typically this hook would be connected to a ng_tty(4) node, which handles transmission of serial data over a tty device.</dd> 
<dt><var>sync</var></dt> 
<dd>Synchronous connection. This hook sends and receives synchronous frames. For PPP, these frames should contain address, control, and protocol fields, but no checksum field. Typically this hook would be connected to an individual link hook of a ng_ppp(4) type node.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_ASYNC_CMD_SET_CONFIG</code> (<code>setconfig</code>)</dt> 
<dd>Sets the node configuration, which is described by a <code>struct ng_async_cfg</code>: <pre>struct ng_async_cfg {
	u_char    enabled;  /* Turn encoding on/off */
	uint16_t  amru;     /* Max receive async frame length */
	uint16_t  smru;     /* Max receive sync frame length */
	uint32_t  accm;     /* ACCM encoding */
};</pre> The <code>enabled</code> field enables or disables all encoding/decoding functions (default disabled). When disabled, the node operates in simple “pass through” mode. The <code>amru</code> and <code>smru</code> fields are the asynchronous and synchronous MRU (maximum receive unit) values, respectively. These both default to 1600; note that the async MRU applies to the incoming frame length after asynchronous decoding. The <code>accm</code> field is the asynchronous character control map, which controls the escaping of characters 0x00 thorough 0x1f (default 0xffffffff).</dd> 
<dt><code>NGM_ASYNC_CMD_GET_CONFIG</code> (<code>getconfig</code>)</dt> 
<dd>This command returns the current configuration structure.</dd> 
<dt><code>NGM_ASYNC_CMD_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>This command returns a <code>struct ng_async_stat</code> containing node statistics for packet, octet, and error counts.</dd> 
<dt><code>NGM_ASYNC_CMD_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>Clears the node statistics.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_ppp(4), ng_tty(4), ngctl(8)</p>
<p><cite>W. Simpson, PPP in HDLC-link Framing, RFC 1662.</cite></p>
<p><cite>W. Simpson, The Point-to-Point Protocol (PPP), RFC 1661.</cite></p> <h2>HISTORY</h2>
<p>The <code>ng_async</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p>
