---
title: "ng_netflow(4)"
name: "ng_netflow"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_netflow/"
description: "ng_netflow – Cisco's NetFlow implementation"
---

<p><code>ng_netflow</code> – Cisco's NetFlow implementation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netgraph/netflow/ng_netflow.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ng_netflow</code> node implements Cisco's NetFlow export protocol on a router running FreeBSD. The <code>ng_netflow</code> node listens for incoming traffic and identifies unique flows in it. Flows are distinguished by endpoint IP addresses, TCP/UDP port numbers, ToS and input interface. Expired flows are exported out of the node in NetFlow version 5/9 UDP datagrams. Expiration reason can be one of the following:</p>
<ul> <li>RST or FIN TCP segment.</li> <li>Active timeout. Flows cannot live more than the specified period of time. The default is 1800 seconds (30 minutes).</li> <li>Inactive timeout. A flow was inactive for the specified period of time. The default is 15 seconds.</li>
</ul>
<p>Node supports IPv6 accounting (NetFlow v9 only) and is aware of multiple fibs. Different fibs are mapped to different domain_id in NetFlow V9 and different engine_id in NetFlow V5.</p> <h2>HOOKS</h2>
<p>This node type supports up to <code>NG_NETFLOW_MAXIFACES</code> (default 65536) hooks named <var>iface0</var>, <var>iface1</var>, etc., and the same number of hooks named <var>out0</var>, <var>out1</var>, etc., plus two export hooks: <var>export</var> (for NetFlow version 5) and <var>export9</var> (for NetFlow version 9). Export can be done simultaneously for all supported export hooks. By default (ingress NetFlow enabled) node does NetFlow accounting of data received on <var>iface*</var> hooks. If corresponding <var>out</var> hook is connected, unmodified data is bypassed to it, otherwise data is freed. If data is received on <var>out</var> hook, it is bypassed to corresponding <var>iface</var> hook without any processing (egress NetFlow disabled by default). When full export datagram for an export protocol is built it is sent to the <var>export</var> or <var>export9</var> hook. In normal operation, one (or more) export hook is connected to the <var>inet/dgram/udp</var> hook of the ng_ksocket(4) node.</p> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_NETFLOW_INFO</code> (<code>info</code>)</dt> 
<dd>Returns some node statistics and the current timeout values in a <var>struct ng_netflow_info</var>.</dd> 
<dt><code>NGM_NETFLOW_IFINFO</code> (<code>ifinfo</code>)</dt> 
<dd>Returns information about the <var>iface</var><var>N</var> hook. The hook number is passed as an argument.</dd> 
<dt><code>NGM_NETFLOW_SETDLT</code> (<code>setdlt</code>)</dt> 
<dd>Sets data link type on the <var>iface</var><var>N</var> hook. Currently, supported types are <code>DLT_RAW</code> (raw IP datagrams) and <code>DLT_EN10MB</code> (Ethernet). DLT_ definitions can be found in <code>&lt;net/bpf.h&gt;</code> header. Currently used values are 1 for <code>DLT_EN10MB</code> and 12 for <code>DLT_RAW</code>. This message type uses <var>struct ng_netflow_setdlt</var> as an argument: <pre>struct ng_netflow_setdlt {
	uint16_t iface;		/* which iface dlt change */
	uint8_t  dlt;		/* DLT_XXX from bpf.h */
};</pre> <p>The requested <var>iface</var><var>N</var> hook must already be connected, otherwise message send operation will return an error.</p> </dd> 
<dt><code>NGM_NETFLOW_SETIFINDEX</code> (<code>setifindex</code>)</dt> 
<dd>In some cases, <code>ng_netflow</code> may be unable to determine the input interface index of a packet. This can happen if traffic enters the <code>ng_netflow</code> node before it comes to the system interface's input queue. An example of such a setup is capturing a traffic <i>between</i> synchronous data line and ng_iface(4). In this case, the input index should be associated with a given hook. The interface's index can be determined via <a href="/docs/linux/man/3-if_nametoindex/">if_nametoindex</a>(3) from userland. This message requires <var>struct ng_netflow_setifindex</var> as an argument: <pre>struct ng_netflow_setifindex {
	uint16_t iface;		/* which iface index change */
	uint16_t index;		/* new index */
};</pre> <p>The requested <var>iface</var><var>N</var> hook must already be connected, otherwise the message send operation will return an error.</p> </dd> 
<dt><code>NGM_NETFLOW_SETTIMEOUTS</code> (<code>settimeouts</code>)</dt> 
<dd>Sets values in seconds for NetFlow active/inactive timeouts. This message requires <var>struct ng_netflow_settimeouts</var> as an argument: <pre>struct ng_netflow_settimeouts {
	uint32_t inactive_timeout;	/* flow inactive timeout */
	uint32_t active_timeout;	/* flow active timeout */
};</pre> </dd> 
<dt><code>NGM_NETFLOW_SETCONFIG</code> (<code>setconfig</code>)</dt> 
<dd>Sets configuration for the specified interface. This message requires <var>struct ng_netflow_setconfig</var> as an argument: <pre>struct ng_netflow_setconfig {
	uint16_t iface;		/* which iface config change */
	uint32_t conf;		/* new config */
#define NG_NETFLOW_CONF_INGRESS		1
#define NG_NETFLOW_CONF_EGRESS		2
#define NG_NETFLOW_CONF_ONCE		4
#define NG_NETFLOW_CONF_THISONCE	8
#define NG_NETFLOW_CONF_NOSRCLOOKUP	16
#define NG_NETFLOW_CONF_NODSTLOOKUP	32
};</pre> <p>Configuration is a bitmask of several options. Option NG_NETFLOW_CONF_INGRESS enabled by default enables ingress NetFlow generation (for data coming from ifaceX hook). Option <var>NG_NETFLOW_CONF_EGRESS</var> enables egress NetFlow (for data coming from outX hook). Option <var>NG_NETFLOW_CONF_ONCE</var> defines that packet should be accounted only once if it several times passes via netflow node. Option <var>NG_NETFLOW_CONF_THISONCE</var> defines that packet should be accounted only once if it several times passes via exactly this netflow node. These two options are important to avoid duplicate accounting when both ingress and egress NetFlow are enabled. Option <var>NG_NETFLOW_CONF_NOSRCLOOKUP</var> skips radix lookup on flow source address used to fill in network mask. Option <var>NG_NETFLOW_CONF_NODSTLOOKUP</var> skips radix lookup on destination (which fills egress interface id, destination mask and gateway). If one doesn't need data provided by lookups, he/she can disable them, to reduce load on routers.</p> </dd> 
<dt><code>NGM_NETFLOW_SETTEMPLATE</code> (<code>settemplate</code>)</dt> 
<dd>Sets various timeouts to announce data flow templates (NetFlow v9-specific). This message requires <var>struct ng_netflow_settemplate</var> as an argument: <pre>struct ng_netflow_settemplate {
	uint16_t time;		/* max time between announce */
	uint16_t packets;	/* max packets between announce */
};</pre> <p>Value of time field represents time in seconds to re-announce data templates. Value of packets field represents maximum packets count between re-announcing data templates.</p> </dd> 
<dt><code>NGM_NETFLOW_SETMTU</code> (<code>setmtu</code>)</dt> 
<dd>Sets export interface MTU to build packets of specified size (NetFlow v9-specific). This message requires <var>struct ng_netflow_setmtu</var> as an argument: <pre>struct ng_netflow_setemtu {
	uint16_t mtu;		/* MTU for packet */
};</pre> <p>Default is 1500 bytes.</p> </dd> 
<dt><code>NGM_NETFLOW_SHOW</code></dt> 
<dd>This control message asks a node to dump the entire contents of the flow cache. It is called from flowctl(8), not directly from ngctl(8).</dd> 
<dt><code>NGM_NETFLOW_V9INFO</code> (<code>v9info</code>)</dt> 
<dd>Returns some NetFlow v9 related values in a <pre>struct ng_netflow_v9info {
    uint16_t        templ_packets;  /* v9 template packets */
    uint16_t        templ_time;     /* v9 template time */
    uint16_t        mtu;            /* v9 MTU */
};</pre> </dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>EXAMPLES</h2>
<p>The simplest possible configuration is one Ethernet interface, where flow collecting is enabled.</p> <pre>/usr/sbin/ngctl -f- &lt;&lt;-SEQ
	mkpeer fxp0: netflow lower iface0
	name fxp0:lower netflow
	connect fxp0: netflow: upper out0
	mkpeer netflow: ksocket export inet/dgram/udp
	msg netflow:export connect inet/10.0.0.1:4444
SEQ</pre> <p>This is a more complicated example of a router with 2 NetFlow-enabled interfaces <code>fxp0</code> and <code>ng0</code>. Note that the <var>ng0:</var> node in this example is connected to ng_tee(4). The latter sends us a copy of IP packets, which we analyze and free. On <var>fxp0:</var> we do not use tee, but send packets back to either node.</p> <pre>/usr/sbin/ngctl -f- &lt;&lt;-SEQ
	# connect ng0's tee to iface0 hook
	mkpeer ng0:inet netflow right2left iface0
	name ng0:inet.right2left netflow
	# set DLT to raw mode
	msg netflow: setdlt { iface=0 dlt=12 }
	# set interface index (5 in this example)
	msg netflow: setifindex { iface=0 index=5 }

	# Connect fxp0: to iface1 and out1 hook
	connect fxp0: netflow: lower iface1
	connect fxp0: netflow: upper out1

	# Create ksocket node on export hook, and configure it
	# to send exports to proper destination
	mkpeer netflow: ksocket export inet/dgram/udp
	msg netflow:export connect inet/10.0.0.1:4444
SEQ</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-setfib/">setfib</a>(2), netgraph(4), ng_ether(4), ng_iface(4), ng_ksocket(4), ng_tee(4), flowctl(8), ngctl(8)</p>
<p><cite>B. Claise, Ed, Cisco Systems NetFlow Services Export Version 9, RFC 3954.</cite></p>
<p>http://www.cisco.com/en/US/docs/ios/solutions_docs/netflow/nfwhite.html</p> <h2>AUTHORS</h2>
<p>The <code>ng_netflow</code> node type was written by Gleb Smirnoff &lt;<a href="mailto:glebius@FreeBSD.org">glebius@FreeBSD.org</a>&gt;, Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;, Alexander Chernikov &lt;<a href="mailto:melifaro@ipfw.ru">melifaro@ipfw.ru</a>&gt;. The initial code was based on <code>ng_ipacct</code> written by Roman V. Palagin &lt;<a href="mailto:romanp@unshadow.net">romanp@unshadow.net</a>&gt;.</p> <h2>BUGS</h2>
<p>Cache snapshot obtained via <code>NGM_NETFLOW_SHOW</code> command may lack some percentage of entries under severe load.</p>
<p>The <code>ng_netflow</code> node type does not fill in AS numbers. This is due to the lack of necessary information in the kernel routing table. However, this information can be injected into the kernel from a routing daemon such as GNU Zebra. This functionality may become available in future releases.</p>
