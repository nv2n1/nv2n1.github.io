---
title: "ng_bluetooth(4)"
name: "ng_bluetooth"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_bluetooth/"
description: "ng_bluetooth – placeholder for global Bluetooth variables"
---

<p><code>ng_bluetooth</code> – placeholder for global Bluetooth variables</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;netgraph/bluetooth/include/ng_bluetooth.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ng_bluetooth</code> module is a placeholder for global Bluetooth variables. All Bluetooth variables can be examined and changed via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p> <h3>Bluetooth Variables</h3>
<p>Below is the description of default variables. Each Bluetooth module might add its own variables to the tree.</p>
<dl> 
<dt><var>net.bluetooth.version</var></dt> 
<dd>A read-only integer variable that shows the current version of the Bluetooth stack.</dd> 
<dt><var>net.bluetooth.hci.command_timeout</var></dt> 
<dd>A read-write integer variable that controls the Host Controller Interface (HCI) command timeout (in seconds), i.e., how long the HCI layer will wait for the <code>Command_Complete</code> or <code>Command_Status</code> event from a Bluetooth device.</dd> 
<dt><var>net.bluetooth.hci.connection_timeout</var></dt> 
<dd>A read-write integer variable that controls the HCI connection timeout, i.e. how long the HCI layer will wait for the <code>Connection_Complete</code> event. Normally this should not be required as Bluetooth devices have connection timeout of their own and will send event back. This timeout is required to ensure that no connection will stall in case when the HCI transport layer is broken. Be careful when changing this variable. Make sure you understand what you are doing.</dd> 
<dt><var>net.bluetooth.hci.max_neighbor_age</var></dt> 
<dd>A read-write integer variable that controls time-to-live (in seconds) for entries in the HCI neighbor cache. Every time a Bluetooth device performs an <code>Inquiry</code> operation, the results will be put in cache. Later when a Bluetooth device establishes a baseband connection, it will try to find the matching entry in the cache and use it. This might speed up establishment of the baseband connection.</dd> 
<dt><var>net.bluetooth.l2cap.rtx_timeout</var></dt> 
<dd>A read-write integer variable that controls the Link Layer Control and Adaptation Protocol (L2CAP) Retransmission Timeout (RTX) (in seconds). Every time the L2CAP layer submits a control command, the RTX timeout is set. The value of the RTX timeout should be greater or equal to the value of the HCI connection timeout. Be careful when changing this variable. Make sure you understand what you are doing.</dd> 
<dt><var>net.bluetooth.l2cap.ertx_timeout</var></dt> 
<dd>A read-write integer variable that controls the L2CAP Extended Retransmission Timeout (ERTX) (in seconds). In some cases remote peer may respond with <code>PENDING</code> status to the L2CAP control command. In this case the L2CAP command timeout is reset to the ERTX timeout value. The value of the ERTX timeout should be greater or equal to the value of the RTX timeout. Be careful when changing this variable. Make sure you understand what you are doing.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ng_btsocket(4), ng_hci(4), ng_l2cap(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_bluetooth</code> module was implemented in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Maksim Yevmenkin &lt;<a href="mailto:m_evmenkin@yahoo.com">m_evmenkin@yahoo.com</a>&gt;</p>
