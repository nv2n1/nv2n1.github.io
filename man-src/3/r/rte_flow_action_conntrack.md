---
title: "rte_flow_action_conntrack(3)"
name: "rte_flow_action_conntrack"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_conntrack/"
description: "rte_flow_action_conntrack"
---

<p>rte_flow_action_conntrack</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t peer_port uint32_t is_original_dir:1 uint32_t enable:1 uint32_t live_connection:1 uint32_t selective_ack:1 uint32_t challenge_ack_passed:1 uint32_t last_direction:1 uint32_t liberal_mode:1 enum rte_flow_conntrack_state state uint8_t max_ack_window uint8_t retransmission_limit struct rte_flow_tcp_dir_param original_dir struct rte_flow_tcp_dir_param reply_dir uint16_t last_window uint32_t last_seq uint32_t last_ack uint32_t last_end</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ACTION_TYPE_CONNTRACK</p>

<p>Configuration and initial state for the connection tracking module. This structure could be used for both setting and query. All fields should be in host byte order.</p>
<p>Definition at line <b>4027</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t peer_port</h3>
<p>The peer port number, can be the same port.</p>
<p>Definition at line <b>4029</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t is_original_dir</h3>
<p>Direction of this connection when creating a flow rule, the value only affects the creation of subsequent flow rules.</p>
<p>Definition at line <b>4034</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t enable</h3>
<p>Enable / disable the conntrack HW module. When disabled, the result will always be RTE_FLOW_CONNTRACK_FLAG_DISABLED. In this state the HW will act as passthrough. It only affects this conntrack object in the HW without any effect to the other objects.</p>
<p>Definition at line <b>4042</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t live_connection</h3>
<p>At least one ack was seen after the connection was established.</p>
<p>Definition at line <b>4044</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t selective_ack</h3>
<p>Enable selective ACK on this connection.</p>
<p>Definition at line <b>4046</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t challenge_ack_passed</h3>
<p>A challenge ack has passed.</p>
<p>Definition at line <b>4048</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t last_direction</h3>
<p>1: The last packet is seen from the original direction. 0: The last packet is seen from the reply direction.</p>
<p>Definition at line <b>4053</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t liberal_mode</h3>
<p>No TCP check will be done except the state change.</p>
<p>Definition at line <b>4055</b> of file <b>rte_flow.h</b>.</p> <h3>enum <b>rte_flow_conntrack_state</b> state</h3>
<p>The current state of this connection.</p>
<p>Definition at line <b>4057</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t max_ack_window</h3>
<p>Scaling factor for maximal allowed ACK window.</p>
<p>Definition at line <b>4059</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t retransmission_limit</h3>
<p>Maximal allowed number of retransmission times.</p>
<p>Definition at line <b>4061</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_tcp_dir_param</b> original_dir</h3>
<p>TCP parameters of the original direction.</p>
<p>Definition at line <b>4063</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_tcp_dir_param</b> reply_dir</h3>
<p>TCP parameters of the reply direction.</p>
<p>Definition at line <b>4065</b> of file <b>rte_flow.h</b>.</p> <h3>uint16_t last_window</h3>
<p>The window value of the last packet passed this conntrack.</p>
<p>Definition at line <b>4067</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t last_seq</h3>
<p>The sequence of the last packet passed this conntrack.</p>
<p>Definition at line <b>4070</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t last_ack</h3>
<p>The acknowledgment of the last packet passed this conntrack.</p>
<p>Definition at line <b>4072</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t last_end</h3>
<p>The total value ACK + payload length of the last packet passed this conntrack.</p>
<p>Definition at line <b>4077</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
