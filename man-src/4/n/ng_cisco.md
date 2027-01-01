---
title: "ng_cisco(4)"
name: "ng_cisco"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_cisco/"
description: "ng_cisco – Cisco HDLC protocol netgraph node type"
---

<p><code>ng_cisco</code> – Cisco HDLC protocol netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netgraph/ng_cisco.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cisco</code> node type performs encapsulation and de-encapsulation of packets using the Cisco HDLC protocol. This is a fairly simple protocol for the transmission of packets across high speed synchronous lines. Each packet is prepended with an Ethertype, indicating the protocol. There is also a “keep alive” and an “inquire” capability.</p>
<p>The <code>downstream</code> hook should connect to the synchronous line. On the other side of the node are the <code>inet</code>, <code>inet6</code>, <code>atalk</code>, and <code>ipx</code> hooks, which transmit and receive raw IP, IPv6, AppleTalk, and IPX packets, respectively. Typically these hooks would connect to the corresponding hooks on an ng_iface(4) type node.</p> <h2>IP Configuration</h2>
<p>In order to function properly for IP traffic, the node must be informed of the local IP address and netmask setting. This is because the protocol includes an “inquire” packet which we must be prepared to answer. There are two ways to accomplish this, manually and automatically.</p>
<p>Whenever such an inquire packet is received, the node sends a <code>NGM_CISCO_GET_IPADDR</code> control message to the peer node connected to the <code>inet</code> hook (if any). If the peer responds, then that response is used. This is the automatic method.</p>
<p>If the peer does not respond, the node falls back on its cached value for the IP address and netmask. This cached value can be set at any time with a <code>NGM_CISCO_SET_IPADDR</code> message, and this is the manual method.</p>
<p>If the <code>inet</code> hook is connected to the <code>inet</code> hook of an ng_iface(4) node, as is usually the case, then configuration is automatic as the ng_iface(4) understands the <code>NGM_CISCO_GET_IPADDR</code> message.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>downstream</var></dt> 
<dd>The connection to the synchronous line.</dd> 
<dt><var>inet</var></dt> 
<dd>IP hook.</dd> 
<dt><var>inet6</var></dt> 
<dd>IPv6 hook.</dd> 
<dt><var>atalk</var></dt> 
<dd>AppleTalk hook.</dd> 
<dt><var>ipx</var></dt> 
<dd>IPX hook.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_CISCO_SET_IPADDR</code> (<code>setipaddr</code>)</dt> 
<dd>This command takes an array of two <code>struct in_addr</code> arguments. The first is the IP address of the corresponding interface and the second is the netmask.</dd> 
<dt><code>NGM_CISCO_GET_IPADDR</code> (<code>getipaddr</code>)</dt> 
<dd>This command returns the IP configuration in the same format used by <code>NGM_CISCO_SET_IPADDR</code>. This command is also <i>sent</i> by this node type to the <code>inet</code> peer whenever an IP address inquiry packet is received.</dd> 
<dt><code>NGM_CISCO_GET_STATUS</code> (<code>getstats</code>)</dt> 
<dd>Returns a <code>struct ngciscostat</code>: <pre>struct ngciscostat {
  uint32_t   seqRetries;	/* # unack'd retries */
  uint32_t   keepAlivePeriod;	/* in seconds */
};</pre> </dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_iface(4), ngctl(8)</p>
<p><cite>D. Perkins, Requirements for an Internet Standard Point-to-Point Protocol, RFC 1547.</cite></p> <h2>LEGAL</h2>
<p>Cisco is a trademark of Cisco Systems, Inc.</p> <h2>HISTORY</h2>
<p>The <code>ng_cisco</code> node type was implemented in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt; <br/> Archie Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>Not all of the functionality has been implemented. For example, the node does not support querying the remote end for its IP address and netmask.</p>
