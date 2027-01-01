---
title: "ng_atmllc(4)"
name: "ng_atmllc"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_atmllc/"
description: "ng_atmllc – ATM LLC netgraph node type"
---

<p><code>ng_atmllc</code> – ATM LLC netgraph node type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netgraph/ng_atmllc.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>atmllc</code> node type translates frames in to and out of ATM LLC encapsulation, as specified by RFC 1483. In LLC encapsulation the protocol of a given protocol data unit (PDU) is specified by an IEEE 802.2 LLC header, possibly followed by an IEEE 802.1a SubNetwork Attachment Point (SNAP) header. This node currently handles the Ethernet and FDDI protocols.</p>
<p>The node transmits and receives ATM PDUs on the <var>atm</var> hook. Received PDUs are decoded and forwarded to the <var>ether</var> or <var>fddi</var> hooks as appropriate. Data received on the <var>ether</var> or <var>fddi</var> hooks are assumed to be full Ethernet or FDDI packets as appropriate and are encapsulated into a PDU and transmitted via the <var>atm</var> hook.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>atm</var></dt> 
<dd>ATM connection. Typically, this hook would be connected to a ng_atm(4) node, which handles transmission of ATM PDUs over an ATM device.</dd> 
<dt><var>ether</var></dt> 
<dd>Ethernet connection. This hook sends and receives Ethernet frames. This would normally be connected to an ng_eiface(4) node if in use.</dd> 
<dt><var>fddi</var></dt> 
<dd>FDDI connection. This hook sends and receives FDDI frames.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages.</p> <h2>SHUTDOWN</h2>
<p>This node shuts down upon receipt of a <code>NGM_SHUTDOWN</code> control message, or when all hooks have been disconnected.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_atm(4), ng_eiface(4), ngctl(8)</p>
<p><cite>J. Heinanen, Multiprotocol Encapsulation over ATM Adaptation Layer 5, RFC 1483.</cite></p> <h2>AUTHORS</h2>
<p>Benno Rice &lt;<a href="mailto:benno@FreeBSD.org">benno@FreeBSD.org</a>&gt;</p>
