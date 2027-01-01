---
title: "ng_pptpgre(4)"
name: "ng_pptpgre"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_pptpgre/"
description: "ng_pptpgre – PPTP GRE protocol netgraph node type"
---

<p><code>ng_pptpgre</code> – PPTP GRE protocol netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_pptpgre.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pptpgre</code> node type performs Generic Routing Encapsulation (GRE) over IP for the PPTP protocol as specified by RFC 2637. This involves packet encapsulation, sequencing, acknowledgement, and an adaptive timeout sliding window mechanism. This node type does not handle any of the TCP control protocol or call negotiation defined by PPTP.</p>
<p>This node type expects to receive complete IP packets, including the IP header, on the “<code>lower</code>” hook, but it transmits outgoing frames without any IP header. The typical use for this node type would be to connect the “<code>upper</code>” hook to one of the link hooks of a ng_ppp(4) node, and the “<code>lower</code>” hook to the “<code>inet/raw/gre</code>” hook of a ng_ksocket(4) node.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>session_hhhh</var></dt> 
<dd>Session 0xhhhh data packets to the upper protocol layers</dd> 
<dt><var>upper</var></dt> 
<dd>Same as session_hhhh, but for single session with configurable cid (legacy)</dd> 
<dt><var>lower</var></dt> 
<dd>Connection to the lower protocol layers</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_PPTPGRE_SET_CONFIG</code> (<code>setconfig</code>)</dt> 
<dd>This command resets and configures hook for a session. If corresponding session_hhhh hook is not connected, upper hook will be configured. This command takes a <var>struct ng_pptpgre_conf</var> as an argument: <pre>/* Configuration for a session */
struct ng_pptpgre_conf {
    u_char      enabled;          /* enables traffic flow */
    u_char      enableDelayedAck; /* enables delayed acks */
    u_char      enableAlwaysAck;  /* always include ack with data */
    u_char      enableWindowing;  /* enable windowing algorithm */
    uint16_t    cid;              /* my call id */
    uint16_t    peerCid;          /* peer call id */
    uint16_t    recvWin;          /* peer recv window size */
    uint16_t    peerPpd;          /* peer packet processing delay
                                     (in 1/10 of a second) */
};</pre> <p>The <var>enabled</var> field enables traffic flow through the node. The <var>enableDelayedAck</var> field enables delayed acknowledgement (maximum 250 milliseconds), which is a useful optimization and should generally be turned on. <var>enableAlwaysAck</var> field enables sending acknowledgements with every data packet, which is probably helpful as well.</p> <p><var>enableWindowing</var> enables the PPTP packet windowing mechanism specified by the protocol. Disabling this will cause the node to violate the protocol, possibly confusing other PPTP peers, but often results in better performance. The windowing mechanism is a design error in the PPTP protocol; L2TP, the successor to PPTP, removes it.</p> <p>The remaining fields are as supplied by the PPTP virtual call setup process.</p> </dd> 
<dt><code>NGM_PPTPGRE_GET_CONFIG</code> (<code>getconfig</code>)</dt> 
<dd>Takes two byte argument as cid and returns the current configuration as a <var>struct ng_pptpgre_conf</var>.</dd> 
<dt><code>NGM_PPTPGRE_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>This command returns a <var>struct ng_pptpgre_stats</var> containing various node statistics.</dd> 
<dt><code>NGM_PPTPGRE_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>This command resets the node statistics.</dd> 
<dt><code>NGM_PPTPGRE_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>This command atomically gets and resets the node statistics, returning a <var>struct ng_pptpgre_stats</var>.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when both hooks have been disconnected.</p> <h2>SYSCTL VARIABLES</h2>
<p>A set of <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables controls ability of this node to deal with some amount of packet reorder that sometimes happens in transit. Packet reorder results in packet drops (unless the order is restored) as PPP protocol can not deliver reordered data. These variables are shown below together with their default value and meaning:</p>
<dl> 
<dt><var>net.graph.pptpgre.reorder_max: 1</var></dt> 
<dd>Defines maximum length of node's private reorder queue used to keep data waiting for late packets. Zero value disables reordering. Default value allows the node to restore the order for two packets swapped in transit. Greater values allow the node to deliver packets being late after more packets in sequence at cost of increased kernel memory usage.</dd> 
<dt><var>net.graph.pptpgre.reorder_timeout: 1</var></dt> 
<dd>Defines time value in miliseconds used to wait for late packets.</dd>
</dl> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_ksocket(4), ng_ppp(4), ngctl(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p>
<p><cite>K. Hamzeh, G. Pall, W. Verthein, J. Taarud, W. Little, and G. Zorn, Point-to-Point Tunneling Protocol (PPTP), RFC 2637.</cite></p>
<p><cite>S. Hanks, T. Li, D. Farinacci, and P. Traina, Generic Routing Encapsulation over IPv4 networks, RFC 1702.</cite></p> <h2>HISTORY</h2>
<p>The <code>ng_pptpgre</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>The node should not expect incoming GRE packets to have an IP header. This behavior is inherited from the (converse) behavior of raw IP sockets. An intermediate node that strips IP headers in one direction should be used instead.</p>
