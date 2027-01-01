---
title: "ng_btsocket(4)"
name: "ng_btsocket"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ng_btsocket/"
description: "ng_btsocket – Bluetooth sockets layer"
---

<p><code>ng_btsocket</code> – Bluetooth sockets layer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/bitstring.h&gt;
#include &lt;netgraph/bluetooth/include/ng_hci.h&gt;
#include &lt;netgraph/bluetooth/include/ng_l2cap.h&gt;
#include &lt;netgraph/bluetooth/include/ng_btsocket.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ng_btsocket</code> module implements three Netgraph node types. Each type in its turn implements one protocol within <code>PF_BLUETOOTH</code> domain.</p> <h2><code>BLUETOOTH_PROTO_HCI protocol</code></h2> <h3><code>SOCK_RAW HCI sockets</code></h3>
<p>Implemented by <code>btsock_hci_raw</code> Netgraph type. Raw HCI sockets allow sending of raw HCI command datagrams only to correspondents named in <a href="/docs/linux/man/2-send/">send</a>(2) calls. Raw HCI datagrams (HCI commands, events and data) are generally received with <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2), which returns the next datagram with its return address. Raw HCI sockets can also be used to control HCI nodes.</p>
<p>The Bluetooth raw HCI socket address is defined as follows:</p> <pre>/* Bluetooth version of struct sockaddr for raw HCI sockets */
struct sockaddr_hci {
        u_char	hci_len;      /* total length */
        u_char	hci_family;   /* address family */
	char	hci_node[32]; /* address (size == NG_NODESIZ ) */
};</pre> <p>Raw HCI sockets support a number of <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests such as:</p>
<dl> 
<dt><code>SIOC_HCI_RAW_NODE_GET_STATE</code></dt> 
<dd>Returns current state for the HCI node.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_INIT</code></dt> 
<dd>Turn on “inited” bit for the HCI node.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_GET_DEBUG</code></dt> 
<dd>Returns current debug level for the HCI node.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_SET_DEBUG</code></dt> 
<dd>Sets current debug level for the HCI node.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_GET_BUFFER</code></dt> 
<dd>Returns current state of data buffers for the HCI node.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_GET_BDADDR</code></dt> 
<dd>Returns BD_ADDR for the HCI node.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_GET_FEATURES</code></dt> 
<dd>Returns the list of features supported by hardware for the HCI node.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_GET_STAT</code></dt> 
<dd>Returns various statistic counters for the HCI node.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_RESET_STAT</code></dt> 
<dd>Resets all statistic counters for the HCI node to zero.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_FLUSH_NEIGHBOR_CACHE</code></dt> 
<dd>Remove all neighbor cache entries for the HCI node.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_GET_NEIGHBOR_CACHE</code></dt> 
<dd>Returns content of the neighbor cache for the HCI node.</dd> 
<dt><code>SIOC_HCI_RAW_NODE_GET_CON_LIST</code></dt> 
<dd>Returns list of active baseband connections (i.e., ACL and SCO links) for the HCI node.</dd> 
<dt>SIOC_HCI_RAW_NODE_GET_LINK_POLICY_MASK</dt> 
<dd>Returns current link policy settings mask for the HCI node.</dd> 
<dt>SIOC_HCI_RAW_NODE_SET_LINK_POLICY_MASK</dt> 
<dd>Sets current link policy settings mask for the HCI node.</dd> 
<dt>SIOC_HCI_RAW_NODE_GET_PACKET_MASK</dt> 
<dd>Returns current packet mask for the HCI node.</dd> 
<dt>SIOC_HCI_RAW_NODE_SET_PACKET_MASK</dt> 
<dd>Sets current packet mask for the HCI node.</dd> 
<dt>SIOC_HCI_RAW_NODE_GET_ROLE_SWITCH</dt> 
<dd>Returns current value of the role switch parameter for the HCI node.</dd> 
<dt>SIOC_HCI_RAW_NODE_SET_ROLE_SWITCH</dt> 
<dd>Sets new value of the role switch parameter for the HCI node.</dd>
</dl>
<p>The <var>net.bluetooth.hci.sockets.raw.ioctl_timeout</var> variable, that can be examined and set via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), controls the control request timeout (in seconds) for raw HCI sockets.</p>
<p>Raw HCI sockets support filters. The application can filter certain HCI datagram types. For HCI event datagrams the application can set additional filter. The raw HCI socket filter defined as follows:</p> <pre>/*
 * Raw HCI socket filter.
 *
 * For packet mask use (1 &lt;&lt; (HCI packet indicator - 1))
 * For event mask use (1 &lt;&lt; (Event - 1))
 */

struct ng_btsocket_hci_raw_filter {
        bitstr_t bit_decl(packet_mask, 32);
        bitstr_t bit_decl(event_mask, (NG_HCI_EVENT_MASK_SIZE * 8));
};</pre> <p>The <code>SO_HCI_RAW_FILTER</code> option defined at <code>SOL_HCI_RAW</code> level can be used to obtain via <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2) or change via <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) raw HCI socket's filter.</p> <h2><code>BLUETOOTH_PROTO_L2CAP protocol</code></h2>
<p>The Bluetooth L2CAP socket address is defined as follows:</p> <pre>/* Bluetooth version of struct sockaddr for L2CAP sockets */
struct sockaddr_l2cap {
        u_char    l2cap_len;    /* total length */
        u_char    l2cap_family; /* address family */
        uint16_t  l2cap_psm;    /* Protocol/Service Multiplexor */
        bdaddr_t  l2cap_bdaddr; /* address */
};</pre> <h3><code>SOCK_RAW L2CAP sockets</code></h3>
<p>Implemented by <code>btsock_l2c_raw</code> Netgraph type. Raw L2CAP sockets do not provide access to raw L2CAP datagrams. These sockets used to control L2CAP nodes and to issue special L2CAP requests such as <code>ECHO_REQUEST</code> and <code>GET_INFO</code> request.</p>
<p>Raw L2CAP sockets support number of <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) requests such as:</p>
<dl> 
<dt><code>SIOC_L2CAP_NODE_GET_FLAGS</code></dt> 
<dd>Returns current state for the L2CAP node.</dd> 
<dt><code>SIOC_L2CAP_NODE_GET_DEBUG</code></dt> 
<dd>Returns current debug level for the L2CAP node.</dd> 
<dt><code>SIOC_L2CAP_NODE_SET_DEBUG</code></dt> 
<dd>Sets current debug level for the L2CAP node.</dd> 
<dt><code>SIOC_L2CAP_NODE_GET_CON_LIST</code></dt> 
<dd>Returns list of active baseband connections (i.e., ACL links) for the L2CAP node.</dd> 
<dt><code>SIOC_L2CAP_NODE_GET_CHAN_LIST</code></dt> 
<dd>Returns list of active channels for the L2CAP node.</dd> 
<dt><code>SIOC_L2CAP_NODE_GET_AUTO_DISCON_TIMO</code></dt> 
<dd>Returns current value of the auto disconnect timeout for the L2CAP node.</dd> 
<dt><code>SIOC_L2CAP_NODE_SET_AUTO_DISCON_TIMO</code></dt> 
<dd>Sets current value of the auto disconnect timeout for the L2CAP node.</dd> 
<dt><code>SIOC_L2CAP_L2CA_PING</code></dt> 
<dd>Issues L2CAP <code>ECHO_REQUEST</code>.</dd> 
<dt><code>SIOC_L2CAP_L2CA_GET_INFO</code></dt> 
<dd>Issues L2CAP <code>GET_INFO</code> request.</dd>
</dl>
<p>The <var>net.bluetooth.l2cap.sockets.raw.ioctl_timeout</var> variable, that can be examined and set via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), controls the control request timeout (in seconds) for raw L2CAP sockets.</p> <h3><code>SOCK_SEQPACKET L2CAP sockets</code></h3>
<p>Implemented by <code>btsock_l2c</code> Netgraph type. L2CAP sockets are either “active” or “passive”. Active sockets initiate connections to passive sockets. By default, L2CAP sockets are created active; to create a passive socket, the <a href="/docs/linux/man/2-listen/">listen</a>(2) system call must be used after binding the socket with the <a href="/docs/linux/man/2-bind/">bind</a>(2) system call. Only passive sockets may use the <a href="/docs/linux/man/2-accept/">accept</a>(2) call to accept incoming connections. Only active sockets may use the <a href="/docs/linux/man/2-connect/">connect</a>(2) call to initiate connections.</p>
<p>L2CAP sockets support “wildcard addressing”. In this case, socket must be bound to <code>NG_HCI_BDADDR_ANY</code> address. Note that PSM (Protocol/Service Multiplexor) field is always required. Once a connection has been established, the socket's address is fixed by the peer entity's location. The address assigned to the socket is the address associated with the Bluetooth device through which packets are being transmitted and received, and PSM (Protocol/Service Multiplexor).</p>
<p>L2CAP sockets support number of options defined at <code>SOL_L2CAP</code> level which can be set with <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) and tested with <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2):</p>
<dl> 
<dt><code>SO_L2CAP_IMTU</code></dt> 
<dd>Get (set) maximum payload size the local socket is capable of accepting.</dd> 
<dt><code>SO_L2CAP_OMTU</code></dt> 
<dd>Get maximum payload size the remote socket is capable of accepting.</dd> 
<dt><code>SO_L2CAP_IFLOW</code></dt> 
<dd>Get incoming flow specification for the socket. <p>Not implemented.</p> </dd> 
<dt><code>SO_L2CAP_OFLOW</code></dt> 
<dd>Get (set) outgoing flow specification for the socket. <p>Not implemented.</p> </dd> 
<dt><code>SO_L2CAP_FLUSH</code></dt> 
<dd>Get (set) value of the flush timeout. <p>Not implemented.</p> </dd>
</dl> <h2><code>BLUETOOTH_PROTO_RFCOMM protocol</code></h2>
<p>The Bluetooth RFCOMM socket address is defined as follows:</p> <pre>/* Bluetooth version of struct sockaddr for RFCOMM sockets */
struct sockaddr_rfcomm {
        u_char   rfcomm_len;     /* total length */
        u_char   rfcomm_family;  /* address family */
        bdaddr_t rfcomm_bdaddr;  /* address */
        uint8_t  rfcomm_channel; /* channel */
};</pre> <h3><code>SOCK_STREAM RFCOMM sockets</code></h3>
<p>Note that RFCOMM sockets do not have associated Netgraph node type. RFCOMM sockets are implemented as additional layer on top of L2CAP sockets. RFCOMM sockets are either “active” or “passive”. Active sockets initiate connections to passive sockets. By default, RFCOMM sockets are created active; to create a passive socket, the <a href="/docs/linux/man/2-listen/">listen</a>(2) system call must be used after binding the socket with the <a href="/docs/linux/man/2-bind/">bind</a>(2) system call. Only passive sockets may use the <a href="/docs/linux/man/2-accept/">accept</a>(2) call to accept incoming connections. Only active sockets may use the <a href="/docs/linux/man/2-connect/">connect</a>(2) call to initiate connections.</p>
<p>RFCOMM sockets support “wildcard addressing”. In this case, socket must be bound to <code>NG_HCI_BDADDR_ANY</code> address. Note that RFCOMM channel field is always required. Once a connection has been established, the socket's address is fixed by the peer entity's location. The address assigned to the socket is the address associated with the Bluetooth device through which packets are being transmitted and received, and RFCOMM channel.</p>
<p>The following options, which can be tested with <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2) call, are defined at <code>SOL_RFCOMM</code> level for RFCOMM sockets:</p>
<dl> 
<dt><code>SO_RFCOMM_MTU</code></dt> 
<dd>Returns the maximum transfer unit size (in bytes) for the underlying RFCOMM channel. Note that application still can write/read bigger chunks to/from the socket.</dd> 
<dt><code>SO_RFCOMM_FC_INFO</code></dt> 
<dd>Return the flow control information for the underlying RFCOMM channel.</dd>
</dl>
<p>The <var>net.bluetooth.rfcomm.sockets.stream.timeout</var> variable, that can be examined and set via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), controls the connection timeout (in seconds) for RFCOMM sockets.</p> <h2>HOOKS</h2>
<p>These node types support hooks with arbitrary names (as long as they are unique) and always accept hook connection requests.</p> <h2>NETGRAPH CONTROL MESSAGES</h2>
<p>These node types support the generic control messages.</p> <h2>SHUTDOWN</h2>
<p>These nodes are persistent and cannot be shut down.</p> <h2>SEE ALSO</h2>
<p>btsockstat(1), <a href="/docs/linux/man/2-socket/">socket</a>(2), netgraph(4), ng_bluetooth(4), ng_hci(4), ng_l2cap(4), ngctl(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>ng_btsocket</code> module was implemented in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Maksim Yevmenkin &lt;<a href="mailto:m_evmenkin@yahoo.com">m_evmenkin@yahoo.com</a>&gt;</p> <h2>BUGS</h2>
<p>Most likely. Please report if found.</p>
