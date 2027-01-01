---
title: "rte_event_eth_rx_adapter_create_ext_with_params(3)"
name: "rte_event_eth_rx_adapter_create_ext_with_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_eth_rx_adapter_create_ext_with_params/"
description: "rte_event_eth_rx_adapter.h"
---

<p>rte_event_eth_rx_adapter.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_service.h&gt;
#include 'rte_eventdev.h'</code></pre><h3>Data Structures</h3><p>struct rte_event_eth_rx_adapter_conf struct rte_event_eth_rx_adapter_queue_conf struct rte_event_eth_rx_adapter_queue_stats struct rte_event_eth_rx_adapter_stats struct rte_event_eth_rx_adapter_vector_limits struct rte_event_eth_rx_adapter_params struct rte_event_eth_rx_adapter_runtime_params</p><h3>Macros</h3><pre><code>#define RTE_EVENT_ETH_RX_ADAPTER_QUEUE_FLOW_ID_VALID 0x1
#define RTE_EVENT_ETH_RX_ADAPTER_QUEUE_EVENT_VECTOR 0x2</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_event_eth_rx_adapter_conf_cb) (uint8_t id, uint8_t dev_id, struct rte_event_eth_rx_adapter_conf *conf, void *arg)
typedef uint16_t(* rte_event_eth_rx_adapter_cb_fn) (uint16_t eth_dev_id, uint16_t queue_id, uint32_t enqueue_buf_size, uint32_t enqueue_buf_count, struct rte_event *ev, uint16_t nb_event, void *cb_arg, uint16_t *nb_dropped)</code></pre><h3>Functions</h3><pre><code>int rte_event_eth_rx_adapter_create_ext (uint8_t id, uint8_t dev_id, rte_event_eth_rx_adapter_conf_cb conf_cb, void *conf_arg)
int rte_event_eth_rx_adapter_create (uint8_t id, uint8_t dev_id, struct rte_event_port_conf *port_config)
int rte_event_eth_rx_adapter_create_with_params (uint8_t id, uint8_t dev_id, struct rte_event_port_conf *port_config, struct rte_event_eth_rx_adapter_params *rxa_params)
__rte_experimental int rte_event_eth_rx_adapter_create_ext_with_params (uint8_t id, uint8_t dev_id, rte_event_eth_rx_adapter_conf_cb conf_cb, void *conf_arg, struct rte_event_eth_rx_adapter_params *rxa_params)
int rte_event_eth_rx_adapter_free (uint8_t id)
int rte_event_eth_rx_adapter_queue_add (uint8_t id, uint16_t eth_dev_id, int32_t rx_queue_id, const struct rte_event_eth_rx_adapter_queue_conf *conf)
__rte_experimental int rte_event_eth_rx_adapter_queues_add (uint8_t id, uint16_t eth_dev_id, int32_t rx_queue_id[], const struct rte_event_eth_rx_adapter_queue_conf conf[], uint16_t nb_rx_queues)
int rte_event_eth_rx_adapter_queue_del (uint8_t id, uint16_t eth_dev_id, int32_t rx_queue_id)
int rte_event_eth_rx_adapter_start (uint8_t id)
int rte_event_eth_rx_adapter_stop (uint8_t id)
int rte_event_eth_rx_adapter_stats_get (uint8_t id, struct rte_event_eth_rx_adapter_stats *stats)
int rte_event_eth_rx_adapter_stats_reset (uint8_t id)
int rte_event_eth_rx_adapter_service_id_get (uint8_t id, uint32_t *service_id)
int rte_event_eth_rx_adapter_cb_register (uint8_t id, uint16_t eth_dev_id, rte_event_eth_rx_adapter_cb_fn cb_fn, void *cb_arg)
int rte_event_eth_rx_adapter_vector_limits_get (uint8_t dev_id, uint16_t eth_port_id, struct rte_event_eth_rx_adapter_vector_limits *limits)
int rte_event_eth_rx_adapter_queue_conf_get (uint8_t id, uint16_t eth_dev_id, uint16_t rx_queue_id, struct rte_event_eth_rx_adapter_queue_conf *queue_conf)
int rte_event_eth_rx_adapter_queue_stats_get (uint8_t id, uint16_t eth_dev_id, uint16_t rx_queue_id, struct rte_event_eth_rx_adapter_queue_stats *stats)
int rte_event_eth_rx_adapter_queue_stats_reset (uint8_t id, uint16_t eth_dev_id, uint16_t rx_queue_id)
int rte_event_eth_rx_adapter_event_port_get (uint8_t id, uint8_t *event_port_id)
int rte_event_eth_rx_adapter_instance_get (uint16_t eth_dev_id, uint16_t rx_queue_id, uint8_t *rxa_inst_id)
__rte_experimental int rte_event_eth_rx_adapter_runtime_params_init (struct rte_event_eth_rx_adapter_runtime_params *params)
__rte_experimental int rte_event_eth_rx_adapter_runtime_params_set (uint8_t id, struct rte_event_eth_rx_adapter_runtime_params *params)
__rte_experimental int rte_event_eth_rx_adapter_runtime_params_get (uint8_t id, struct rte_event_eth_rx_adapter_runtime_params *params)</code></pre><h2>Detailed Description</h2>
<p>RTE Event Ethernet Rx Adapter</p>

<p>An eventdev-based packet processing application enqueues/dequeues mbufs to/from the event device. Packet flow from the ethernet device to the event device can be accomplished using either HW or SW mechanisms depending on the platform and the particular combination of ethernet and event devices. The event ethernet Rx adapter provides common APIs to configure the packet flow from the ethernet devices to event devices across both these transfer mechanisms.</p>

<p>The adapter uses a EAL service core function for SW based packet transfer and uses the eventdev PMD functions to configure HW based packet transfer between the ethernet device and the event device.</p>

<p>The ethernet Rx event adapter's functions are:</p>
<ul> <li><b>rte_event_eth_rx_adapter_create_ext()</b></li> <li><b>rte_event_eth_rx_adapter_create()</b></li> <li><b>rte_event_eth_rx_adapter_create_with_params()</b></li> <li><b>rte_event_eth_rx_adapter_create_ext_with_params()</b></li> <li><b>rte_event_eth_rx_adapter_free()</b></li> <li><b>rte_event_eth_rx_adapter_queue_add()</b></li> <li><b>rte_event_eth_rx_adapter_queue_del()</b></li> <li><b>rte_event_eth_rx_adapter_start()</b></li> <li><b>rte_event_eth_rx_adapter_stop()</b></li> <li><b>rte_event_eth_rx_adapter_stats_get()</b></li> <li><b>rte_event_eth_rx_adapter_stats_reset()</b></li> <li><b>rte_event_eth_rx_adapter_queue_conf_get()</b></li> <li><b>rte_event_eth_rx_adapter_queue_stats_get()</b></li> <li><b>rte_event_eth_rx_adapter_queue_stats_reset()</b></li> <li><b>rte_event_eth_rx_adapter_event_port_get()</b></li> <li><b>rte_event_eth_rx_adapter_instance_get()</b></li> <li><b>rte_event_eth_rx_adapter_runtime_params_get()</b></li> <li><b>rte_event_eth_rx_adapter_runtime_params_init()</b></li> <li><b>rte_event_eth_rx_adapter_runtime_params_set()</b></li>
</ul>
<p>The application creates an ethernet to event adapter using <b>rte_event_eth_rx_adapter_create_ext()</b> or <b>rte_event_eth_rx_adapter_create()</b> or <b>rte_event_eth_rx_adapter_create_with_params()</b> or <b>rte_event_eth_rx_adapter_create_ext_with_params()</b> functions.</p>

<p>The adapter needs to know which ethernet rx queues to poll for mbufs as well as event device parameters such as the event queue identifier, event priority and scheduling type that the adapter should use when constructing events. The <b>rte_event_eth_rx_adapter_queue_add()</b> function is provided for this purpose. The servicing weight parameter in the <b>rte_event_eth_rx_adapter_queue_conf</b> is applicable when the Rx adapter uses a service core function and is intended to provide application control of the frequency of polling ethernet device receive queues, for example, the application may want to poll higher priority queues with a higher frequency but at the same time not starve lower priority queues completely. If this parameter is zero and the receive interrupt is enabled when configuring the device, the receive queue is interrupt driven; else, the queue is assigned a servicing weight of one.</p>

<p>The application can start/stop the adapter using the <b>rte_event_eth_rx_adapter_start()</b> and the <b>rte_event_eth_rx_adapter_stop()</b> functions. If the adapter uses a rte_service function, then the application is also required to assign a core to the service function and control the service core using the rte_service APIs. The <b>rte_event_eth_rx_adapter_service_id_get()</b> function can be used to retrieve the service function ID of the adapter in this case.</p>

<p>For SW based packet transfers, i.e., when the RTE_EVENT_ETH_RX_ADAPTER_CAP_INTERNAL_PORT is not set in the adapter's capabilities flags for a particular ethernet device, the service function temporarily enqueues events to an event buffer before batch enqueuing these to the event device. If the buffer fills up, the service function stops dequeuing packets from the ethernet device. The application may want to monitor the buffer fill level and instruct the service function to selectively buffer events. The application may also use some other criteria to decide which packets should enter the event device even when the event buffer fill level is low or may want to enqueue packets to an internal event port. The <b>rte_event_eth_rx_adapter_cb_register()</b> function allows the application to register a callback that selects which packets are enqueued to the event device by the SW adapter. The callback interface is event based so the callback can also modify the event data if it needs to.</p>
<p>Definition in file <b>rte_event_eth_rx_adapter.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_EVENT_ETH_RX_ADAPTER_QUEUE_FLOW_ID_VALID 0x1</h3>
<p>This flag indicates the flow identifier is valid</p>
<p><b>See also</b></p>
<p><b>rte_event_eth_rx_adapter_queue_conf::rx_queue_flags</b></p>
<p>Definition at line <b>104</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3>#define RTE_EVENT_ETH_RX_ADAPTER_QUEUE_EVENT_VECTOR 0x2</h3>
<p>This flag indicates that mbufs arriving on the queue need to be vectorized</p>
<p><b>See also</b></p>
<p><b>rte_event_eth_rx_adapter_queue_conf::rx_queue_flags</b></p>
<p>Definition at line <b>108</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_event_eth_rx_adapter_conf_cb) (uint8_t id, uint8_t dev_id, struct <b>rte_event_eth_rx_adapter_conf</b> *conf, void *arg)</h3>
<p>Function type used for adapter configuration callback. The callback is used to fill in members of the struct <b>rte_event_eth_rx_adapter_conf</b>, this callback is invoked when creating a SW service for packet transfer from ethdev queues to the event device. The SW service is created within the <b>rte_event_eth_rx_adapter_queue_add()</b> function if SW based packet transfers from ethdev queues to the event device are required.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>dev_id</i> Event device identifier.
<br/>
<i>conf</i> Structure that needs to be populated by this callback.
<br/>
<i>arg</i> Argument to the callback. This is the same as the conf_arg passed to the <b>rte_event_eth_rx_adapter_create_ext()</b>.</p>
<p>Definition at line <b>151</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h3><b>typedef</b> uint16_t(* rte_event_eth_rx_adapter_cb_fn) (uint16_t eth_dev_id, uint16_t queue_id, uint32_t enqueue_buf_size, uint32_t enqueue_buf_count, struct <b>rte_event</b> *ev, uint16_t nb_event, void *cb_arg, uint16_t *nb_dropped)</h3>
<p>Callback function invoked by the SW adapter before it continues to process events. The callback is passed the size of the enqueue buffer in the SW adapter and the occupancy of the buffer. The callback can use these values to decide which events are enqueued to the event device by the SW adapter. The callback may also enqueue events internally using its own event port. The SW adapter populates the event information based on the Rx queue configuration in the adapter. The callback can modify the this event information for the events to be enqueued by the SW adapter.</p>

<p>The callback return value is the number of events from the beginning of the event array that are to be enqueued by the SW adapter. It is the callback's responsibility to arrange these events at the beginning of the array, if these events are not contiguous in the original array. The <i>nb_dropped</i> parameter is a pointer to the number of events dropped by the callback, this number is used by the adapter to indicate the number of dropped packets as part of its statistics.</p>

<p><b>Parameters</b></p>
<p><i>eth_dev_id</i> Port identifier of the Ethernet device.
<br/>
<i>queue_id</i> Receive queue index.
<br/>
<i>enqueue_buf_size</i> Total enqueue buffer size.
<br/>
<i>enqueue_buf_count</i> Event count in enqueue buffer.
<br/>
<i>ev</i> Event array.
<br/>
<i>nb_event</i> Event array length.
<br/>
<i>cb_arg</i> Callback argument.
<br/>
<i>nb_dropped</i> Packets dropped by callback.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of events to be enqueued by the SW adapter.</dd>
</dl> <p>Definition at line <b>373</b> of file <b>rte_event_eth_rx_adapter.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_event_eth_rx_adapter_create_ext (uint8_t id, uint8_t dev_id, <b>rte_event_eth_rx_adapter_conf_cb</b> conf_cb, void * conf_arg)</h3>
<p>Create a new ethernet Rx event adapter with the specified identifier.</p>

<p><b>Parameters</b></p>
<p><i>id</i> The identifier of the ethernet Rx event adapter.
<br/>
<i>dev_id</i> The identifier of the device to configure.
<br/>
<i>conf_cb</i> Callback function that fills in members of a struct <b>rte_event_eth_rx_adapter_conf</b> struct passed into it.
<br/>
<i>conf_arg</i> Argument that is passed to the conf_cb function.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>int rte_event_eth_rx_adapter_create (uint8_t id, uint8_t dev_id, struct <b>rte_event_port_conf</b> * port_config)</h3>
<p>Create a new ethernet Rx event adapter with the specified identifier. This function uses an internal configuration function that creates an event port. This default function reconfigures the event device with an additional event port and setup the event port using the port_config parameter passed into this function. In case the application needs more control in configuration of the service, it should use the <b>rte_event_eth_rx_adapter_create_ext()</b> version.</p>

<p>When this API is used for creating adapter instance, <b>rte_event_dev_config::nb_event_ports</b><b> is automatically incremented, and event device is reconfigured with additional event port during service initialization. This event device reconfigure logic also increments the </b><b>rte_event_dev_config::nb_single_link_event_port_queues</b><b> parameter if the adapter event port config is of type </b><b>RTE_EVENT_PORT_CFG_SINGLE_LINK</b><b>.</b></p>

<p>Application no longer needs to account for <b>rte_event_dev_config::nb_event_ports</b><b> and </b><b>rte_event_dev_config::nb_single_link_event_port_queues</b><b> parameters required for eth Rx adapter in the event device configuration when the adapter is created with this API.</b></p>

<p><b>Parameters</b></p>
<p><i>id</i> The identifier of the ethernet Rx event adapter.
<br/>
<i>dev_id</i> The identifier of the device to configure.
<br/>
<i>port_config</i> Argument of type <i></i><b>rte_event_port_conf</b><i></i><b> that is passed to the conf_cb function.</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>int rte_event_eth_rx_adapter_create_with_params (uint8_t id, uint8_t dev_id, struct <b>rte_event_port_conf</b> * port_config, struct <b>rte_event_eth_rx_adapter_params</b> * rxa_params)</h3>
<p>This is a variant of <b>rte_event_eth_rx_adapter_create()</b> with additional adapter params specified in struct <b>rte_event_eth_rx_adapter_params</b><b>.</b></p>

<p><b>Parameters</b></p>
<p><i>id</i> The identifier of the ethernet Rx event adapter.
<br/>
<i>dev_id</i> The identifier of the event device to configure.
<br/>
<i>port_config</i> Argument of type <i></i><b>rte_event_port_conf</b><i></i><b> that is passed to the conf_cb function.</b>
<br/>
<i>rxa_params</i> Pointer to struct <b>rte_event_eth_rx_adapter_params</b>. In case of NULL, default values are used.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_eth_rx_adapter_create_ext_with_params (uint8_t id, uint8_t dev_id, <b>rte_event_eth_rx_adapter_conf_cb</b> conf_cb, void * conf_arg, struct <b>rte_event_eth_rx_adapter_params</b> * rxa_params)</h3>
<p>This is a variant of <b>rte_event_eth_rx_adapter_create_ext()</b> with additional adapter params specified in struct <b>rte_event_eth_rx_adapter_params</b><b>.</b></p>

<p><b>Parameters</b></p>
<p><i>id</i> The identifier of the ethernet Rx event adapter.
<br/>
<i>dev_id</i> The identifier of the event device to configure.
<br/>
<i>conf_cb</i> Callback function that fills in members of a struct <b>rte_event_eth_rx_adapter_conf</b> struct passed into it.
<br/>
<i>conf_arg</i> Argument that is passed to the conf_cb function.
<br/>
<i>rxa_params</i> Pointer to struct <b>rte_event_eth_rx_adapter_params</b>. In case of NULL, default values are used.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>int rte_event_eth_rx_adapter_free (uint8_t id)</h3>
<p>Free an event adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure, If the adapter still has Rx queues added to it, the function returns -EBUSY.</li>
</ul> <h3>int rte_event_eth_rx_adapter_queue_add (uint8_t id, uint16_t eth_dev_id, int32_t rx_queue_id, const struct <b>rte_event_eth_rx_adapter_queue_conf</b> * conf)</h3>
<p>Add receive queue to an event adapter. After a queue has been added to the event adapter, the result of the application calling rte_eth_rx_burst(eth_dev_id, rx_queue_id, ..) is undefined.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>eth_dev_id</i> Port identifier of Ethernet device.
<br/>
<i>rx_queue_id</i> Ethernet device receive queue index. If rx_queue_id is -1, then all Rx queues configured for the device are added. If the ethdev Rx queues can only be connected to a single event queue then rx_queue_id is required to be -1.</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_ETH_RX_ADAPTER_CAP_MULTI_EVENTQ</b></p>
<p><b>Parameters</b></p>
<p><i>conf</i> Additional configuration structure of type <i></i><b>rte_event_eth_rx_adapter_queue_conf</b><i></i><b></b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, Receive queue added correctly.</li> <li>&lt;0: Error code on failure.</li> <li>(-EIO) device reconfiguration and restart error. The adapter reconfigures the event device with an additional port if it is required to use a service function for packet transfer from the ethernet device to the event device. If the device had been started before this call, this error code indicates an error in restart following an error in reconfiguration, i.e., a combination of the two error codes.</li>
</ul> <h3>__rte_experimental int rte_event_eth_rx_adapter_queues_add (uint8_t id, uint16_t eth_dev_id, int32_t rx_queue_id[], const struct <b>rte_event_eth_rx_adapter_queue_conf</b> conf[], uint16_t nb_rx_queues)</h3>
<p>Add multiple receive queues to an event adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>eth_dev_id</i> Port identifier of Ethernet device.
<br/>
<i>rx_queue_id</i> Array of Ethernet device receive queue indices. If nb_rx_queues is 0, then rx_queue_id is ignored.
<br/>
<i>conf</i> Array of additional configuration structures of type <i></i><b>rte_event_eth_rx_adapter_queue_conf</b><i></i><b>. conf[i] is used for rx_queue_id[i]. If nb_rx_queues is 0, then conf[0] is used for all Rx queues.</b>
<br/>
<i>nb_rx_queues</i> Number of receive queues to add. If nb_rx_queues is 0, then all Rx queues configured for the device are added with the same configuration in conf[0].</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_ETH_RX_ADAPTER_CAP_MULTI_EVENTQ</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, Receive queues added correctly.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_rx_adapter_queue_del (uint8_t id, uint16_t eth_dev_id, int32_t rx_queue_id)</h3>
<p>Delete receive queue from an event adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>eth_dev_id</i> Port identifier of Ethernet device.
<br/>
<i>rx_queue_id</i> Ethernet device receive queue index. If rx_queue_id is -1, then all Rx queues configured for the device are deleted. If the ethdev Rx queues can only be connected to a single event queue then rx_queue_id is required to be -1.</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_ETH_RX_ADAPTER_CAP_MULTI_EVENTQ</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, Receive queue deleted correctly.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_rx_adapter_start (uint8_t id)</h3>
<p>Start ethernet Rx event adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Adapter started correctly.</li> <li>&lt;0: Error code on failure.</li>
</ul> <p><b>Note</b></p>
<p>The eventdev to which the event_eth_rx_adapter is connected needs to be started before calling <b>rte_event_eth_rx_adapter_start()</b>.</p> <h3>int rte_event_eth_rx_adapter_stop (uint8_t id)</h3>
<p>Stop ethernet Rx event adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Adapter started correctly.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_rx_adapter_stats_get (uint8_t id, struct <b>rte_event_eth_rx_adapter_stats</b> * stats)</h3>
<p>Retrieve statistics for an adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>stats</i> A pointer to structure used to retrieve statistics for an adapter.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, retrieved successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_rx_adapter_stats_reset (uint8_t id)</h3>
<p>Reset statistics for an adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, statistics reset successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_rx_adapter_service_id_get (uint8_t id, uint32_t * service_id)</h3>
<p>Retrieve the service ID of an adapter. If the adapter doesn't use a rte_service function, this function returns -ESRCH.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>service_id</i> A pointer to a uint32_t, to be filled in with the service id.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure, if the adapter doesn't use a rte_service function, this function returns -ESRCH.</li>
</ul> <h3>int rte_event_eth_rx_adapter_cb_register (uint8_t id, uint16_t eth_dev_id, <b>rte_event_eth_rx_adapter_cb_fn</b> cb_fn, void * cb_arg)</h3>
<p>Register callback to process Rx packets, this is supported for SW based packet transfers.</p>
<p><b>See also</b></p>
<p>rte_event_eth_rx_cb_fn</p>
<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>eth_dev_id</i> Port identifier of Ethernet device.
<br/>
<i>cb_fn</i> Callback function.
<br/>
<i>cb_arg</i> Callback arg.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_rx_adapter_vector_limits_get (uint8_t dev_id, uint16_t eth_port_id, struct <b>rte_event_eth_rx_adapter_vector_limits</b> * limits)</h3>
<p>Retrieve vector limits for a given event dev and eth dev pair.</p>
<p><b>See also</b></p>
<p><b>rte_event_eth_rx_adapter_vector_limits</b></p>
<p><b>Parameters</b></p>
<p><i>dev_id</i> Event device identifier.
<br/>
<i>eth_port_id</i> Port identifier of the ethernet device.
<br/>
<i>limits</i> A pointer to <b>rte_event_eth_rx_adapter_vector_limits</b> structure that has to be filled.</p>
<p><b>Returns</b></p> <ul> <li>0: Success.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_rx_adapter_queue_conf_get (uint8_t id, uint16_t eth_dev_id, uint16_t rx_queue_id, struct <b>rte_event_eth_rx_adapter_queue_conf</b> * queue_conf)</h3>
<p>Retrieve Rx queue config information.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>eth_dev_id</i> Port identifier of Ethernet device.
<br/>
<i>rx_queue_id</i> Ethernet device receive queue index.
<br/>
<i>queue_conf</i> Pointer to struct <b>rte_event_eth_rx_adapter_queue_conf</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, Receive queue added correctly.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_rx_adapter_queue_stats_get (uint8_t id, uint16_t eth_dev_id, uint16_t rx_queue_id, struct <b>rte_event_eth_rx_adapter_queue_stats</b> * stats)</h3>
<p>Retrieve Rx queue statistics.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>eth_dev_id</i> Port identifier of Ethernet device.
<br/>
<i>rx_queue_id</i> Ethernet device receive queue index.
<br/>
<i>stats</i> Pointer to struct <b>rte_event_eth_rx_adapter_queue_stats</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, queue buffer stats retrieved.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_rx_adapter_queue_stats_reset (uint8_t id, uint16_t eth_dev_id, uint16_t rx_queue_id)</h3>
<p>Reset Rx queue statistics.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>eth_dev_id</i> Port identifier of Ethernet device.
<br/>
<i>rx_queue_id</i> Ethernet device receive queue index.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, queue buffer stats retrieved.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>int rte_event_eth_rx_adapter_event_port_get (uint8_t id, uint8_t * event_port_id)</h3>
<p>Retrieve the event port ID of an adapter. If the adapter doesn't use a rte_service function, this function returns -ESRCH.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>event_port_id</i> A pointer to a uint8_t, to be filled in with the port id.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure, if the adapter doesn't use a rte_service function, this function returns -ESRCH.</li>
</ul> <h3>int rte_event_eth_rx_adapter_instance_get (uint16_t eth_dev_id, uint16_t rx_queue_id, uint8_t * rxa_inst_id)</h3>
<p>Get RX adapter instance ID for a RX queue</p>

<p><b>Parameters</b></p>
<p><i>eth_dev_id</i> Port identifier of Ethernet device.
<br/>
<i>rx_queue_id</i> Ethernet device receive queue index.
<br/>
<i>rxa_inst_id</i> Pointer to store RX adapter instance identifier. Contains valid Rx adapter instance id when return value is 0</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_eth_rx_adapter_runtime_params_init (struct <b>rte_event_eth_rx_adapter_runtime_params</b> * params)</h3>
<p>Initialize the adapter runtime configuration parameters with default values</p>

<p><b>Parameters</b></p>
<p><i>params</i> A pointer to structure of type struct <b>rte_event_eth_rx_adapter_runtime_params</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_eth_rx_adapter_runtime_params_set (uint8_t id, struct <b>rte_event_eth_rx_adapter_runtime_params</b> * params)</h3>
<p>Set the adapter runtime configuration parameters</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier
<br/>
<i>params</i> A pointer to structure of type struct <b>rte_event_eth_rx_adapter_runtime_params</b> with configuration parameter values. The reserved fields of the structure must be initialized to zero and the valid fields need to be set appropriately. This structure can be initialized using <b>rte_event_eth_rx_adapter_runtime_params_init()</b> to default values or application may reset this structure and update the required fields.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_eth_rx_adapter_runtime_params_get (uint8_t id, struct <b>rte_event_eth_rx_adapter_runtime_params</b> * params)</h3>
<p>Get the adapter runtime configuration parameters</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier
<br/>
<i>params</i> A pointer to structure of type struct <b>rte_event_eth_rx_adapter_runtime_params</b> containing valid adapter parameters when return value is 0.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
