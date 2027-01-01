---
title: "rte_flow_attr(3)"
name: "rte_flow_attr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_attr/"
description: "rte_flow_attr"
---

<p>rte_flow_attr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t group uint32_t priority uint32_t ingress:1 uint32_t egress:1 uint32_t transfer:1 uint32_t reserved:29</p><h2>Detailed Description</h2>
<p>Flow rule attributes.</p>

<p>Priorities are set on a per rule based within groups.</p>

<p>Lower values denote higher priority, the highest priority for a flow rule is 0, so that a flow that matches for than one rule, the rule with the lowest priority value will always be matched.</p>

<p>Although optional, applications are encouraged to group similar rules as much as possible to fully take advantage of hardware capabilities (e.g. optimized matching) and work around limitations (e.g. a single pattern type possibly allowed in a given group). Applications should be aware that groups are not linked by default, and that they must be explicitly linked by the application using the JUMP action.</p>

<p>Priority levels are arbitrary and up to the application, they do not need to be contiguous nor start from 0, however the maximum number varies between devices and may be affected by existing flow rules.</p>

<p>If a packet is matched by several rules of a given group for a given priority level, the outcome is undefined. It can take any path, may be duplicated or even cause unrecoverable errors.</p>

<p>Note that support for more than a single group and priority level is not guaranteed.</p>

<p>At vNIC / ethdev level, flow rules can apply to inbound and / or outbound traffic (ingress / egress), with respect to the vNIC / ethdev in question. At embedded switch level, flow rules apply to all traffic seen by it unless fitting meta items are used to set concrete traffic source(s).</p>

<p>Several pattern items and actions are valid and can be used in both directions. Those valid for only one direction are described as such.</p>

<p>At least one direction must be specified.</p>

<p>Specifying both directions at once for a given rule is not recommended but may be valid in a few cases.</p>
<p>Definition at line <b>89</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t group</h3>
<p>A group is a superset of multiple rules. The default group is 0 and is processed for all packets. Rules in other groups are processed only if the group is chained by a jump action from a previously matched rule. It means the group hierarchy is made by the flow rules, and the group 0 is the hierarchy root. Note there is no automatic dead loop protection.</p>
<p><b>See also</b></p>
<p><b>rte_flow_action_jump</b></p>
<p>Definition at line <b>100</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t priority</h3>
<p>Rule priority level within group.</p>
<p>Definition at line <b>101</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t ingress</h3>
<p>The rule in question applies to ingress traffic (non-&quot;transfer&quot;).</p>
<p>Definition at line <b>105</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t egress</h3>
<p>The rule in question applies to egress traffic (non-&quot;transfer&quot;).</p>
<p>Definition at line <b>109</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t transfer</h3>
<p>Instead of simply matching the properties of traffic as it would appear on a given DPDK port ID, enabling this attribute transfers a flow rule to the lowest possible level of any device endpoints found in the pattern.</p>

<p>When supported, this effectively enables an application to re-route traffic not necessarily intended for it (e.g. coming from or addressed to different physical ports, VFs or applications) at the device level.</p>

<p>The application should match traffic originating from precise locations. See items PORT_REPRESENTOR and REPRESENTED_PORT.</p>

<p>Managing &quot;transfer&quot; flows requires that the user communicate them through a suitable port.</p>
<p><b>See also</b></p>
<p><b>rte_flow_pick_transfer_proxy()</b>.</p>
<p>Definition at line <b>127</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved, must be zero.</p>
<p>Definition at line <b>128</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
