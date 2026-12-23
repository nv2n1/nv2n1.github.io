---
title: "netshaper(8)"
name: "netshaper"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netshaper/"
description: "netshaper – show / manipulate network device hardware shaping configuration"
---

<p>netshaper – show / manipulate network device hardware shaping configuration</p> <h2>SYNOPSIS</h2>
<p>netshaper [ OPTIONS ] { COMMAND | help }</p><p>OPTIONS := { -V[ersion] | -c[olor] | -help }</p><p>netshaper set dev DEV handle scope HANDLE_SCOPE [ id HANDLE_ID ] [ bw-min BW_MIN ] [ bw-max BW_MAX ] [ weight WEIGHT ]</p><p>netshaper { show | delete } dev DEV handle scope HANDLE_SCOPE [ id HANDLE_ID ]</p><p>netshaper group dev DEV handle scope { node | netdev } [ id HANDLE_ID ] [ parent scope { netdev [ id PARENT_ID ] | node id PARENT_ID } ] [ bw-min BW_MIN ] [ bw-max BW_MAX ] [ weight WEIGHT ] leaves LEAF_SPEC [ LEAF_SPEC ... ]</p><p>LEAF_SPEC := scope queue id ID [ weight WEIGHT ] [ priority PRIO ]</p><h2>DESCRIPTION</h2>
<p><b>netshaper</b> allows configuration and management of hardware rate limiting (shaping) capabilities available on network devices. The API provides control over shapers at different levels including network devices, queues, and scheduling nodes, enabling manipulation of the device's scheduling tree.</p>
<p>Each shaper is uniquely identified within a device by a <i>handle</i>, which consists of a <i>scope</i> and an optional <i>id</i>. Depending on the scope value, shapers are attached to specific hardware objects:</p>

<dl> 
<dt><b>netdev</b></dt> 
<dd>Shapers attached to the entire network device. The <i>id</i> parameter is optional for this scope (defaults to 0 if not specified).  </dd> 
<dt><b>queue</b></dt> 
<dd>Shapers attached to specific device queues. The <i>id</i> parameter is required and specifies the queue number.  </dd> 
<dt><b>node</b></dt> 
<dd>Intermediate scheduling nodes that can be placed at arbitrary locations in the scheduling tree. The <i>id</i> parameter is required for <b>set</b>, <b>show</b>, and <b>delete</b> commands. For the <b>group</b> command it is optional; if omitted, the kernel auto-assigns one.  </dd>
</dl> <h2>COMMANDS</h2> <h3><b>netshaper set</b></h3>
<p>- Create or update a shaper configuration</p>
<p>Creates or updates a shaper with the specified parameters. At least one of <b>bw-min</b>, <b>bw-max</b>, or <b>weight</b> must be provided. The <i>id</i> parameter is required for queue and node scopes and optional for netdev scope.</p>
 <h3><b>netshaper show</b></h3>
<p>- Display shaper information</p>
<p>Shows the current configuration of the specified shaper, including bandwidth limits, weight, and parent information.</p>
 <h3><b>netshaper delete</b></h3>
<p>- Remove a shaper configuration</p>
<p>Removes the specified shaper configuration from the device.</p>
 <h3><b>netshaper group</b></h3>
<p>- Create a scheduling hierarchy</p>
<p>Creates a scheduling group by binding one or more queue leaf shapers to a netdev or node handle in a single operation. The command specifies the target handle, its parent, optional bandwidth and weight parameters, and the set of queue leaves to attach.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><b>dev</b><i> DEV</i></dt> 
<dd>Specifies the network device name on which to operate.  </dd> 
<dt><b>handle</b></dt> 
<dd>Defines the shaper handle consisting of:  </dd>
</dl> <dl> 
<dt><b>scope</b><i> HANDLE_SCOPE</i></dt> 
<dd>The shaper scope, which can be: <b>netdev</b> (device-level shaper), <b>queue</b> (queue-level shaper), or <b>node</b> (scheduling node shaper).  </dd> 
<dt><b>id</b><i> HANDLE_ID</i></dt> 
<dd>Numeric identifier for the shaper. Required for <b>queue</b> and <b>node</b> scopes. Optional for <b>netdev</b> scope (defaults to 0). For the <b>group</b> command, node <i>id</i> may be omitted to let the kernel auto-assign one.</dd>
</dl> 
<dl> 
<dt><b>bw-min</b><i> BW_MIN</i></dt> 
<dd>Minimum guaranteed bandwidth for the shaper. Accepts values with suffixes: <b>kbit</b>, <b>mbit</b>, <b>gbit</b> for kilobits, megabits, and gigabits per second respectively.  </dd> 
<dt><b>bw-max</b><i> BW_MAX</i></dt> 
<dd>Maximum bandwidth limit for the shaper. Accepts the same suffixes as <b>bw-min</b>.  </dd> 
<dt><b>weight</b><i> WEIGHT</i></dt> 
<dd>Scheduling weight for the shaper, used for weighted fair sharing among siblings under the same parent node. Value is an unsigned integer.  </dd> 
<dt><b>parent</b></dt> 
<dd>Defines the parent for the <b>group</b> command. The parent scope must be <b>node</b> or <b>netdev</b>; <b>queue</b> is not valid as a parent scope. For parent scope <b>node</b>, <i>id</i> is required. For parent scope <b>netdev</b>, <i>id</i> is optional. When omitted, the parent is inherited from the leaves' current parent, which requires all leaves to share the same parent.  </dd> 
<dt><b>leaves</b></dt> 
<dd>Specifies one or more leaf shapers to attach to the group. Each leaf must use scope <b>queue</b>; no other scope is accepted for leaves. Each leaf is given as <b>scope queue id </b><i>ID,</i> with optional <b>weight</b> and <b>priority</b> parameters for per-queue scheduling within the group. Multiple leaves can be specified in sequence.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>-Version</b></dt> 
<dd>Print the version of the <b>netshaper</b> utility and exit.  </dd> 
<dt><b>-c</b>[<b>color</b>] = {<b>always</b> | <b>auto</b> | <b>never</b>}</dt> 
<dd>Configure color output. If the parameter is omitted or <b>always</b>, color output is enabled regardless of stdout state. If the parameter is <b>auto</b>, stdout is checked to be a terminal before enabling color output. If the parameter is <b>never</b>, color output is disabled. If specified multiple times, the last one takes precedence.  </dd> 
<dt><b>-help</b></dt> 
<dd>Display usage information and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>Example 1: Create a device-level shaper</b></dt> 
<dd> <pre># netshaper set dev foo handle scope netdev bw-max 10gbit</pre> </dd>
</dl>
<p>Creates a netdev-scoped shaper with maximum bandwidth of 10 Gbit/s.</p>

<dl> 
<dt><b>Example 2: Set bandwidth and weight on a queue shaper</b></dt> 
<dd> <pre># netshaper set dev foo handle scope queue id 0 \
    bw-min 1gbit bw-max 5gbit weight 10</pre> </dd>
</dl>
<p>Creates a queue-scoped shaper on queue 0 with minimum/maximum bandwidth limits and a scheduling weight.</p>

<dl> 
<dt><b>Example 3: Show shaper configuration</b></dt> 
<dd> <pre># netshaper show dev foo handle scope netdev</pre> </dd>
</dl>
<p>Displays the current shaper configuration for the specified device and handle.</p>

<dl> 
<dt><b>Example 4: Create a scheduling hierarchy with group</b></dt> 
<dd> <pre># netshaper group dev foo handle scope node \
    parent scope netdev bw-max 10gbit \
    leaves scope queue id 0 weight 3 \
    scope queue id 1 weight 2</pre> </dd>
</dl>
<p>Creates a node shaper under the netdev parent, grouping queues 0 and 1 as leaves. The 10 Gbit/s cap applies to the node itself.</p>

<dl> 
<dt><b>Example 5: Delete shaper configuration</b></dt> 
<dd> <pre># netshaper delete dev foo handle scope netdev</pre> </dd>
</dl>
<p>Removes the specified shaper configuration.</p>
 <h2>NOTES</h2>
<ul> <li>For <b>netdev</b> scope, the <i>id</i> parameter is optional and defaults to 0 if not specified.</li> <li>For <b>queue</b> and <b>node</b> scopes, the <i>id</i> parameter is required. For the <b>group</b> command, node <i>id</i> may be omitted to let the kernel auto-assign one.</li> <li>Bandwidth values support standard suffixes: <b>kbit</b> (kilobits per second), <b>mbit</b> (megabits per second), <b>gbit</b> (gigabits per second).</li> <li>The <b>group</b> command attaches queue leaves to a netdev or node handle in a single atomic operation.  </li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-ip-link/">ip-link</a></b>(8), <b><a href="/docs/linux/man/8-tc/">tc</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Erni Sri Satya Vennela &lt;ernis@linux.microsoft.com&gt; <br/> Mohsin Bashir &lt;hmohsin@meta.com&gt;</p>
