---
title: "ng_bridge(4)"
name: "ng_bridge"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_bridge/"
description: "ng_bridge – Ethernet bridging netgraph node type"
---

<p><code>ng_bridge</code> – Ethernet bridging netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_bridge.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bridge</code> node type performs Ethernet bridging over one or more links. Each link (represented by a connected hook) is used to transmit and receive raw Ethernet frames. As packets are received, the node learns which link each host resides on. Packets unicast to a known host are directed out the appropriate link only, and other links are spared the traffic. This behavior is in contrast to a hub, which always forwards every received packet to every other link.</p> <h2>LOOP DETECTION</h2>
<p>The <code>bridge</code> node incorporates a simple loop detection algorithm. A loop is when two ports are connected to the same physical medium. Loops are important to avoid because of packet storms, which severely degrade performance. A packet storm results when the same packet is sent and received over and over again. If a host is detected on link A, and is then detected on link B within a certain time period after first being detected on link A, then link B is considered to be a looped back link. The time period is called the minimum stable time.</p>
<p>A looped back link will be temporarily muted, i.e., all traffic received on that link is ignored.</p> <h2>IPFW PROCESSING</h2>
<p>Processing of IP packets via the ipfirewall(4) mechanism on a per-link basis is not yet implemented.</p> <h2>HOOKS</h2>
<p>This node type supports an unlimited number of hooks. Each connected hook represents a bridged link. The hooks are named <code>link0</code>, <code>link1</code>, etc. Typically these hooks are connected to the <code>lower</code> hooks of one or more ng_ether(4) nodes. To connect the host machine to a bridged network, simply connect the <code>upper</code> hook of an ng_ether(4) node to the bridge node.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_BRIDGE_SET_CONFIG</code> (<code>setconfig</code>)</dt> 
<dd>Set the node configuration. This command takes a <code>struct ng_bridge_config</code> as an argument: <pre>/* Node configuration structure */
struct ng_bridge_config {
  u_char      debugLevel;           /* debug level */
  uint32_t    loopTimeout;          /* link loopback mute time */
  uint32_t    maxStaleness;         /* max host age before nuking */
  uint32_t    minStableAge;         /* min time for a stable host */
};</pre> <p>The <code>debugLevel</code> field sets the debug level on the node. At level of 2 or greater, detected loops are logged. The default level is 1.</p> <p>The <code>loopTimeout</code> determines how long (in seconds) a looped link is muted. The default is 60 seconds. The <code>maxStaleness</code> parameter determines how long a period of inactivity before a host's entry is forgotten. The default is 15 minutes. The <code>minStableAge</code> determines how quickly a host must jump from one link to another before we declare a loopback condition. The default is one second.</p> </dd> 
<dt><code>NGM_BRIDGE_GET_CONFIG</code> (<code>getconfig</code>)</dt> 
<dd>Returns the current configuration as a <code>struct ng_bridge_config</code>.</dd> 
<dt><code>NGM_BRIDGE_RESET</code> (<code>reset</code>)</dt> 
<dd>Causes the node to forget all hosts and unmute all links. The node configuration is not changed.</dd> 
<dt><code>NGM_BRIDGE_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>This command takes a four byte link number as an argument and returns a <code>struct ng_bridge_link_stats</code> containing statistics for the corresponding link, which must be currently connected: <pre>/* Statistics structure (one for each link) */
struct ng_bridge_link_stats {
  uint64_t   recvOctets;     /* total octets rec'd on link */
  uint64_t   recvPackets;    /* total pkts rec'd on link */
  uint64_t   recvMulticasts; /* multicast pkts rec'd on link */
  uint64_t   recvBroadcasts; /* broadcast pkts rec'd on link */
  uint64_t   recvUnknown;    /* pkts rec'd with unknown dest addr */
  uint64_t   recvRunts;      /* pkts rec'd less than 14 bytes */
  uint64_t   recvInvalid;    /* pkts rec'd with bogus source addr */
  uint64_t   xmitOctets;     /* total octets xmit'd on link */
  uint64_t   xmitPackets;    /* total pkts xmit'd on link */
  uint64_t   xmitMulticasts; /* multicast pkts xmit'd on link */
  uint64_t   xmitBroadcasts; /* broadcast pkts xmit'd on link */
  uint64_t   loopDrops;      /* pkts dropped due to loopback */
  uint64_t   loopDetects;    /* number of loop detections */
  uint64_t   memoryFailures; /* times couldn't get mem or mbuf */
};</pre> </dd> 
<dt><code>NGM_BRIDGE_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>This command takes a four byte link number as an argument and clears the statistics for that link.</dd> 
<dt><code>NGM_BRIDGE_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>Same as <code>NGM_BRIDGE_GET_STATS</code>, but also atomically clears the statistics as well.</dd> 
<dt><code>NGM_BRIDGE_GET_TABLE</code> (<code>gettable</code>)</dt> 
<dd>Returns the current host mapping table used to direct packets, in a <code>struct ng_bridge_host_ary</code>.</dd> 
<dt><code>NGM_BRIDGE_SET_PERSISTENT</code> (<code>setpersistent</code>)</dt> 
<dd>This command sets the persistent flag on the node, and takes no arguments.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected. Setting the persistent flag via a <code>NGM_BRIDGE_SET_PERSISTENT</code> control message disables automatic node shutdown when the last hook gets disconnected.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/examples/netgraph/ether.bridge</dt> 
<dd>Example script showing how to set up a bridging network</dd>
</dl> <h2>SEE ALSO</h2>
<p>if_bridge(4), netgraph(4), ng_ether(4), ng_hub(4), ng_one2many(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_bridge</code> node type was implemented in FreeBSD 4.2.</p> <h2>AUTHORS</h2>
<p>Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p>
