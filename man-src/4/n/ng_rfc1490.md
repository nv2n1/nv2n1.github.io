---
title: "ng_rfc1490(4)"
name: "ng_rfc1490"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_rfc1490/"
description: "ng_rfc1490 – RFC 1490 netgraph node type"
---

<p><code>ng_rfc1490</code> – RFC 1490 netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_rfc1490.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>rfc1490</code> node type performs protocol encapsulation, de-encapsulation, and multiplexing according to RFC 1490 (which has since been updated by RFC 2427). This particular type of encapsulation is often used on top of frame relay DLCI channels.</p>
<p>The <code>downstream</code> hook is used to transmit and receive encapsulated frames. On the other side of the node, the <code>inet</code> and <code>ppp</code> hooks are used to transmit and receive raw IP frames and PPP frames, respectively. PPP frames are transmitted and received according to RFC 1973; in particular, frames appearing on the <code>ppp</code> hook begin with the PPP protocol number. The <code>ethernet</code> hook can be used to transmit and receive Ethernet frames (without a checksum) in RFC 1490's bridging format.</p>
<p>Typically the <code>inet</code> hook is connected to the <code>inet</code> hook of an ng_iface(4) node.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>downstream</var></dt> 
<dd>Connects to the RFC 1490 peer entity.</dd> 
<dt><var>ethernet</var></dt> 
<dd>Transmits and receives bridged raw Ethernet frames, without a checksum.</dd> 
<dt><var>inet</var></dt> 
<dd>Transmits and receives raw IP frames.</dd> 
<dt><var>ppp</var></dt> 
<dd>Transmits and receives PPP frames.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_RFC1490_SET_ENCAP</code> (<code>setencap</code>)</dt> 
<dd>This command sets encapsulation method for the node. The desired method must be passed as a string message argument, and must be one of the following supported encapsulation modes: <dl> 
<dt>&quot;<code>ietf-ip</code>&quot;</dt> 
<dd>IP packets are sent using simple RFC1490/2427 encapsulation.</dd> 
<dt>&quot;<code>ietf-snap</code>&quot;</dt> 
<dd>IP packets are sent inside SNAP frames. Also conforms to RFC1490/2427.</dd> 
<dt>&quot;<code>cisco</code>&quot;</dt> 
<dd>IP packets are sent and received using proprietary Cisco encapsulation method.</dd> </dl> </dd> 
<dt><code>NGM_RFC1490_GET_ENCAP</code> (<code>getencap</code>)</dt> 
<dd>This command returns current encapsulation method on the node.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_frame_relay(4), ng_iface(4), ngctl(8)</p>
<p><cite>C. Brown and A. Malis, Multiprotocol Interconnect over Frame Relay, RFC 2427.</cite></p>
<p><cite>W. Simpson, PPP in Frame Relay, RFC 1973.</cite></p>
<p>http://www.cisco.com/warp/public/121/frf8modes.pdf</p> <h2>HISTORY</h2>
<p>The <code>ng_rfc1490</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>Not all of RFC 1490 is implemented.</p>
