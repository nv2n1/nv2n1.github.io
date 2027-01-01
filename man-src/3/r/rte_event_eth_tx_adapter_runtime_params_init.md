---
title: "rte_event_eth_tx_adapter_runtime_params_init(3)"
name: "rte_event_eth_tx_adapter_runtime_params_init"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_eth_tx_adapter_runtime_params_init/"
description: "rte_event_eth_tx_adapter.h"
---

<p>rte_event_eth_tx_adapter.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_mbuf.h&gt;
#include 'rte_eventdev.h'</code></pre><h3>Data Structures</h3><p>struct rte_event_eth_tx_adapter_conf struct rte_event_eth_tx_adapter_runtime_params struct rte_event_eth_tx_adapter_stats</p><h3>Macros</h3><pre><code>#define RTE_EVENT_ETH_TX_ADAPTER_ENQUEUE_SAME_DEST 0x1</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_event_eth_tx_adapter_conf_cb) (uint8_t id, uint8_t dev_id, struct rte_event_eth_tx_adapter_conf *conf, void *arg)</code></pre><h3>Functions</h3><pre><code>int rte_event_eth_tx_adapter_create (uint8_t id, uint8_t dev_id, struct rte_event_port_conf *port_config)
int rte_event_eth_tx_adapter_create_ext (uint8_t id, uint8_t dev_id, rte_event_eth_tx_adapter_conf_cb conf_cb, void *conf_arg)
int rte_event_eth_tx_adapter_free (uint8_t id)
int rte_event_eth_tx_adapter_start (uint8_t id)
int rte_event_eth_tx_adapter_stop (uint8_t id)
int rte_event_eth_tx_adapter_queue_add (uint8_t id, uint16_t eth_dev_id, int32_t queue)
int rte_event_eth_tx_adapter_queue_del (uint8_t id, uint16_t eth_dev_id, int32_t queue)
static __rte_always_inline void rte_event_eth_tx_adapter_txq_set (struct rte_mbuf *pkt, uint16_t queue)
static __rte_always_inline uint16_t rte_event_eth_tx_adapter_txq_get (struct rte_mbuf *pkt)
int rte_event_eth_tx_adapter_event_port_get (uint8_t id, uint8_t *event_port_id)
static uint16_t rte_event_eth_tx_adapter_enqueue (uint8_t dev_id, uint8_t port_id, struct rte_event ev[], uint16_t nb_events, const uint8_t flags)
int rte_event_eth_tx_adapter_stats_get (uint8_t id, struct rte_event_eth_tx_adapter_stats *stats)
int rte_event_eth_tx_adapter_stats_reset (uint8_t id)
int rte_event_eth_tx_adapter_service_id_get (uint8_t id, uint32_t *service_id)
int rte_event_eth_tx_adapter_instance_get (uint16_t eth_dev_id, uint16_t tx_queue_id, uint8_t *txa_inst_id)
int rte_event_eth_tx_adapter_queue_start (uint16_t eth_dev_id, uint16_t tx_queue_id)
int rte_event_eth_tx_adapter_queue_stop (uint16_t eth_dev_id, uint16_t tx_queue_id)
__rte_experimental int rte_event_eth_tx_adapter_runtime_params_init (struct rte_event_eth_tx_adapter_runtime_params *txa_params)
__rte_experimental int rte_event_eth_tx_adapter_runtime_params_set (uint8_t id, struct rte_event_eth_tx_adapter_runtime_params *params)
__rte_experimental int rte_event_eth_tx_adapter_runtime_params_get (uint8_t id, struct rte_event_eth_tx_adapter_runtime_params *params)</code></pre><h2>Detailed Description</h2>
<p>RTE Event Ethernet Tx Adapter</p>

<p>The event ethernet Tx adapter provides configuration and data path APIs for the ethernet transmit stage of an event driven packet processing application. These APIs abstract the implementation of the transmit stage and allow the application to use eventdev PMD support or a common implementation.</p>

<p>In the common implementation, the application enqueues mbufs to the adapter which runs as a rte_service function. The service function dequeues events from its event port and transmits the mbufs referenced by these events.</p>

<p>The ethernet Tx event adapter APIs are:</p>

<ul> <li><b>rte_event_eth_tx_adapter_create()</b></li> <li><b>rte_event_eth_tx_adapter_create_ext()</b></li> <li><b>rte_event_eth_tx_adapter_free()</b></li> <li><b>rte_event_eth_tx_adapter_start()</b></li> <li><b>rte_event_eth_tx_adapter_stop()</b></li> <li><b>rte_event_eth_tx_adapter_queue_add()</b></li> <li><b>rte_event_eth_tx_adapter_queue_del()</b></li> <li><b>rte_event_eth_tx_adapter_stats_get()</b></li> <li><b>rte_event_eth_tx_adapter_stats_reset()</b></li> <li><b>rte_event_eth_tx_adapter_enqueue()</b></li> <li><b>rte_event_eth_tx_adapter_event_port_get()</b></li> <li><b>rte_event_eth_tx_adapter_service_id_get()</b></li> <li><b>rte_event_eth_tx_adapter_instance_get()</b></li> <li><b>rte_event_eth_tx_adapter_queue_start()</b></li> <li><b>rte_event_eth_tx_adapter_queue_stop()</b></li> <li><b>rte_event_eth_tx_adapter_runtime_params_get()</b></li> <li><b>rte_event_eth_tx_adapter_runtime_params_init()</b></li> <li><b>rte_event_eth_tx_adapter_runtime_params_set()</b></li>
</ul>
<p>The application creates the adapter using <b>rte_event_eth_tx_adapter_create()</b> or <b>rte_event_eth_tx_adapter_create_ext()</b>.</p>

<p>The adapter will use the common implementation when the eventdev PMD does not have the <b>RTE_EVENT_ETH_TX_ADAPTER_CAP_INTERNAL_PORT</b> capability. The common implementation uses an event port that is created using the port configuration parameter passed to <b>rte_event_eth_tx_adapter_create()</b>. The application can get the port identifier using <b>rte_event_eth_tx_adapter_event_port_get()</b> and must link an event queue to this port.</p>

<p>If the eventdev PMD has the <b>RTE_EVENT_ETH_TX_ADAPTER_CAP_INTERNAL_PORT</b> flags set, Tx adapter events should be enqueued using the <b>rte_event_eth_tx_adapter_enqueue()</b> function, else the application should use <b>rte_event_enqueue_burst()</b>.</p>

<p>Transmit queues can be added and deleted from the adapter using <b>rte_event_eth_tx_adapter_queue_add()</b>/del() APIs respectively.</p>

<p>The application can start and stop the adapter using the rte_event_eth_tx_adapter_start/stop() calls.</p>

<p>The common adapter implementation uses an EAL service function as described before and its execution is controlled using the rte_service APIs. The <b>rte_event_eth_tx_adapter_service_id_get()</b> function can be used to retrieve the adapter's service function ID.</p>

<p>The ethernet port and transmit queue index to transmit the mbuf on are specified using the mbuf port struct rte_mbuf::hash::txadapter:txq. The application should use the <b>rte_event_eth_tx_adapter_txq_set()</b> and <b>rte_event_eth_tx_adapter_txq_get()</b> functions to access the transmit queue index, using these macros will help with minimizing application impact due to a change in how the transmit queue index is specified.</p>
<p>Definition in file <b>rte_event_eth_tx_adapter.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_EVENT_ETH_TX_ADAPTER_ENQUEUE_SAME_DEST 0x1</h3>
<p>This flag is used when all the packets enqueued in the tx adapter are destined for the same Ethernet port &amp; Tx queue.</p>
<p>Definition at line <b>355</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_event_eth_tx_adapter_conf_cb) (uint8_t id, uint8_t dev_id, struct <b>rte_event_eth_tx_adapter_conf</b> *conf, void *arg)</h3>
<p>Function type used for adapter configuration callback. The callback is used to fill in members of the struct <b>rte_event_eth_tx_adapter_conf</b>, this callback is invoked when creating a RTE service function based adapter implementation.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>dev_id</i> Event device identifier.
<br/>
<i>conf</i> Structure that needs to be populated by this callback.
<br/>
<i>arg</i> Argument to the callback. This is the same as the conf_arg passed to the <b>rte_event_eth_tx_adapter_create_ext()</b>.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <p>Definition at line <b>160</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_event_eth_tx_adapter_create (uint8_t id, uint8_t dev_id, struct <b>rte_event_port_conf</b> * port_config)</h3>
<p>Create a new ethernet Tx adapter with the specified identifier.</p>

<p>When this API is used for creating adapter instance, <b>rte_event_dev_config::nb_event_ports</b><b> is automatically incremented, and event device is reconfigured with additional event port during service initialization. This event device reconfigure logic also increments the </b><b>rte_event_dev_config::nb_single_link_event_port_queues</b><b> parameter if the adapter event port config is of type </b><b>RTE_EVENT_PORT_CFG_SINGLE_LINK</b><b>.</b></p>

<p>Application no longer needs to account for the <b>rte_event_dev_config::nb_event_ports</b><b> and </b><b>rte_event_dev_config::nb_single_link_event_port_queues</b><b> parameters required for eth Tx adapter in event device configure when the adapter is created with this API.</b></p>

<p><b>Parameters</b></p>
<p><i>id</i> The identifier of the ethernet Tx adapter.
<br/>
<i>dev_id</i> The event device identifier.
<br/>
<i>port_config</i> Event port configuration, the adapter uses this configuration to create an event port if needed.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>int rte_event_eth_tx_adapter_create_ext (uint8_t id, uint8_t dev_id, <b>rte_event_eth_tx_adapter_conf_cb</b> conf_cb, void * conf_arg)</h3>
<p>Create a new ethernet Tx adapter with the specified identifier.</p>

<p><b>Parameters</b></p>
<p><i>id</i> The identifier of the ethernet Tx adapter.
<br/>
<i>dev_id</i> The event device identifier.
<br/>
<i>conf_cb</i> Callback function that initializes members of the struct <b>rte_event_eth_tx_adapter_conf</b> struct passed into it.
<br/>
<i>conf_arg</i> Argument that is passed to the conf_cb function.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>int rte_event_eth_tx_adapter_free (uint8_t id)</h3>
<p>Free an ethernet Tx adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure, If the adapter still has Tx queues added to it, the function returns -EBUSY.</li>
</ul> <h3>int rte_event_eth_tx_adapter_start (uint8_t id)</h3>
<p>Start ethernet Tx adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Adapter started correctly.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_tx_adapter_stop (uint8_t id)</h3>
<p>Stop ethernet Tx adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_tx_adapter_queue_add (uint8_t id, uint16_t eth_dev_id, int32_t queue)</h3>
<p>Add a Tx queue to the adapter. A queue value of -1 is used to indicate all queues within the device.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>eth_dev_id</i> Ethernet Port Identifier.
<br/>
<i>queue</i> Tx queue index.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Queues added successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_tx_adapter_queue_del (uint8_t id, uint16_t eth_dev_id, int32_t queue)</h3>
<p>Delete a Tx queue from the adapter. A queue value of -1 is used to indicate all queues within the device, that have been added to this adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>eth_dev_id</i> Ethernet Port Identifier.
<br/>
<i>queue</i> Tx queue index.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Queues deleted successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3><b>__rte_always_inline</b> void rte_event_eth_tx_adapter_txq_set (struct <b>rte_mbuf</b> * pkt, uint16_t queue) [static]</h3>
<p>Set Tx queue in the mbuf. This queue is used by the adapter to transmit the mbuf.</p>

<p><b>Parameters</b></p>
<p><i>pkt</i> Pointer to the mbuf.
<br/>
<i>queue</i> Tx queue index.</p>
<p>Definition at line <b>318</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p> <h3><b>__rte_always_inline</b> uint16_t rte_event_eth_tx_adapter_txq_get (struct <b>rte_mbuf</b> * pkt) [static]</h3>
<p>Retrieve Tx queue from the mbuf.</p>

<p><b>Parameters</b></p>
<p><i>pkt</i> Pointer to the mbuf.</p>
<p><b>Returns</b></p>
<p>Tx queue identifier.</p>
<p><b>See also</b></p>
<p><b>rte_event_eth_tx_adapter_txq_set()</b></p>
<p>Definition at line <b>334</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p> <h3>int rte_event_eth_tx_adapter_event_port_get (uint8_t id, uint8_t * event_port_id)</h3>
<p>Retrieve the adapter event port. The adapter creates an event port if the <b>RTE_EVENT_ETH_TX_ADAPTER_CAP_INTERNAL_PORT</b> is not set in the ethernet Tx capabilities of the event device.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter Identifier.
<br/>
<i>event_port_id</i> Event port pointer.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>uint16_t rte_event_eth_tx_adapter_enqueue (uint8_t dev_id, uint8_t port_id, struct <b>rte_event</b> ev[], uint16_t nb_events, const uint8_t flags) [inline], [static]</h3>
<p>Enqueue a burst of events objects or an event object supplied in <i></i><b>rte_event</b><i></i><b> structure on an event device designated by its </b><i>dev_id</i><b> through the event port specified by </b><i>port_id</i><b>. This function is supported if the eventdev PMD has the </b><b>RTE_EVENT_ETH_TX_ADAPTER_CAP_INTERNAL_PORT</b><b> capability flag set.</b></p>

<p>The <i>nb_events</i> parameter is the number of event objects to enqueue which are supplied in the <i>ev</i> array of <i></i><b>rte_event</b><i></i><b> structure.</b></p>

<p>The <b>rte_event_eth_tx_adapter_enqueue()</b> function returns the number of events objects it actually enqueued. A return value equal to <i>nb_events</i> means that all event objects have been enqueued.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>ev</i> Points to an array of <i>nb_events</i> objects of type <i></i><b>rte_event</b><i></i><b> structure which contain the event object enqueue operations to be processed.</b>
<br/>
<i>nb_events</i> The number of event objects to enqueue, typically number of rte_event_port_attr_get(...RTE_EVENT_PORT_ATTR_ENQ_DEPTH...) available for this port.
<br/>
<i>flags</i> RTE_EVENT_ETH_TX_ADAPTER_ENQUEUE_ flags. <b>RTE_EVENT_ETH_TX_ADAPTER_ENQUEUE_SAME_DEST</b> signifies that all the packets which are enqueued are destined for the same Ethernet port &amp; Tx queue.</p>
<p><b>Returns</b></p>
<p>The number of event objects actually enqueued on the event device. The return value can be less than the value of the <i>nb_events</i> parameter when the event devices queue is full or if invalid parameters are specified in a <i></i><b>rte_event</b><i></i><b>. If the return value is less than </b><i>nb_events</i><b>, the remaining events at the end of ev[] are not consumed and the caller has to take care of them, and rte_errno is set accordingly. Possible errno values include:</b></p><ul> <li>EINVAL The port ID is invalid, device ID is invalid, an event's queue ID is invalid, or an event's sched type doesn't match the capabilities of the destination queue.</li> <li>ENOSPC The event port was backpressured and unable to enqueue one or more events. This error code is only applicable to closed systems.</li>
</ul> <p>Definition at line <b>404</b> of file <b>rte_event_eth_tx_adapter.h</b>.</p> <h3>int rte_event_eth_tx_adapter_stats_get (uint8_t id, struct <b>rte_event_eth_tx_adapter_stats</b> * stats)</h3>
<p>Retrieve statistics for an adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>stats</i> A pointer to structure used to retrieve statistics for an adapter.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, statistics retrieved successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_tx_adapter_stats_reset (uint8_t id)</h3>
<p>Reset statistics for an adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, statistics reset successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_tx_adapter_service_id_get (uint8_t id, uint32_t * service_id)</h3>
<p>Retrieve the service ID of an adapter. If the adapter doesn't use a rte_service function, this function returns -ESRCH.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>service_id</i> A pointer to a uint32_t, to be filled in with the service id.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure, if the adapter doesn't use a rte_service function, this function returns -ESRCH.</li>
</ul> <h3>int rte_event_eth_tx_adapter_instance_get (uint16_t eth_dev_id, uint16_t tx_queue_id, uint8_t * txa_inst_id)</h3>
<p>Get TX adapter instance id for TX queue</p>

<p><b>Parameters</b></p>
<p><i>eth_dev_id</i> Port identifier of Ethernet device
<br/>
<i>tx_queue_id</i> Etherdev device TX queue index
<br/>
<i>txa_inst_id</i> Pointer to TX adapter instance identifier Contains valid Tx adapter instance id when return value is 0</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>int rte_event_eth_tx_adapter_queue_start (uint16_t eth_dev_id, uint16_t tx_queue_id)</h3>
<p>Enables the adapter to start enqueueing of packets to the Tx queue.</p>

<p>This function is provided so that the application can resume enqueueing packets that reference packets for &lt;eth_dev_id, tx_queue_id&gt; after calling <b>rte_event_eth_tx_adapter_queue_stop()</b>.</p>
<p><b>See also</b></p>
<p><b>rte_event_eth_tx_adapter_queue_stop</b></p> <h3>Use case:</h3>
<p>The queue start/stop APIs help avoid some unexpected behavior with application stopping ethdev Tx queues and adapter being unaware of it. With these APIs, the application can call stop API to notify adapter that corresponding ethdev Tx queue is stopped and any in-flight packets are freed by adapter dataplane code. Adapter queue stop API is called before stopping the ethdev Tx queue. When ethdev Tx queue is enabled, application can notify adapter to resume processing of the packets for that queue by calling the start API. The ethdev Tx queue is started before calling adapter start API.</p>

<p><b>Parameters</b></p>
<p><i>eth_dev_id</i> Port identifier of Ethernet device.
<br/>
<i>tx_queue_id</i> Ethernet device transmit queue index.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>int rte_event_eth_tx_adapter_queue_stop (uint16_t eth_dev_id, uint16_t tx_queue_id)</h3>
<p>Stops the adapter runtime function from enqueueing any packets to the associated Tx queue. This API also frees any packets that may have been buffered for this queue. All inflight packets destined to the queue are freed by the adapter runtime until the queue is started again.</p>
<p><b>See also</b></p>
<p><b>rte_event_eth_tx_adapter_queue_start</b></p>
<p><b>Parameters</b></p>
<p><i>eth_dev_id</i> Port identifier of Ethernet device.
<br/>
<i>tx_queue_id</i> Ethernet device transmit queue index.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_eth_tx_adapter_runtime_params_init (struct <b>rte_event_eth_tx_adapter_runtime_params</b> * txa_params)</h3>
<p>Initialize the adapter runtime configuration parameters with default values</p>

<p><b>Parameters</b></p>
<p><i>txa_params</i> A pointer to structure of type struct <b>rte_event_eth_tx_adapter_runtime_params</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_eth_tx_adapter_runtime_params_set (uint8_t id, struct <b>rte_event_eth_tx_adapter_runtime_params</b> * params)</h3>
<p>Set the runtime configuration parameters for adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier
<br/>
<i>params</i> A pointer to structure of type struct <b>rte_event_eth_tx_adapter_runtime_params</b> with configuration parameter values. The reserved fields of this structure must be initialized to zero and the valid fields need to be set appropriately. This structure can be initialized using <b>rte_event_eth_tx_adapter_runtime_params_init()</b> API to default values or application may reset this structure and update required fields.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_eth_tx_adapter_runtime_params_get (uint8_t id, struct <b>rte_event_eth_tx_adapter_runtime_params</b> * params)</h3>
<p>Get the runtime configuration parameters of adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier
<br/>
<i>params</i> A pointer to structure of type struct <b>rte_event_eth_tx_adapter_runtime_params</b> containing valid Tx adapter parameters when return value is 0.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
