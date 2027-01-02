---
title: "rte_graph_feature_arc_num_enabled_features(3)"
name: "rte_graph_feature_arc_num_enabled_features"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_graph_feature_arc_num_enabled_features/"
description: "rte_graph_feature_arc.h"
---

<p>rte_graph_feature_arc.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assert.h&gt;
#include &lt;errno.h&gt;
#include &lt;signal.h&gt;
#include &lt;stddef.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_graph.h&gt;
#include &lt;rte_rcu_qsbr.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_graph_feature_register struct rte_graph_feature_arc_register</p><h3>Macros</h3><pre><code>#define RTE_GRAPH_FEATURE_ARC_NAMELEN RTE_NODE_NAMESIZE
#define RTE_GRAPH_FEATURE_ARC_INITIALIZER ((rte_graph_feature_arc_t)UINT16_MAX)
#define RTE_GRAPH_FEATURE_REGISTER(reg)
#define RTE_GRAPH_FEATURE_ARC_REGISTER(reg)</code></pre><h3>Typedefs</h3><pre><code>typedef uint16_t rte_graph_feature_arc_t
typedef uint8_t rte_graph_feature_t
typedef uint32_t rte_graph_feature_data_t
typedef void(* rte_graph_feature_change_notifier_cb_t) (const char *arc_name, const char *feature_name, rte_node_t feature_node_id, uint32_t index, bool enable_disable, uint16_t app_cookie)
typedef uint16_t(* rte_graph_feature_override_index_cb_t) (void)</code></pre><h3>Functions</h3><pre><code>__rte_experimental int rte_graph_feature_arc_init (uint16_t num_feature_arcs)
__rte_experimental int rte_graph_feature_arc_create (struct rte_graph_feature_arc_register *reg, rte_graph_feature_arc_t *_arc)
__rte_experimental int rte_graph_feature_arc_lookup_by_name (const char *arc_name, rte_graph_feature_arc_t *_arc)
__rte_experimental int rte_graph_feature_add (struct rte_graph_feature_register *feat_reg)
__rte_experimental int rte_graph_feature_enable (rte_graph_feature_arc_t _arc, uint32_t index, const char *feature_name, uint16_t app_cookie, struct rte_rcu_qsbr *qsbr)
__rte_experimental int rte_graph_feature_disable (rte_graph_feature_arc_t _arc, uint32_t index, const char *feature_name, struct rte_rcu_qsbr *qsbr)
__rte_experimental int rte_graph_feature_lookup (rte_graph_feature_arc_t arc, const char *feature_name, rte_graph_feature_t *feature)
__rte_experimental int rte_graph_feature_arc_destroy (rte_graph_feature_arc_t _arc)
__rte_experimental int rte_graph_feature_arc_cleanup (void)
__rte_experimental uint32_t rte_graph_feature_arc_num_features (rte_graph_feature_arc_t _arc)
__rte_experimental uint32_t rte_graph_feature_arc_num_enabled_features (rte_graph_feature_arc_t _arc)
__rte_experimental char * rte_graph_feature_arc_feature_to_name (rte_graph_feature_arc_t _arc, rte_graph_feature_t feature)
__rte_experimental int rte_graph_feature_arc_feature_to_node (rte_graph_feature_arc_t _arc, rte_graph_feature_t feature, rte_node_t *node)
__rte_experimental uint32_t rte_graph_feature_arc_names_get (char *arc_names[])</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> All functions in this file may be changed or removed without prior notice.</p>
<p>Graph Feature Arc API</p>

<p>Define APIs and structures/variables with respect to feature arc</p>

<ul> <li>Feature arc(s)</li> <li>Feature(s)</li>
</ul>
<p>In a typical network stack, often a protocol must be first enabled in control plane before any packet is steered for its processing in the dataplane. For eg: incoming IPv4 packets are routed only after a valid IPv4 address is assigned to the received interface. In other words, often packets received on an interface need to be steered to protocol not based on the packet content but based on whether the protocol is configured on the interface or not.</p>

<p>Protocols can be enabled/disabled multiple times at runtime in the control plane. Protocols enabled on one interface may not be enabled on another interface.</p>

<p>When more than one protocols are present in a networking layer (say IPv4, IP tables, IPsec etc), it becomes imperative to steer packets (in dataplane) across each protocol processing in a defined sequential order. In ingress direction, stack decides to perform IPsec decryption first before IP validation while in egress direction IPsec encryption is performed after IP forwarding. In the case of IP tables, users can enable rules in any protocol order i.e. pre-routing or post-routing etc. This implies that protocols are configured differently at each networking layer and in each traffic direction.</p>

<p>A feature arc represents an ordered list of features/protocols nodes at the given networking layer and in a given direction. It provides a high level abstraction to enable/disable features on an index at runtime and provide a mechanism to steer packets across these feature nodes in a generic manner. Here index corresponds to either interface index, route index, flow index or classification index etc. as it is deemed suitable to configure protocols at the networking layer. Some typical examples of protocols which are configured based on</p>

<ul> <li>Interface Index (like IPv4 VRF, Port mirroring, Port based IPsec etc)</li> <li>Routes Index (like Route based IPsec etc)</li> <li>Flow index (like SDN)</li> <li>Classification Index (like ACL based protocol steering)</li>
</ul>
<p>Feature arc also provides a way to steer packets from in-built DPDK <i>feature nodes</i> to out-of-tree <i>feature nodes</i> and vice-versa without any code changes required in DPDK in-built node's fast path functions. This way it allows application to override default packet path defined by in-built DPDK nodes.</p>

<p>Features enabled on one index may not be enabled on another index hence packets received on an interface &quot;X&quot; should be treated independently from packets received on interface &quot;Y&quot;.</p>

<p>A given feature might consume packet (if it's configured to consume) or may forward it to next enabled feature. For instance, &quot;IPsec input&quot; feature may consume/drop all packets with &quot;Protect&quot; policy action while all packets with policy action as &quot;Bypass&quot; may be forwarded to next enabled feature (with in same feature arc)</p>

<p>A feature arc in a graph is represented via <i>start_node</i> and <i>end_feature_node</i>. Feature nodes are added between start_node and end_feature_node. Packets enter feature arc path via start_node while they exit from end_feature_node. Packets steering from start_node to feature nodes are controlled in control plane via <b>rte_graph_feature_enable()</b>, <b>rte_graph_feature_disable()</b>.</p>

<p>This library facilitates rte graph based applications to implement stack functionalities described above by providing &quot;edge&quot; to the next enabled feature node in fast path</p>

<p>In order to use feature-arc APIs, applications needs to do following in control plane:</p>
<ul> <li>Create feature arc object using <b>RTE_GRAPH_FEATURE_ARC_REGISTER()</b></li> <li>New feature nodes (In-built or out-of-tree) can be added to an arc via <b>RTE_GRAPH_FEATURE_REGISTER()</b>. <b>RTE_GRAPH_FEATURE_REGISTER()</b> has <b>rte_graph_feature_register::runs_after</b> and <b>rte_graph_feature_register::runs_before</b> to specify protocol ordering constraints.</li> <li>Before calling <b>rte_graph_create()</b>, <b>rte_graph_feature_arc_init()</b> API must be called. If <b>rte_graph_feature_arc_init()</b> is not called by application, feature arc library has no affect.</li> <li>Features can be enabled/disabled on any index at runtime via <b>rte_graph_feature_enable()</b>, <b>rte_graph_feature_disable()</b>.</li> <li>Feature arc can be destroyed via <b>rte_graph_feature_arc_destroy()</b></li>
</ul>
<p>If a given feature likes to control number of indexes (which is higher than <b>rte_graph_feature_arc_register::max_indexes</b>) it can do so by setting <b>rte_graph_feature_register::override_index_cb()</b>. As part of <b>rte_graph_feature_arc_init()</b>, all <b>rte_graph_feature_register::override_index_cb()</b>, if set, are called and with maximum value returned by any of the feature is used for <b>rte_graph_feature_arc_create()</b></p>

<p>Before enabling a feature, control plane might allocate certain resources (like VRF table for IP lookup or IPsec SA for inbound policy etc). A reference of allocated resource can be passed from control plane to dataplane via <i>app_cookie</i> argument in <b>rte_graph_feature_enable()</b>. A corresponding dataplane API <b>rte_graph_feature_data_app_cookie_get()</b> can be used to retrieve same cookie in fast path.</p>

<p>When a feature is disabled, resources allocated during feature enable can be safely released via registering a callback in <b>rte_graph_feature_register::notifier_cb()</b>. See fast path synchronization section below for more details.</p>

<p>If current feature node is not consuming packet, it might want to send it to next enabled feature. Depending upon current node is a:</p>
<ul> <li>start_node (via <b>rte_graph_feature_data_first_feature_get()</b>)</li> <li>feature nodes added between start_node and end_node (via <b>rte_graph_feature_data_next_feature_get()</b>)</li> <li>end_feature_node (must not call any feature arc steering APIs) as from this node packet exits feature arc</li>
</ul>
<p>Above APIs deals with fast path object: feature_data (struct <b>rte_graph_feature_data</b>), which is unique for every index per feature with in a feature arc. It holds three data fields: next node edge, next enabled feature data and app_cookie.</p>

<p><b>rte_mbuf</b> carries [feature_data] into feature arc specific mbuf dynamic field. See <b>rte_graph_feature_arc_mbuf_dynfields</b> and <b>rte_graph_feature_arc_mbuf_dynfields_get()</b> for more details.</p> <h3>Fast path synchronization</h3>
<p>Any feature enable/disable in control plane does not require stopping of worker cores. <b>rte_graph_feature_enable()</b>/rte_graph_feature_disable() APIs are almost thread-safe avoiding any RCU usage. Only condition when race condition could occur is when application is trying to enable/disable feature very fast for [feature, index] combination. In that case, application should use <b>rte_graph_feature_enable()</b>, <b>rte_graph_feature_disable()</b> APIs with RCU argument</p>

<p>RCU synchronization may also be required when application needs to free resources (using <b>rte_graph_feature_register::notifier_cb()</b>) which it may have allocated during feature enable. Resources can be freed only when no worker core is not acting on it.</p>

<p>If RCU argument to <b>rte_graph_feature_enable()</b>, <b>rte_graph_feature_disable()</b> is non-NULL, as part of APIs:</p>
<ul> <li><b>rte_rcu_qsbr_synchronize()</b> is called to synchronize all worker cores</li> <li>If set, <b>rte_graph_feature_register::notifier_cb()</b> is called in which application can safely release resources associated with [feature, index]</li>
</ul>
<p>It is application responsibility to pass valid RCU argument to APIs. It is recommended that application calls <b>rte_rcu_qsbr_quiescent()</b> after every iteration of rte_graph_walk()</p> <h3>Constraints</h3>
<ul> <li><b>rte_graph_feature_arc_init()</b>, <b>rte_graph_feature_arc_create()</b> and <b>rte_graph_feature_add()</b> must be called before <b>rte_graph_create()</b>.</li> <li><b>rte_graph_feature_enable()</b>, <b>rte_graph_feature_disable()</b> should be called after <b>rte_graph_create()</b></li> <li>Not more than 63 features can be added to a feature arc. There is no limit to number of feature arcs i.e. number of <b>RTE_GRAPH_FEATURE_ARC_REGISTER()</b></li> <li>There is also no limit for number of indexes (<b>rte_graph_feature_arc_register::max_indexes</b>). There is also a provision for each <b>RTE_GRAPH_FEATURE_REGISTER()</b> to override number of indexes via <b>rte_graph_feature_register::override_index_cb()</b></li> <li>A feature node cannot be part of more than one arc due to performance reason.</li>
</ul> <h3>Optional Usage</h3>
<p>Feature arc is added as an optional functionality to the graph library hence an application may choose not to use it by skipping explicit call to <b>rte_graph_feature_arc_init()</b>. In that case feature arc would be a no-op for application.</p>
<p>Definition in file <b>rte_graph_feature_arc.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_GRAPH_FEATURE_ARC_NAMELEN <b>RTE_NODE_NAMESIZE</b></h3>
<p>Length of feature arc name</p>
<p>Definition at line <b>206</b> of file <b>rte_graph_feature_arc.h</b>.</p> <h3>#define RTE_GRAPH_FEATURE_ARC_INITIALIZER ((<b>rte_graph_feature_arc_t</b>)UINT16_MAX)</h3>
<p>Initializer values for ARC, Feature, Feature data</p>
<p>Definition at line <b>209</b> of file <b>rte_graph_feature_arc.h</b>.</p> <h3>#define RTE_GRAPH_FEATURE_REGISTER( reg)</h3>
<p><b>Value:</b></p>
<pre>    RTE_INIT(__rte_graph_feature_register_##reg)                                    \
    {                                                                               \
        __rte_graph_feature_register(&amp;reg, __func__, __LINE__);                 \
    }</pre>

<p>constructor to register feature to an arc</p>
<p>Definition at line <b>346</b> of file <b>rte_graph_feature_arc.h</b>.</p> <h3>#define RTE_GRAPH_FEATURE_ARC_REGISTER( reg)</h3>
<p><b>Value:</b></p>
<pre>    RTE_INIT(__rte_graph_feature_arc_register_##reg)                                \
    {                                                                               \
        __rte_graph_feature_arc_register(&amp;reg, __func__, __LINE__);             \
    }</pre>

<p>constructor to register a feature arc</p>
<p>Definition at line <b>353</b> of file <b>rte_graph_feature_arc.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint16_t <b>rte_graph_feature_arc_t</b></h3>
<p>rte_graph feature arc object</p>
<p>Definition at line <b>214</b> of file <b>rte_graph_feature_arc.h</b>.</p> <h3><b>typedef</b> uint8_t <b>rte_graph_feature_t</b></h3>
<p>rte_graph feature object</p>
<p>Definition at line <b>217</b> of file <b>rte_graph_feature_arc.h</b>.</p> <h3><b>typedef</b> uint32_t <b>rte_graph_feature_data_t</b></h3>
<p>rte_graph feature data object</p>
<p>Definition at line <b>220</b> of file <b>rte_graph_feature_arc.h</b>.</p> <h3><b>typedef</b> void(* rte_graph_feature_change_notifier_cb_t) (const char *arc_name, const char *feature_name, <b>rte_node_t</b> feature_node_id, uint32_t index, bool enable_disable, uint16_t app_cookie)</h3>
<p>feature notifier callback called when feature is enabled/disabled</p>
<p>Definition at line <b>223</b> of file <b>rte_graph_feature_arc.h</b>.</p> <h3><b>typedef</b> uint16_t(* rte_graph_feature_override_index_cb_t) (void)</h3>
<p>cb for overriding arc-&gt;max_indexes via <b>RTE_GRAPH_FEATURE_REGISTER()</b></p>
<p>Definition at line <b>231</b> of file <b>rte_graph_feature_arc.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_graph_feature_arc_init (uint16_t num_feature_arcs)</h3>
<p>Initialize feature arc subsystem</p>

<p>This API</p>
<ul> <li>Initializes feature arc module and alloc associated memory</li> <li>creates feature arc for every <b>RTE_GRAPH_FEATURE_ARC_REGISTER()</b></li> <li>Add feature node to a feature arc for every <b>RTE_GRAPH_FEATURE_REGISTER()</b></li> <li>Replaces all <b>RTE_NODE_REGISTER()</b>-&gt;process() functions for</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>Every start_node/end_feature_node provided in arc registration</dd> 
<dt> •</dt> 
<dd>Every feature node provided in feature registration</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>num_feature_arcs</i> Number of feature arcs that application wants to create by explicitly using &quot;rte_graph_feature_arc_create()&quot; API.</p>
<p>Number of <b>RTE_GRAPH_FEATURE_ARC_REGISTER()</b> should be excluded from this count as API internally calculates number of <b>RTE_GRAPH_FEATURE_ARC_REGISTER()</b>.</p>

<p>So, total number of supported arcs = num_feature_arcs + NUMBER_OF(RTE_GRAPH_FEATURE_ARC_REGISTER())</p>

<p><b>Returns</b></p>
<p>0: Success &lt;0: Failure</p>
<p>rte_graph_feature_arc_init(0) is valid call which will accommodates constructor based arc registration</p> <h3>__rte_experimental int rte_graph_feature_arc_create (struct <b>rte_graph_feature_arc_register</b> * reg, <b>rte_graph_feature_arc_t</b> * _arc)</h3>
<p>Create a feature arc.</p>

<p>This API can be skipped if <b>RTE_GRAPH_FEATURE_ARC_REGISTER()</b> is used</p>

<p><b>Parameters</b></p>
<p><i>reg</i> Pointer to struct <b>rte_graph_feature_arc_register</b>
<br/>
<i>_arc</i> Feature arc object</p>
<p><b>Returns</b></p>
<p>0: Success &lt;0: Failure</p> <h3>__rte_experimental int rte_graph_feature_arc_lookup_by_name (const char * arc_name, <b>rte_graph_feature_arc_t</b> * _arc)</h3>
<p>Get feature arc object with name</p>

<p><b>Parameters</b></p>
<p><i>arc_name</i> Feature arc name provided to successful <b>rte_graph_feature_arc_create()</b>
<br/>
<i>_arc</i> Feature arc object returned. Valid only when API returns SUCCESS</p>
<p><b>Returns</b></p>
<p>0: Success &lt;0: Failure.</p> <h3>__rte_experimental int rte_graph_feature_add (struct <b>rte_graph_feature_register</b> * feat_reg)</h3>
<p>Add a feature to already created feature arc.</p>

<p>This API is not required in case <b>RTE_GRAPH_FEATURE_REGISTER()</b> is used</p>

<p><b>Parameters</b></p>
<p><i>feat_reg</i> Pointer to struct <b>rte_graph_feature_register</b></p>
<p><i> Must be called before </i><b>rte_graph_create()</b><i> </i><b> </b><i> </i><b>rte_graph_feature_add()</b><i> is not allowed after call to </i><b>rte_graph_feature_enable()</b><i> so all features must be added before they can be enabled </i><b> </b><i> When called by application, then feature_node_id should be appropriately set as freg-&gt;feature_node_id = freg-&gt;feature_node-&gt;id; </i><b></b></p>

<p><b>Returns</b></p>
<p>0: Success &lt;0: Failure</p> <h3>__rte_experimental int rte_graph_feature_enable (<b>rte_graph_feature_arc_t</b> _arc, uint32_t index, const char * feature_name, uint16_t app_cookie, struct rte_rcu_qsbr * qsbr)</h3>
<p>Enable feature within a feature arc</p>

<p>Must be called after <b></b><b>rte_graph_create()</b><b></b><b>.</b></p>

<p><b>Parameters</b></p>
<p><i>_arc</i> Feature arc object returned by <b>rte_graph_feature_arc_create()</b> or <b>rte_graph_feature_arc_lookup_by_name()</b>
<br/>
<i>index</i> Application specific index. Can be corresponding to interface_id/port_id etc
<br/>
<i>feature_name</i> Name of the node which is already added via <b>rte_graph_feature_add()</b>
<br/>
<i>app_cookie</i> Application specific data which is retrieved in fast path
<br/>
<i>qsbr</i> RCU QSBR object. After enabling feature, API calls <b>rte_rcu_qsbr_synchronize()</b> followed by call to struct <b>rte_graph_feature_register::notifier_cb()</b>, if it is set, to notify feature caller This object can be passed NULL as well if no RCU synchronization is required</p>
<p><b>Returns</b></p>
<p>0: Success &lt;0: Failure</p> <h3>__rte_experimental int rte_graph_feature_disable (<b>rte_graph_feature_arc_t</b> _arc, uint32_t index, const char * feature_name, struct rte_rcu_qsbr * qsbr)</h3>
<p>Disable already enabled feature within a feature arc</p>

<p>Must be called after <b></b><b>rte_graph_create()</b><b></b><b>. API is </b><i>NOT</i><b> Thread-safe</b></p>

<p><b>Parameters</b></p>
<p><i>_arc</i> Feature arc object returned by <b>rte_graph_feature_arc_create()</b> or <b>rte_graph_feature_arc_lookup_by_name()</b>
<br/>
<i>index</i> Application specific index. Can be corresponding to interface_id/port_id etc
<br/>
<i>feature_name</i> Name of the node which is already added via <b>rte_graph_feature_add()</b>
<br/>
<i>qsbr</i> RCU QSBR object. After disabling feature, API calls <b>rte_rcu_qsbr_synchronize()</b> followed by call to struct RTE_GRAPH_FEATURE_ARC_REGISTER::notifier_cb(), if it is set, to notify feature caller. This object can be passed NULL as well if no RCU synchronization is required</p>
<p><b>Returns</b></p>
<p>0: Success &lt;0: Failure</p> <h3>__rte_experimental int rte_graph_feature_lookup (<b>rte_graph_feature_arc_t</b> arc, const char * feature_name, <b>rte_graph_feature_t</b> * feature)</h3>
<p>Get <b>rte_graph_feature_t</b> object from feature name</p>

<p><b>Parameters</b></p>
<p><i>arc</i> Feature arc object returned by <b>rte_graph_feature_arc_create()</b> or <b>rte_graph_feature_arc_lookup_by_name()</b>
<br/>
<i>feature_name</i> Feature name provided to <b>rte_graph_feature_add()</b>
<br/>
<i>feature</i> Feature object</p>
<p><b>Returns</b></p>
<p>0: Success &lt;0: Failure</p> <h3>__rte_experimental int rte_graph_feature_arc_destroy (<b>rte_graph_feature_arc_t</b> _arc)</h3>
<p>Delete feature_arc object</p>

<p><b>Parameters</b></p>
<p><i>_arc</i> Feature arc object returned by <b>rte_graph_feature_arc_create()</b> or <b>rte_graph_feature_arc_lookup_by_name()</b></p>
<p><b>Returns</b></p>
<p>0: Success &lt;0: Failure</p> <h3>__rte_experimental int rte_graph_feature_arc_cleanup (void )</h3>
<p>Cleanup all feature arcs</p>

<p><b>Returns</b></p>
<p>0: Success &lt;0: Failure</p> <h3>__rte_experimental uint32_t rte_graph_feature_arc_num_features (<b>rte_graph_feature_arc_t</b> _arc)</h3>
<p>Slow path API to know how many features are added (NOT enabled) within a feature arc</p>

<p><b>Parameters</b></p>
<p><i>_arc</i> Feature arc object</p>
<p><b>Returns</b></p>
<p>: Number of added features to arc</p> <h3>__rte_experimental uint32_t rte_graph_feature_arc_num_enabled_features (<b>rte_graph_feature_arc_t</b> _arc)</h3>
<p>Slow path API to know how many features are currently enabled within a feature arc across all indexes. If a single feature is enabled on all interfaces, this API would return &quot;number_of_interfaces&quot; as count (but not &quot;1&quot;)</p>

<p><b>Parameters</b></p>
<p><i>_arc</i> Feature arc object</p>
<p><b>Returns</b></p>
<p>: Number of enabled features across all indexes</p> <h3>__rte_experimental char * rte_graph_feature_arc_feature_to_name (<b>rte_graph_feature_arc_t</b> _arc, <b>rte_graph_feature_t</b> feature)</h3>
<p>Slow path API to get feature node name from <b>rte_graph_feature_t</b> object</p>

<p><b>Parameters</b></p>
<p><i>_arc</i> Feature arc object
<br/>
<i>feature</i> Feature object</p>
<p><b>Returns</b></p>
<p>: Name of the feature node</p> <h3>__rte_experimental int rte_graph_feature_arc_feature_to_node (<b>rte_graph_feature_arc_t</b> _arc, <b>rte_graph_feature_t</b> feature, <b>rte_node_t</b> * node)</h3>
<p>Slow path API to get corresponding <b>rte_node_t</b> from <b>rte_graph_feature_t</b></p>

<p><b>Parameters</b></p>
<p><i>_arc</i> Feature arc object
<br/>
<i>feature</i> Feature object
<br/>
<i>node</i> <b>rte_node_t</b> of feature node, Valid only when API returns SUCCESS</p>
<p><b>Returns</b></p>
<p>: 0 on success, &lt; 0 on failure</p> <h3>__rte_experimental uint32_t rte_graph_feature_arc_names_get (char * arc_names[])</h3>
<p>Slow path API to dump valid feature arc names</p>

<p><b>Parameters</b></p>
<p><i>arc_names</i> Buffer to copy the arc names. The NULL value is allowed in that case, the function returns the size of the array that needs to be allocated.</p>
<p><b>Returns</b></p>
<p>When next_nodes == NULL, it returns the size of the array else number of item copied.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
