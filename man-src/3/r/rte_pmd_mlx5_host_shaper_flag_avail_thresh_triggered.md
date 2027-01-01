---
title: "RTE_PMD_MLX5_HOST_SHAPER_FLAG_AVAIL_THRESH_TRIGGERED(3)"
name: "rte_pmd_mlx5_host_shaper_flag_avail_thresh_triggered"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_mlx5_host_shaper_flag_avail_thresh_triggered/"
description: "rte_pmd_mlx5.h"
---

<p>rte_pmd_mlx5.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_byteorder.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_flow.h&gt;
#include &lt;rte_per_lcore.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pmd_mlx5_geneve_tlv struct rte_pmd_mlx5_driver_event_cb_queue_info struct rte_pmd_mlx5_driver_event_cb_info</p><h3>Macros</h3><pre><code>#define RTE_PMD_MLX5_DOMAIN_BIT_NIC_RX (1 &lt;&lt; 0)
#define RTE_PMD_MLX5_DOMAIN_BIT_NIC_TX (1 &lt;&lt; 1)
#define RTE_PMD_MLX5_DOMAIN_BIT_FDB (1 &lt;&lt; 2)
#define RTE_PMD_MLX5_EXTERNAL_RX_QUEUE_ID_MIN (UINT16_MAX - 1000 + 1)
#define MLX5_EXTERNAL_TX_QUEUE_ID_MIN (UINT16_MAX - 1000 + 1)
#define RTE_PMD_MLX5_LINEAR_HASH_TAG_INDEX 255
#define RTE_PMD_MLX5_HOST_SHAPER_FLAG_AVAIL_THRESH_TRIGGERED 0
#define RTE_PMD_MLX5_FLOW_ENGINE_FLAG_STANDBY_DUP_INGRESS RTE_BIT32(0)</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_pmd_mlx5_driver_event_callback_t) (uint16_t port_id, const struct rte_pmd_mlx5_driver_event_cb_info *info, const void *opaque)</code></pre><h3>Enumerations</h3><p>enum rte_pmd_mlx5_driver_event_cb_type { RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_RXQ_CREATE, RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_RXQ_DESTROY, RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_TXQ_CREATE, RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_TXQ_DESTROY }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_pmd_mlx5_get_dyn_flag_names (char *names[], unsigned int n)
__rte_experimental int rte_pmd_mlx5_sync_flow (uint16_t port_id, uint32_t domains)
__rte_experimental int rte_pmd_mlx5_external_rx_queue_id_map (uint16_t port_id, uint16_t dpdk_idx, uint32_t hw_idx)
__rte_experimental int rte_pmd_mlx5_external_rx_queue_id_unmap (uint16_t port_id, uint16_t dpdk_idx)
__rte_experimental int rte_pmd_mlx5_external_tx_queue_id_map (uint16_t port_id, uint16_t dpdk_idx, uint32_t hw_idx)
__rte_experimental int rte_pmd_mlx5_external_tx_queue_id_unmap (uint16_t port_id, uint16_t dpdk_idx)
__rte_experimental int rte_pmd_mlx5_host_shaper_config (int port_id, uint8_t rate, uint32_t flags)
__rte_experimental int rte_pmd_mlx5_external_sq_enable (uint16_t port_id, uint32_t sq_num)
__rte_experimental int rte_pmd_mlx5_flow_engine_set_mode (enum rte_pmd_mlx5_flow_engine_mode mode, uint32_t flags)
__rte_experimental void * rte_pmd_mlx5_create_geneve_tlv_parser (uint16_t port_id, const struct rte_pmd_mlx5_geneve_tlv tlv_list[], uint8_t nb_options)
__rte_experimental int rte_pmd_mlx5_destroy_geneve_tlv_parser (void *handle)
__rte_experimental int rte_pmd_mlx5_rxq_dump_contexts (uint16_t port_id, uint16_t queue_id, const char *filename)
__rte_experimental int rte_pmd_mlx5_txq_dump_contexts (uint16_t port_id, uint16_t queue_id, const char *filename)
__rte_experimental int rte_pmd_mlx5_external_sq_disable (uint16_t port_id, uint32_t sq_num)
__rte_experimental int rte_pmd_mlx5_driver_event_cb_register (rte_pmd_mlx5_driver_event_callback_t cb, void *opaque)
__rte_experimental int rte_pmd_mlx5_driver_event_cb_unregister (rte_pmd_mlx5_driver_event_callback_t cb)
__rte_experimental void rte_pmd_mlx5_disable_steering (void)
__rte_experimental int rte_pmd_mlx5_enable_steering (void)
__rte_experimental int rte_pmd_mlx5_rss_tir_register (uint16_t port_id, const struct rte_flow_action_rss *rss, struct rte_pmd_mlx5_rss_devx *devx)
__rte_experimental int rte_pmd_mlx5_rss_tir_unregister (uint16_t port_id, void *handle)</code></pre><h2>Detailed Description</h2>
<p>MLX5 public header.</p>

<p>This interface provides the ability to support private PMD dynamic flags.</p>
<p>Definition in file <b>rte_pmd_mlx5.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PMD_MLX5_DOMAIN_BIT_NIC_RX (1 &lt;&lt; 0)</h3>
<p>NIC RX domain bit mask.</p>
<p>Definition at line <b>46</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>#define RTE_PMD_MLX5_DOMAIN_BIT_NIC_TX (1 &lt;&lt; 1)</h3>
<p>NIC TX domain bit mask.</p>
<p>Definition at line <b>47</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>#define RTE_PMD_MLX5_DOMAIN_BIT_FDB (1 &lt;&lt; 2)</h3>
<p>FDB (TX + RX) domain bit mask.</p>
<p>Definition at line <b>48</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>#define RTE_PMD_MLX5_EXTERNAL_RX_QUEUE_ID_MIN (UINT16_MAX - 1000 + 1)</h3>
<p>External Rx queue rte_flow index minimal value.</p>
<p>Definition at line <b>74</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>#define MLX5_EXTERNAL_TX_QUEUE_ID_MIN (UINT16_MAX - 1000 + 1)</h3>
<p>External Tx queue rte_flow index minimal value.</p>
<p>Definition at line <b>79</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>#define RTE_PMD_MLX5_LINEAR_HASH_TAG_INDEX 255</h3>
<p>Tag level to set the linear hash index.</p>
<p>Definition at line <b>84</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>#define RTE_PMD_MLX5_HOST_SHAPER_FLAG_AVAIL_THRESH_TRIGGERED 0</h3>
<p>The rate of the host port shaper will be updated directly at the next available descriptor threshold event to the rate that comes with this flag set; set rate 0 to disable this rate update. Unset this flag to update the rate of the host port shaper directly in the API call; use rate 0 to disable the current shaper.</p>
<p>Definition at line <b>179</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h3>#define RTE_PMD_MLX5_FLOW_ENGINE_FLAG_STANDBY_DUP_INGRESS <b>RTE_BIT32</b>(0)</h3>
<p>When set on the flow engine of a standby process, ingress flow rules will be effective in active and standby processes, so the ingress traffic may be duplicated.</p>
<p>Definition at line <b>229</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_pmd_mlx5_driver_event_callback_t) (uint16_t port_id, const struct <b>rte_pmd_mlx5_driver_event_cb_info</b> *info, const void *opaque)</h3>
<p>Prototype of the callback called on mlx5 driver events.</p>
<p>Definition at line <b>483</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_pmd_mlx5_driver_event_cb_type</b></h3>
<p>Type of mlx5 driver event for which custom callback is called.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_RXQ_CREATE </i></b></dt> 
<dd>Called after HW Rx queue is created.</dd> 
<dt><b><i>RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_RXQ_DESTROY </i></b></dt> 
<dd>Called before HW Rx queue will be destroyed.</dd> 
<dt><b><i>RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_TXQ_CREATE </i></b></dt> 
<dd>Called after HW Tx queue is created.</dd> 
<dt><b><i>RTE_PMD_MLX5_DRIVER_EVENT_CB_TYPE_TXQ_DESTROY </i></b></dt> 
<dd>Called before HW Tx queue will be destroyed.</dd>
</dl>
<p>Definition at line <b>424</b> of file <b>rte_pmd_mlx5.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_pmd_mlx5_get_dyn_flag_names (char * names[], unsigned int n)</h3>
<p>Returns the dynamic flags name, that are supported.</p>

<p><b>Parameters</b></p>
<p><i>names</i> Array that is used to return the supported dynamic flags names.
<br/>
<i>n</i> The number of elements in the names array.</p>
<p><b>Returns</b></p>
<p>The number of dynamic flags that were copied if not negative. Otherwise:</p><ul> <li>ENOMEM - not enough entries in the array</li> <li>EINVAL - invalid array entry</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_sync_flow (uint16_t port_id, uint32_t domains)</h3>
<p>Synchronize the flows to make them take effort on hardware. It only supports DR flows now. For DV and Verbs flows, there is no need to call this function, and a success will return directly in case of Verbs.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>domains</i> Refer to &quot;/usr/include/infiniband/mlx5dv.h&quot;. Bitmask of domains in which the synchronization will be done. RTE_PMD_MLX5_DOMAIN_BIT_* macros are used to specify the domains. An ADD or OR operation could be used to synchronize flows in more than one domain per call.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>Negative value if an error.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_external_rx_queue_id_map (uint16_t port_id, uint16_t dpdk_idx, uint32_t hw_idx)</h3>
<p>Update mapping between rte_flow queue index (16 bits) and HW queue index (32 bits) for RxQs which is created outside the PMD.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>dpdk_idx</i> Queue index in rte_flow.
<br/>
<i>hw_idx</i> Queue index in hardware.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set. Possible values for rte_errno:</p><ul> <li>EEXIST - a mapping with the same rte_flow index already exists.</li> <li>EINVAL - invalid rte_flow index, out of range.</li> <li>ENODEV - there is no Ethernet device for this port id.</li> <li>ENOTSUP - the port doesn't support external RxQ.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_external_rx_queue_id_unmap (uint16_t port_id, uint16_t dpdk_idx)</h3>
<p>Remove mapping between rte_flow queue index (16 bits) and HW queue index (32 bits) for RxQs which is created outside the PMD.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>dpdk_idx</i> Queue index in rte_flow.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set. Possible values for rte_errno:</p><ul> <li>EINVAL - invalid index, out of range, still referenced or doesn't exist.</li> <li>ENODEV - there is no Ethernet device for this port id.</li> <li>ENOTSUP - the port doesn't support external RxQ.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_external_tx_queue_id_map (uint16_t port_id, uint16_t dpdk_idx, uint32_t hw_idx)</h3>
<p>Update mapping between rte_flow Tx queue index (16 bits) and HW queue index (32 bits) for TxQs which is created outside the PMD.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>dpdk_idx</i> Queue index in rte_flow.
<br/>
<i>hw_idx</i> Queue index in hardware.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set. Possible values for rte_errno:</p><ul> <li>EEXIST - a mapping with the same rte_flow index already exists.</li> <li>EINVAL - invalid rte_flow index, out of range.</li> <li>ENODEV - there is no Ethernet device for this port id.</li> <li>ENOTSUP - the port doesn't support external TxQ.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_external_tx_queue_id_unmap (uint16_t port_id, uint16_t dpdk_idx)</h3>
<p>Remove mapping between rte_flow Tx queue index (16 bits) and HW queue index (32 bits) for TxQs which is created outside the PMD.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>dpdk_idx</i> Queue index in rte_flow.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set. Possible values for rte_errno:</p><ul> <li>EINVAL - invalid index, out of range, still referenced or doesn't exist.</li> <li>ENODEV - there is no Ethernet device for this port id.</li> <li>ENOTSUP - the port doesn't support external TxQ.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_host_shaper_config (int port_id, uint8_t rate, uint32_t flags)</h3>
<p>Configure a HW shaper to limit Tx rate for a host port. The configuration will affect all the ethdev ports belonging to the same rte_device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>rate</i> Unit is 100Mbps, setting the rate to 0 disables the shaper.
<br/>
<i>flags</i> Host shaper flags (see RTE_PMD_MLX5_HOST_SHAPER_FLAG_*).</p>
<p><b>Returns</b></p>
<p>0 : operation success. Otherwise:</p><ul> <li>ENOENT - no ibdev interface.</li> <li>EBUSY - the register access unit is busy.</li> <li>EIO - the register access command meets IO error.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_external_sq_enable (uint16_t port_id, uint32_t sq_num)</h3>
<p>Enable traffic for external SQ.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>sq_num</i> SQ HW number.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set. Possible values for rte_errno:</p><ul> <li>EINVAL - invalid sq_number or port type.</li> <li>ENODEV - there is no Ethernet device for this port id.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_flow_engine_set_mode (enum rte_pmd_mlx5_flow_engine_mode mode, uint32_t flags)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Set the flow engine mode of the process to active or standby, affecting network traffic handling.</p>

<p>If one device does not support this operation or fails, the whole operation is failed and rolled back.</p>

<p>It is forbidden to have multiple flow engines with the same mode unless only one of them is configured to handle the traffic.</p>

<p>The application's flow engine is active by default. The configuration from the active flow engine is effective immediately while the configuration from the standby flow engine is queued by hardware. When configuring the device from a standby flow engine, it has no effect except for below situations:</p>
<ul> <li>traffic not handled by the active flow engine configuration</li> <li>no active flow engine</li>
</ul>
<p>When flow engine of a process is changed from a standby to an active mode, all preceding configurations that are queued by hardware should become effective immediately. Before mode transition, all the traffic handling configurations set by the active flow engine should be flushed first.</p>

<p>In summary, the operations are expected to happen in this order in &quot;old&quot; and &quot;new&quot; applications: device: already configured by the old application new: start as active new: probe the same device new: set as standby new: configure the device device: has configurations from old and new applications old: clear its device configuration device: has only 1 configuration from new application new: set as active device: downtime for connecting all to the new application old: shutdown</p>

<p><b>Parameters</b></p>
<p><i>mode</i> The desired mode (see rte_pmd_mlx5_flow_engine_mode).
<br/>
<i>flags</i> Mode specific flags (see RTE_PMD_MLX5_FLOW_ENGINE_FLAG_*).</p>
<p><b>Returns</b></p>
<p>Positive value on success, -rte_errno value on error:</p><ul> <li>(&gt; 0) Number of switched devices.</li> <li>(-EINVAL) if error happen and rollback internally.</li> <li>(-EPERM) if operation failed and can't recover.</li>
</ul> <h3>__rte_experimental void * rte_pmd_mlx5_create_geneve_tlv_parser (uint16_t port_id, const struct <b>rte_pmd_mlx5_geneve_tlv</b> tlv_list[], uint8_t nb_options)</h3>
<p>Creates GENEVE TLV parser for the selected port. This function must be called before first use of GENEVE option.</p>

<p>This API is port oriented, but the configuration is done once for all ports under the same physical device. Each port should call this API before using GENEVE OPT item, but it must use the same options in the same order inside the list.</p>

<p>Each physical device has 7 DWs for GENEVE TLV options. Each nonzero element in 'match_data_mask' array consumes one DW, and choosing matchable mode for class consumes additional one. Calling this API for second port under same physical device doesn't consume more DW, it uses same configuration.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>tlv_list</i> A list of GENEVE TLV options to create parser for them.
<br/>
<i>nb_options</i> The number of options in TLV list.</p>
<p><b>Returns</b></p>
<p>A pointer to TLV handle on success, NULL otherwise and rte_errno is set. Possible values for rte_errno:</p><ul> <li>ENOMEM - not enough memory to create GENEVE TLV parser.</li> <li>EEXIST - this port already has GENEVE TLV parser or another port under same physical device has already prepared a different parser.</li> <li>EINVAL - invalid GENEVE TLV requested.</li> <li>ENODEV - there is no Ethernet device for this port id.</li> <li>ENOTSUP - the port doesn't support GENEVE TLV parsing.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_destroy_geneve_tlv_parser (void * handle)</h3>
<p>Destroy GENEVE TLV parser for the selected port. This function must be called after last use of GENEVE option and before port closing.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> Handle for the GENEVE TLV parser object to be destroyed.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set. Possible values for rte_errno:</p><ul> <li>EINVAL - invalid handle.</li> <li>ENOENT - there is no valid GENEVE TLV parser in this handle.</li> <li>EBUSY - one of options is in used by template table.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_rxq_dump_contexts (uint16_t port_id, uint16_t queue_id, const char * filename)</h3>
<p>Dump Rx Queue Context for a given port/queue</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port ID
<br/>
<i>queue_id</i> Queue ID
<br/>
<i>filename</i> Name of file to dump the Rx Queue Context</p>
<p><b>Returns</b></p>
<p>0 for success, non-zero value depending on failure type</p> <h3>__rte_experimental int rte_pmd_mlx5_txq_dump_contexts (uint16_t port_id, uint16_t queue_id, const char * filename)</h3>
<p>Dump Tx Queue Context for a given port/queue</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port ID
<br/>
<i>queue_id</i> Queue ID
<br/>
<i>filename</i> Name of file to dump the Tx Queue Context</p>
<p><b>Returns</b></p>
<p>0 for success, non-zero value depending on failure type</p> <h3>__rte_experimental int rte_pmd_mlx5_external_sq_disable (uint16_t port_id, uint32_t sq_num)</h3>
<p>Disable traffic for external SQ. Should be invoked by application before destroying the external SQ.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>sq_num</i> SQ HW number.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise and rte_errno is set. Possible values for rte_errno:</p><ul> <li>EINVAL - invalid sq_number or port type.</li> <li>ENODEV - there is no Ethernet device for this port id.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_driver_event_cb_register (<b>rte_pmd_mlx5_driver_event_callback_t</b> cb, void * opaque)</h3>
<p>Register mlx5 driver event callback.</p>

<p>mlx5 PMD configures HW through interfaces exposed by rdma-core and mlx5 kernel driver. Any HW object created this way may be used by other libraries or applications. This function allows application to register a custom callback which will be called whenever mlx5 PMD performs some operation (driver event) on a managed HW objects. <b>rte_pmd_mlx5_driver_event_cb_type</b> defines exposed driver events.</p>

<p>This function can be called multiple times with different callbacks. mlx5 PMD will register all of them and all of them will be called for triggered driver events.</p>

<p>This function can be called:</p>

<ul> <li>before or after <b>rte_eal_init</b> (potentially in a constructor function as well),</li> <li>before or after any mlx5 port is probed.</li>
</ul>
<p>If this function is called when mlx5 ports (at least one) exist, then provided callback will be immediately called for all applicable driver events, for all existing mlx5 ports.</p>

<p>This function is lock-free and it is assumed that it won't be called concurrently with other functions from ethdev API used to configure any of the mlx5 ports. It is the responsibility of the application to enforce this.</p>

<p>Registered callbacks might be called during control path configuration triggered by DPDK API. It is the user's responsibility to prevent calling more configurations by the DPDK API from the callback itself.</p>

<p>mlx5 PMD registers a destructor (through <b>RTE_FINI</b>) which will unregister all known callbacks.</p>

<p><b>Parameters</b></p>
<p><i>cb</i> Pointer to callback.
<br/>
<i>opaque</i> Opaque pointer which will be passed as an argument to cb on each event.</p>
<p><b>Returns</b></p> <ul> <li>0 if callback was successfully registered.</li> <li>(-EINVAL) if cb is NULL.</li> <li>(-EEXIST) if cb was already registered.</li> <li>(-ENOMEM) if failed to allocate memory for callback entry.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_driver_event_cb_unregister (<b>rte_pmd_mlx5_driver_event_callback_t</b> cb)</h3>
<p>Unregister driver event callback.</p>

<p>Unregisters a mlx5 driver event callback which was previously registered through <b>rte_pmd_mlx5_driver_event_cb_unregister</b>.</p>

<p>This function is lock-free and it is assumed that it won't be called concurrently with other functions from ethdev API used to configure any of the mlx5 ports. It is the responsibility of the application to enforce this.</p>

<p><b>Parameters</b></p>
<p><i>cb</i> Pointer to callback.</p>
<p><b>Returns</b></p> <ul> <li>0 if callback was successfully unregistered or if no such callback was registered.</li> <li>(-EINVAL) if cb is NULL.</li>
</ul> <h3>__rte_experimental void rte_pmd_mlx5_disable_steering (void )</h3>
<p>Disable flow steering for all mlx5 ports.</p>

<p>In mlx5 PMD, HW flow rules are generally used in 2 ways:</p>

<ul> <li>&quot;internal&quot; - to connect HW objects created by mlx5 PMD (e.g. Rx queues) to datapath, so traffic can be received in user space by DPDK application, bypassing the kernel driver. Such rules are created implicitly by mlx5 PMD.</li> <li>&quot;external&quot; - flow rules created by application explicitly through flow API.</li>
</ul>
<p>In mlx5 PMD language, configuring flow rules is known as configuring flow steering.</p>

<p>If an application wants to use any other library compatible with NVIDIA hardware to configure flow steering or delegate flow steering to another process, the application can call this function to disable flow steering globally for all mlx5 ports.</p>

<p>Information required to configure flow steering in such a way that externally created flow rules would forward/match traffic to DPDK-managed Rx/Tx queues can be extracted through <b>rte_pmd_mlx5_driver_event_cb_register</b> API.</p>

<p>This function can be called:</p>

<ul> <li>before or after <b>rte_eal_init</b>.</li> <li>before or after any mlx5 port is probed.</li>
</ul>
<p>If this function is called when mlx5 ports (at least one) exist, then steering will be disabled for all existing mlx5 port. This will invalidate <i>ALL</i> handles to objects return from flow API for these ports (for example handles to flow rules, indirect actions, template tables).</p>

<p>This function is lock-free and it is assumed that it won't be called concurrently with other functions from ethdev API used to configure any of the mlx5 ports. It is the responsibility of the application to enforce this.</p> <h3>__rte_experimental int rte_pmd_mlx5_enable_steering (void )</h3>
<p>Enable flow steering for mlx5 ports.</p>

<p>This function reverses the effects of <b>rte_pmd_mlx5_disable_steering</b>.</p>

<p>It can be called if and only if there are no mlx5 ports known by DPDK, so in case if <b>rte_pmd_mlx5_disable_steering</b> was previously called the application has to remove mlx5 devices, call this function and re-probe the mlx5 devices.</p>

<p><b>Returns</b></p> <ul> <li>0 - Flow steering was successfully enabled or it flow steering was never disabled.</li> <li>(-EBUSY) - There are mlx5 ports probed and re-enabling steering cannot be done safely.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_rss_tir_register (uint16_t port_id, const struct <b>rte_flow_action_rss</b> * rss, struct rte_pmd_mlx5_rss_devx * devx)</h3>
<p>Register TIR DevX object for RSS flow action.</p>

<p>TIR (Transport Interface Receive) is a hardware object that encodes RSS configuration (hash function, key, destination queues) and serves as the destination for steering rules directing traffic to Rx queues.</p>

<p>This function creates a TIR object based on the provided RSS configuration. The returned DevX handle can be used as a destination action in mlx5dv flow steering API from rdma-core, enabling external libraries to direct traffic to DPDK-managed Rx queues.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>rss</i> RSS flow action configuration.
<br/>
<i>devx</i> A pointer to an object that will store returned data.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful. <i>devx</i> will hold DevX object.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li> <li>(-EINVAL) if <i>rss</i> data was incorrect or port HWS was not activated.</li> <li>(-ENOMEM) memory allocation error.</li>
</ul> <h3>__rte_experimental int rte_pmd_mlx5_rss_tir_unregister (uint16_t port_id, void * handle)</h3>
<p>Unregister RSS action DevX object.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>handle</i> DevX object handle (destroy_handle from rte_pmd_mlx5_rss_devx).</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port_id</i> invalid.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
