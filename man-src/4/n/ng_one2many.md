---
title: "ng_one2many(4)"
name: "ng_one2many"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_one2many/"
description: "ng_one2many – packet multiplexing netgraph node type"
---

<p><code>ng_one2many</code> – packet multiplexing netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/ng_one2many.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>one2many</code> provides a simple mechanism for routing packets over several links in a one-to-many (and in the reverse direction, many-to-one) fashion. There is a single hook named <code>one</code>, and multiple hooks named <code>many0</code>, <code>many1</code>, etc. Packets received on any of the <code>many</code> hooks are forwarded out the <code>one</code> hook. Packets received on the <code>one</code> hook are forwarded out one or more of the <code>many</code> hooks; which hook(s) is determined by the node's configured transmit algorithm. Packets are not altered in any way.</p>
<p>Each of the connected many links may be considered to be up or down. Packets are never delivered out a many hook that is down. How a link is determined to be up or down depends on the node's configured link failure detection algorithm.</p>
<p>Before an interface or link can be plumbed into a group, its status must be marked as being “up”. This is normally setup during the initial boot stages by rc.conf(5). It is also possible to change an interface's status to “up” by using the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility.</p> <h2>TRANSMIT ALGORITHMS</h2>
<dl> 
<dt><code>NG_ONE2MANY_XMIT_ROUNDROBIN</code></dt> 
<dd>Packets are delivered out the many hooks in sequential order. Each packet goes out on a different <code>many</code> hook.</dd> 
<dt><code>NG_ONE2MANY_XMIT_ALL</code></dt> 
<dd>Packets are delivered out all the <code>many</code> hooks. Each packet goes out each <code>many</code> hook.</dd> 
<dt><code>NG_ONE2MANY_XMIT_FAILOVER</code></dt> 
<dd>Packets are delivered out the first active <code>many</code> hook.</dd>
</dl>
<p>In the future other algorithms may be added as well.</p> <h2>LINK FAILURE DETECTION</h2>
<p>The node distinguishes between active and failed links. Data is sent only to active links. The following link failure detection algorithms are available:</p>
<dl> 
<dt><code>NG_ONE2MANY_FAIL_MANUAL</code></dt> 
<dd>The node is explicitly told which of the links are up via the <code>NGM_ONE2MANY_SET_CONFIG</code> control message (see below). Newly connected links are down until configured otherwise.</dd> 
<dt><code>NG_ONE2MANY_FAIL_NOTIFY</code></dt> 
<dd>The node listens to flow control message from <var>many</var> hooks, and considers link failed if <code>NGM_LINK_IS_DOWN</code> is received. If the <code>NGM_LINK_IS_UP</code> message is received, node considers link active.</dd>
</dl>
<p>In the future other algorithms may be added as well.</p>
<p>When all links are considered failed, node sends the <code>NGM_LINK_IS_DOWN</code> message towards the <var>one</var> hook. When at least one link comes up, node sends the <code>NGM_LINK_IS_UP</code> message towards the <var>one</var> hook.</p> <h2>HOOKS</h2>
<p>This node type supports up to <code>NG_ONE2MANY_MAX_LINKS</code> hooks named <code>many0</code>, <code>many1</code>, etc., plus a single hook named <code>one</code>.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_ONE2MANY_SET_CONFIG</code> (<code>setconfig</code>)</dt> 
<dd>Sets the node configuration using a <code>struct ng_one2many_link_config</code> as the control message argument: <pre>/* Node configuration structure */
struct ng_one2many_config {
  uint32_t    xmitAlg;        /* how to distribute packets */
  uint32_t    failAlg;        /* how to detect link failure */
  u_char      enabledLinks[NG_ONE2MANY_MAX_LINKS];
};</pre> <p>Currently, the valid settings for the <code>xmitAlg</code> field are <code>NG_ONE2MANY_XMIT_ROUNDROBIN</code> (default) or <code>NG_ONE2MANY_XMIT_ALL</code>. The valid settings for <code>failAlg</code> are <code>NG_ONE2MANY_FAIL_MANUAL</code> (default) or <code>NG_ONE2MANY_FAIL_NOTIFY</code>.</p> </dd> 
<dt><code>NGM_ONE2MANY_GET_CONFIG</code> (<code>getconfig</code>)</dt> 
<dd>Returns the current node configuration in a <code>struct ng_one2many_link_config</code>.</dd> 
<dt><code>NGM_ONE2MANY_GET_STATS</code> (<code>getstats</code>)</dt> 
<dd>This command takes a 32 bit link number as an argument and returns a <code>struct ng_one2many_link_stats</code> containing statistics for the corresponding <code>many</code> link, which may or may not be currently connected: <pre>/* Statistics structure (one for each link) */
struct ng_one2many_link_stats {
  uint64_t   recvOctets;     /* total octets rec'd on link */
  uint64_t   recvPackets;    /* total pkts rec'd on link */
  uint64_t   xmitOctets;     /* total octets xmit'd on link */
  uint64_t   xmitPackets;    /* total pkts xmit'd on link */
  uint64_t   memoryFailures; /* times couldn't get mem or mbuf */
};</pre> <p>To access statistics for the <code>one</code> link, use the link number <code>-1</code>.</p> </dd> 
<dt><code>NGM_ONE2MANY_CLR_STATS</code> (<code>clrstats</code>)</dt> 
<dd>This command takes a 32 bit link number as an argument and clears the statistics for that link.</dd> 
<dt><code>NGM_ONE2MANY_GETCLR_STATS</code> (<code>getclrstats</code>)</dt> 
<dd>Same as <code>NGM_ONE2MANY_GET_STATS</code>, but also atomically clears the statistics for the link as well.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>EXAMPLES</h2>
<p>The following commands will set up Ethernet interfaces <code>fxp0</code> to deliver packets alternating over the physical interfaces corresponding to networking interfaces <code>fxp0</code> through <code>fxp3</code>:</p> <pre>  # Plumb nodes together

  ngctl mkpeer fxp0: one2many upper one
  ngctl connect fxp0: fxp0:upper lower many0
  ngctl connect fxp1: fxp0:upper lower many1
  ngctl connect fxp2: fxp0:upper lower many2
  ngctl connect fxp3: fxp0:upper lower many3

  # Allow fxp1 through fxp3 to xmit/recv fxp0 frames

  ngctl msg fxp1: setpromisc 1
  ngctl msg fxp2: setpromisc 1
  ngctl msg fxp3: setpromisc 1
  ngctl msg fxp1: setautosrc 0
  ngctl msg fxp2: setautosrc 0
  ngctl msg fxp3: setautosrc 0

  # Configure all four links as up

  ngctl msg fxp0:upper \
    setconfig &quot;{ xmitAlg=1 failAlg=1 enabledLinks=[ 1 1 1 1 ] }&quot;

  # Bring up interface

  ifconfig fxp0 192.168.1.1 netmask 0xfffffffc</pre> <p>With a similar setup on a peer machine (using the address 192.168.1.2), a point-to-point Ethernet connection with four times normal bandwidth is achieved.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_bridge(4), ng_ether(4), ng_hub(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_one2many</code> node type was implemented in FreeBSD 4.2.</p> <h2>AUTHORS</h2>
<p>The <code>one2many</code> netgraph node (with round-robin algorithm) was written by Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;. The all algorithm was added by Rogier R. Mulhuijzen &lt;<a href="mailto:drwilco@drwilco.net">drwilco@drwilco.net</a>&gt;.</p> <h2>BUGS</h2>
<p>More transmit and link failure algorithms should be supported. A good candidate is Cisco's Etherchannel.</p>
