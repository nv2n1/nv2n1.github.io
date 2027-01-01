---
title: "ng_l2tp(4)"
name: "ng_l2tp"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_l2tp/"
description: "ng_l2tp – L2TP protocol netgraph node type"
---

<p><code>ng_l2tp</code> – L2TP protocol netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_l2tp.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>l2tp</code> node type implements the encapsulation layer of the L2TP protocol as described in RFC 2661. This includes adding the L2TP packet header for outgoing packets and verifying and removing it for incoming packets. The node maintains the L2TP sequence number state and handles control session packet acknowledgment and retransmission.</p> <h2>HOOKS</h2>
<p>The <code>l2tp</code> node type supports the following hooks:</p>
<dl> 
<dt><var>lower</var></dt> 
<dd>L2TP frames.</dd> 
<dt><var>ctrl</var></dt> 
<dd>Control packets.</dd> 
<dt><var>session_hhhh</var></dt> 
<dd>Session 0xhhhh data packets.</dd>
</dl>
<p>L2TP control and data packets are transmitted to, and received from, the L2TP peer via the <code>lower</code> hook. Typically this hook would be connected to the <code>inet/dgram/udp</code> hook of an ng_ksocket(4) node for L2TP over UDP.</p>
<p>The <code>ctrl</code> hook connects to the local L2TP management entity. L2TP control messages (without any L2TP headers) are transmitted and received on this hook. Messages written to this hook are guaranteed to be delivered to the peer reliably, in order, and without duplicates.</p>
<p>Packets written to the <code>ctrl</code> hook must contain a two byte session ID prepended to the frame (in network order). This session ID is copied to the outgoing L2TP header. Similarly, packets read from the <code>ctrl</code> hook will have the received session ID prepended.</p>
<p>Once an L2TP session has been created, the corresponding session hook may be used to transmit and receive the session's data frames: for the session with session ID <code>0xabcd</code>, the hook is named <code>session_abcd</code>.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_L2TP_SET_CONFIG</code> (<code>setconfig</code>)</dt> 
<dd>This command updates the configuration of the node. It takes a <var>struct ng_l2tp_config</var> as an argument: <pre>/* Configuration for a node */
struct ng_l2tp_config {
    u_char      enabled;        /* enables traffic flow */
    u_char      match_id;       /* tunnel id must match 'tunnel_id' */
    uint16_t    tunnel_id;      /* local tunnel id */
    uint16_t    peer_id;        /* peer's tunnel id */
    uint16_t    peer_win;       /* peer's max recv window size */
    uint16_t    rexmit_max;     /* max retransmits before failure */
    uint16_t    rexmit_max_to;  /* max delay between retransmits */
};</pre> <p>The <var>enabled</var> field enables packet processing. Each time this field is changed back to zero the sequence number state is reset. In this way, reuse of a node is possible.</p> <p>The <var>tunnel_id</var> field configures the local tunnel ID for the control connection. The <var>match_id</var> field determines how incoming L2TP packets with a tunnel ID field different from <var>tunnel_id</var> are handled. If <var>match_id</var> is non-zero, they will be dropped; otherwise, they will be dropped only if the tunnel ID is non-zero. Typically <var>tunnel_id</var> is set to the local tunnel ID as soon as it is known and <var>match_id</var> is set to non-zero after receipt of the SCCRP or SCCCN control message.</p> <p>The peer's tunnel ID should be set in <var>peer_id</var> as soon as it is learned, typically after receipt of a SCCRQ or SCCRP control message. This value is copied into the L2TP header for outgoing packets.</p> <p>The <var>peer_win</var> field should be set from the “Receive Window Size” AVP received from the peer. The default value for this field is one; zero is an invalid value. As long as <var>enabled</var> is non-zero, this value may not be decreased.</p> <p>The <var>rexmit_max</var> and <var>rexmit_max_to</var> fields configure packet retransmission. <var>rexmit_max_to</var> is the maximum retransmission delay between packets, in seconds. The retransmit delay will start at a small value and increase exponentially up to this limit. The <var>rexmit_max</var> sets the maximum number of times a packet will be retransmitted without being acknowledged before a failure condition is declared. Once a failure condition is declared, each additional retransmission will cause the <code>l2tp</code> node to send a <code>NGM_L2TP_ACK_FAILURE</code> (<code>ackfailure</code>) control message back to the node that sent the last <code>NGM_L2TP_SET_CONFIG</code>. Appropriate action should then be taken to shutdown the control connection.</p> </dd> 
<dt><code>NGM_L2TP_GET_CONFIG</code> (<code>getconfig</code>)</dt> 
<dd>Returns the current configuration as a <var>struct ng_l2tp_config</var>.</dd> 
<dt><code>NGM_L2TP_SET_SESS_CONFIG</code> (<code>setsessconfig</code>)</dt> 
<dd>This control message configures a single data session. The corresponding hook must already be connected before sending this command. The argument is a <var>struct ng_l2tp_sess_config</var>: <pre>/* Configuration for a session hook */
struct ng_l2tp_sess_config {
    uint16_t    session_id;     /* local session id */
    uint16_t    peer_id;        /* peer's session id */
    u_char      control_dseq;   /* whether we control data sequencing */
    u_char      enable_dseq;    /* whether to enable data sequencing */
    u_char      include_length; /* whether to include length field */
};</pre> <p>The <var>session_id</var> and <var>peer_id</var> fields configure the local and remote session IDs, respectively.</p> <p>The <var>control_dseq</var> and <var>enable_dseq</var> fields determine whether sequence numbers are used with L2TP data packets. If <var>enable_dseq</var> is zero, then no sequence numbers are sent and incoming sequence numbers are ignored. Otherwise, sequence numbers are included on outgoing packets and checked on incoming packets.</p> <p>If <var>control_dseq</var> is non-zero, then the setting of <var>enable_dseq</var> will never change except by another <code>NGM_L2TP_SET_SESS_CONFIG</code> control message. If <var>control_dseq</var> is zero, then the peer controls whether sequence numbers are used: if an incoming L2TP data packet contains sequence numbers, <var>enable_dseq</var> is set to one, and conversely if an incoming L2TP data packet does not contain sequence numbers, <var>enable_dseq</var> is set to zero. The current value of <var>enable_dseq</var> is always accessible via the <code>NGM_L2TP_GET_SESS_CONFIG</code> control message (see below). Typically an LNS would set <var>control_dseq</var> to one while a LAC would set <var>control_dseq</var> to zero (if the Sequencing Required AVP were not sent), thus giving control of data packet sequencing to the LNS.</p> <p>The <var>include_length</var> field determines whether the L2TP header length field is included in outgoing L2TP data packets. For incoming packets, the L2TP length field is always checked when present.</p> </dd> 
<dt><code>NGM_L2TP_GET_SESS_CONFIG</code> (<code>getsessconfig</code>)</dt> 
<dd>This command takes a two byte session ID as an argument and returns the current configuration for the corresponding data session as a <var>struct ng_l2tp_sess_config</var>. The corresponding session hook must be connected.</dd> 
<dt><code>NGM_L2TP_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>This command returns a <var>struct ng_l2tp_stats</var> containing statistics of the L2TP tunnel.</dd> 
<dt><code>NGM_L2TP_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>This command clears the statistics for the L2TP tunnel.</dd> 
<dt><code>NGM_L2TP_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>Same as <code>NGM_L2TP_GET_STATS</code>, but also atomically clears the statistics as well.</dd> 
<dt><code>NGM_L2TP_GET_SESSION_STATS</code> (<code>getsessstats</code>)</dt> 
<dd>This command takes a two byte session ID as an argument and returns a <var>struct ng_l2tp_session_stats</var> containing statistics for the corresponding data session. The corresponding session hook must be connected.</dd> 
<dt><code>NGM_L2TP_CLR_SESSION_STATS</code> (<code>clrsessstats</code>)</dt> 
<dd>This command takes a two byte session ID as an argument and clears the statistics for that data session. The corresponding session hook must be connected.</dd> 
<dt><code>NGM_L2TP_GETCLR_SESSION_STATS</code> (<code>getclrsessstats</code>)</dt> 
<dd>Same as <code>NGM_L2TP_GET_SESSION_STATS</code>, but also atomically clears the statistics as well.</dd> 
<dt><code>NGM_L2TP_SET_SEQ</code> (<code>setsequence</code>)</dt> 
<dd>This command sets the sequence numbers of a not yet enabled node. It takes a <var>struct ng_l2tp_seq_config</var> as argument, where <var>xack</var> and <var>nr</var> respectively <var>ns</var> and <var>rack</var> must be the same. This option is particularly useful if one receives and processes the first packet entirely in userspace and wants to hand over further processing to the node.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_ksocket(4), ng_ppp(4), ng_pptpgre(4), ngctl(8)</p>
<p><cite>W. Townsley, A. Valencia, A. Rubens, G. Pall, G. Zorn, and B. Palter, Layer Two Tunneling Protocol L2TP, RFC 2661.</cite></p> <h2>HISTORY</h2>
<p>The <code>l2tp</code> node type was developed at Packet Design, LLC, http://www.packetdesign.com/.</p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@packetdesign.com">archie@packetdesign.com</a>&gt;</p>
