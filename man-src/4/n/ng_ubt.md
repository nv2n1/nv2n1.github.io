---
title: "ng_ubt(4)"
name: "ng_ubt"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_ubt/"
description: "ng_ubt – Netgraph node type that is also a driver for Bluetooth USB devices"
---

<p><code>ng_ubt</code> – Netgraph node type that is also a driver for Bluetooth USB devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/bluetooth/include/ng_ubt.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ubt</code> node type is both a persistent Netgraph node type and a driver for Bluetooth USB devices. It implements a Bluetooth USB transport layer as per chapter H2 of the Bluetooth Specification Book v1.1. A new node is created when a supported USB device is plugged in.</p>
<p>The node has a single hook called <code>hook</code>. Incoming bytes received on the device are re-assembled into HCI frames (according to the length). Full HCI frames are sent out on the hook. The node will add a HCI frame indicator if the device did not send it. HCI frames received on <code>hook</code> are transmitted out. The node will drop the HCI frame indicator unless the device requires it to be present.</p> <h2>HARDWARE</h2>
<p>The <code>ng_ubt</code> driver supports all Bluetooth USB devices that conform with the Bluetooth specification v1.1, including:</p>

<ul> <li>3Com 3CREB96</li> <li>AIPTEK BR0R02</li> <li>EPoX BT-DG02</li> <li>Mitsumi Bluetooth USB adapter</li> <li>MSI MS-6967</li> <li>TDK Bluetooth USB adapter</li> <li>Broadcom Bluetooth USB adapter</li>
</ul> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>hook</var></dt> 
<dd>single HCI frame contained in a single <var>mbuf</var> structure.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_UBT_NODE_GET_DEBUG</code> (<code>get_debug</code>)</dt> 
<dd>Returns an integer containing the current debug level for the node.</dd> 
<dt><code>NGM_UBT_NODE_SET_DEBUG</code> (<code>set_debug</code>)</dt> 
<dd>This command takes an integer argument and sets the current debug level for the node.</dd> 
<dt><code>NGM_UBT_NODE_GET_QLEN</code> (<code>get_qlen</code>)</dt> 
<dd>This command takes a parameter that specifies the queue number and returns the current maximal length of the queue for the node.</dd> 
<dt><code>NGM_UBT_NODE_SET_QLEN</code> (<code>set_qlen</code>)</dt> 
<dd>This command takes two parameters that specify the queue number and the maximum length of the queue and sets the maximal length of the queue for the node.</dd> 
<dt><code>NGM_UBT_NODE_GET_STAT</code> (<code>get_stat</code>)</dt> 
<dd>Returns various statistic information for the node, such as: number of bytes (frames) sent, number of bytes (frames) received and number of input (output) errors.</dd> 
<dt><code>NGM_UBT_NODE_RESET_STAT</code> (<code>reset_stat</code>)</dt> 
<dd>Reset all statistic counters to zero.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down when the corresponding USB device is un-plugged.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ugen(4), usb(4), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>ubt</code> node type was implemented in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Maksim Yevmenkin &lt;<a href="mailto:m_evmenkin@yahoo.com">m_evmenkin@yahoo.com</a>&gt;</p> <h2>BUGS</h2>
<p>Isochronous USB transfers are broken. This means that the USB device will not be able to transfer SCO data (voice). USB interrupt transfers are implemented as bulk-in transfers (not really a bug).</p>
