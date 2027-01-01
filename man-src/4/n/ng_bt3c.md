---
title: "ng_bt3c(4)"
name: "ng_bt3c"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_bt3c/"
description: "ng_bt3c – Netgraph node type that is also a 3Com Bluetooth PC card driver"
---

<p><code>ng_bt3c</code> – Netgraph node type that is also a 3Com Bluetooth PC card driver</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/bluetooth/include/ng_bt3c.h&gt;</code></pre><h2>DEPRECATION NOTICE</h2>
<p>This driver is scheduled for removal prior to the release of FreeBSD 13.0</p> <h2>DESCRIPTION</h2>
<p>The <code>btccc</code> node type is both a persistent Netgraph node type and a driver for the 3Com Bluetooth PC card (3CRWB6096-HP). It implements a Bluetooth HCI UART transport layer as per chapter H4 of the Bluetooth Specification Book v1.1. A new node is created when the card is plugged.</p>
<p>In order to use the card one <i>MUST</i> download the firmware first. Due to copyright issues the firmware cannot be provided with this driver. The firmware can be obtained from the Windows driver package that can be downloaded from the 3Com web site at no charge. The firmware name is BT3CPCC.BIN. To load the firmware into the card, use bt3cfw(8). I am using the original firmware that came with the card on CD-ROM.</p>

<p><code>MD5 (BT3CPCC.BIN) = 36170fda56ea9fdbf1702c966f8a97f1</code></p>
<p>The node has a single hook called <code>hook</code>. Incoming bytes received on the device are re-assembled into HCI frames (according to the length). Full HCI frames are sent out on the hook. HCI frames received on <code>hook</code> are transmitted out. No modification to the data is performed in either direction.</p> <h2>HARDWARE</h2>
<p>The <code>ng_bt3c</code> driver provides support for the 3Com/HP 3CRWB6096-A PCCARD bluetooth adapter.</p> <h2>HOOKS</h2>
<p>This node type supports the following hooks:</p>
<dl> 
<dt><var>hook</var></dt> 
<dd>single HCI frame contained in single <var>mbuf</var> structure.</dd>
</dl> <h2>CONTROL MESSAGES</h2>
<p>This node type supports the generic control messages, plus the following:</p>
<dl> 
<dt><code>NGM_BT3C_NODE_GET_STATE</code> (<code>get_state</code>)</dt> 
<dd>Returns the current receiving state for the node.</dd> 
<dt><code>NGM_BT3C_NODE_SET_DEBUG</code> (<code>set_debug</code>)</dt> 
<dd>This command takes an integer argument and sets the current debug level for the node.</dd> 
<dt><code>NGM_BT3C_NODE_GET_DEBUG</code> (<code>get_debug</code>)</dt> 
<dd>Returns an integer containing the current debug level for the node.</dd> 
<dt><code>NGM_BT3C_NODE_GET_QLEN</code> (<code>get_qlen</code>)</dt> 
<dd>This command takes a parameter that specifies queue number and returns the current length of the queue for the node.</dd> 
<dt><code>NGM_BT3C_NODE_SET_QLEN</code> (<code>set_qlen</code>)</dt> 
<dd>This command takes two parameters that specify the queue number and the maximum length of the queue and sets the maximum length of the queue for the node.</dd> 
<dt><code>NGM_BT3C_NODE_GET_STAT</code> (<code>get_stat</code>)</dt> 
<dd>Returns various statistic information for the node, such as: number of bytes (frames) sent, number of bytes (frames) received and number of input (output) errors.</dd> 
<dt><code>NGM_BT3C_NODE_RESET_STAT</code> (<code>reset_stat</code>)</dt> 
<dd>Reset all statistic counters to zero.</dd> 
<dt><code>NGM_BT3C_NODE_DOWNLOAD_FIRMWARE</code></dt> 
<dd>Download card firmware.</dd>
</dl> <h2>SHUTDOWN</h2>
<p>This node shuts down when the corresponding card is un-plugged.</p> <h2>SEE ALSO</h2>
<p>cardbus(4), netgraph(4), pccbb(4), pcic(4), pccard.conf(5), bt3cfw(8), ngctl(8)</p> <h2>HISTORY</h2>
<p>The <code>btccc</code> node type was implemented in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Maksim Yevmenkin &lt;<a href="mailto:m_evmenkin@yahoo.com">m_evmenkin@yahoo.com</a>&gt;</p> <h2>BUGS</h2>
<p>The driver is based on information obtained from <br/> Jose Orlando Pereira &lt;<a href="mailto:jop@di.uminho.pt">jop@di.uminho.pt</a>&gt; and disassembled the W2K driver.</p>
