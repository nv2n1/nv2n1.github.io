---
title: "rte_event_vector_adapter_port_conf_cb_t(3)"
name: "rte_event_vector_adapter_port_conf_cb_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_vector_adapter_port_conf_cb_t/"
description: "rte_event_vector_adapter.h"
---

<p>rte_event_vector_adapter.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eventdev.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_event_vector_adapter_conf struct rte_event_vector_adapter_info struct rte_event_vector_adapter_stats struct rte_event_vector_adapter</p><h3>Macros</h3><pre><code>#define RTE_EVENT_VECTOR_ADAPTER_CAP_SOV_EOV RTE_BIT64(0)
#define RTE_EVENT_VECTOR_ENQ_SOV RTE_BIT64(0)
#define RTE_EVENT_VECTOR_ENQ_EOV RTE_BIT64(1)
#define RTE_EVENT_VECTOR_ENQ_FLUSH RTE_BIT64(2)</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_event_vector_adapter_port_conf_cb_t) (uint8_t event_dev_id, uint8_t *event_port_id, void *conf_arg)</code></pre><h3>Functions</h3><pre><code>__rte_experimental struct rte_event_vector_adapter * rte_event_vector_adapter_create (const struct rte_event_vector_adapter_conf *conf)
__rte_experimental struct rte_event_vector_adapter * rte_event_vector_adapter_create_ext (const struct rte_event_vector_adapter_conf *conf, rte_event_vector_adapter_port_conf_cb_t conf_cb, void *conf_arg)
__rte_experimental struct rte_event_vector_adapter * rte_event_vector_adapter_lookup (uint32_t adapter_id)
__rte_experimental int rte_event_vector_adapter_destroy (struct rte_event_vector_adapter *adapter)
__rte_experimental int rte_event_vector_adapter_info_get (uint8_t event_dev_id, struct rte_event_vector_adapter_info *info)
__rte_experimental int rte_event_vector_adapter_conf_get (struct rte_event_vector_adapter *adapter, struct rte_event_vector_adapter_conf *conf)
__rte_experimental uint8_t rte_event_vector_adapter_remaining (uint8_t event_dev_id, uint8_t event_queue_id)
__rte_experimental int rte_event_vector_adapter_stats_get (struct rte_event_vector_adapter *adapter, struct rte_event_vector_adapter_stats *stats)
__rte_experimental int rte_event_vector_adapter_stats_reset (struct rte_event_vector_adapter *adapter)
__rte_experimental int rte_event_vector_adapter_service_id_get (struct rte_event_vector_adapter *adapter, uint32_t *service_id)
static __rte_experimental int rte_event_vector_adapter_enqueue (struct rte_event_vector_adapter *adapter, uint64_t objs[], uint16_t num_elem, uint64_t flags)</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> All functions in this file may be changed or removed without prior notice.</p>
<p>Event vector adapter API.</p>

<p>An event vector adapter has the following working model:</p>

<pre>             ┌──────────┐
             │  Vector  ├─┐
   ---[1]---&gt;│ adapter 0│ │  [1] rte_event_vector_adapter_enqueue()
             └──────────┘ │
             ┌──────────┐ │   ┌──────────┐
             │  Vector  ├─┼──&gt;│  Event   │
   ---[1]---&gt;│ adapter 1│ │   │  Queue 0 │
             └──────────┘ │   └──────────┘
             ┌──────────┐ │
             │  Vector  ├─┘
   ---[1]---&gt;│ adapter n│
             └──────────┘
</pre>
<ul> <li>A vector adapter can be seen as an extension to event queue. It helps in aggregating objects and generating a vector event which is enqueued to the event queue.</li> <li>Multiple vector adapters can be created on an event queue, each with its own unique properties such as event properties, vector size, and timeout. Note: If the target event queue doesn't support <b>RTE_EVENT_QUEUE_CFG_ALL_TYPES</b>, then the vector adapter should use the same schedule type as the event queue.</li> <li>Each vector adapter aggregates 8B objects, generates a vector event and enqueues it to the event queue with the event properties mentioned in <b>rte_event_vector_adapter_conf::ev</b>.</li> <li>After configuring the vector adapter, Application needs to use the <b>rte_event_vector_adapter_enqueue()</b> function to enqueue objects i.e., mbufs/ptrs/u64s to the vector adapter. On reaching the configured vector size or timeout, the vector adapter enqueues the event vector to the event queue. Note: Application should use the event_type and sub_event_type properly identifying the contents of vector event on dequeue.</li> <li>If the vector adapter advertises the <b>RTE_EVENT_VECTOR_ADAPTER_CAP_SOV_EOV</b> capability, application can use the RTE_EVENT_VECTOR_ENQ_[S|E]OV flags to indicate the start and end of a vector event.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>When <b>RTE_EVENT_VECTOR_ENQ_SOV</b> is set, the vector adapter will flush any aggregation in-progress and start aggregating a new vector event with the enqueued objects.</dd> 
<dt> •</dt> 
<dd>When <b>RTE_EVENT_VECTOR_ENQ_EOV</b> is set, the vector adapter will add the objects enqueued to the in-progress aggregation and enqueue the vector event to the event queue, even if configured vector size or timeout is not reached.</dd> 
<dt> •</dt> 
<dd>If both flags are set, the vector adapter will flush any aggregation in progress and enqueue the objects as a new vector event to the event queue.</dd>
</dl>
<ul> <li>If the vector adapter reaches the configured vector size, it will enqueue the aggregated vector event to the event queue.</li> <li>If the vector adapter reaches the configured vector timeout, it will flush the aggregated objects as a vector event if the minimum vector size is reached, if not it will enqueue the objs as single events to the event queue.</li> <li>If the vector adapter is unable to aggregate the objs into a vector event, it will enqueue the objs as single events to the event queue with the event properties mentioned in <b>rte_event_vector_adapter_conf::ev_fallback</b>.</li>
</ul>
<p>Before using the vector adapter, the application has to create and configure an event device and based on the event device capability it might require creating an additional event port.</p>

<p>When the application creates the vector adapter using the <b>rte_event_vector_adapter_create()</b><b> function, the event device driver capabilities are checked. If an in-built port is absent, the application uses the default function to create a new event port. For finer control over event port creation, the application should use the </b><b>rte_event_vector_adapter_create_ext()</b><b> function.</b></p>

<p>The application can enqueue one or more objs to the vector adapter using the <b>rte_event_vector_adapter_enqueue()</b><b> function and control the aggregation using the flags.</b></p>

<p>Vector adapters report stats using the <b>rte_event_vector_adapter_stats_get()</b><b> function and reset the stats using the </b><b>rte_event_vector_adapter_stats_reset()</b><b>.</b></p>

<p>The application can destroy the vector adapter using the <b>rte_event_vector_adapter_destroy()</b><b> function.</b></p>
<p>Definition in file <b>rte_event_vector_adapter.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_EVENT_VECTOR_ADAPTER_CAP_SOV_EOV <b>RTE_BIT64</b>(0)</h3>
<p>Vector adapter supports Start of Vector (SOV) and End of Vector (EOV) flags in the enqueue flags.</p>

<p><b>See also</b></p>
<p><b>RTE_EVENT_VECTOR_ENQ_SOV</b></p>
<p><b>RTE_EVENT_VECTOR_ENQ_EOV</b></p> <p>Definition at line <b>109</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>#define RTE_EVENT_VECTOR_ENQ_SOV <b>RTE_BIT64</b>(0)</h3>
<p>Indicates the start of a vector event. When enqueue is called with <b>RTE_EVENT_VECTOR_ENQ_SOV</b>, the vector adapter will flush any vector aggregation in progress and start aggregating a new vector event with the enqueued objects.</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_VECTOR_ADAPTER_CAP_SOV_EOV</b></p>
<p>Definition at line <b>117</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>#define RTE_EVENT_VECTOR_ENQ_EOV <b>RTE_BIT64</b>(1)</h3>
<p>Indicates the end of a vector event. When enqueue is called with <b>RTE_EVENT_VECTOR_ENQ_EOV</b>, the vector adapter will add the objects to any inprogress aggregation and flush the event vector.</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_VECTOR_ADAPTER_CAP_SOV_EOV</b></p>
<p>Definition at line <b>124</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h3>#define RTE_EVENT_VECTOR_ENQ_FLUSH <b>RTE_BIT64</b>(2)</h3>
<p>Flush any in-progress vector aggregation.</p>
<p>Definition at line <b>130</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_event_vector_adapter_port_conf_cb_t) (uint8_t event_dev_id, uint8_t *event_port_id, void *conf_arg)</h3>
<p>Callback function type for producer port creation.</p>
<p>Definition at line <b>245</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental struct <b>rte_event_vector_adapter</b> * rte_event_vector_adapter_create (const struct <b>rte_event_vector_adapter_conf</b> * conf)</h3>
<p>Create an event vector adapter.</p>

<p>This function creates an event vector adapter based on the provided configuration. The adapter can be used to combine multiple mbufs/ptrs/u64s into a single vector event, i.e., rte_event_vector, which is then enqueued to the event queue provided.</p>
<p><b>See also</b></p>
<p>rte_event_vector_adapter_conf::ev::queue_id</p>
<p><b>Parameters</b></p>
<p><i>conf</i> Configuration for the event vector adapter.</p>
<p><b>Returns</b></p> <ul> <li>Pointer to the created event vector adapter on success.</li> <li>NULL on failure with rte_errno set to the error code. Possible rte_errno values include:</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>EINVAL: Invalid event device identifier specified in config.</dd> 
<dt> •</dt> 
<dd>ENOMEM: Unable to allocate sufficient memory for adapter instances.</dd> 
<dt> •</dt> 
<dd>ENOSPC: Maximum number of adapters already created.</dd>
</dl> <h3>__rte_experimental struct <b>rte_event_vector_adapter</b> * rte_event_vector_adapter_create_ext (const struct <b>rte_event_vector_adapter_conf</b> * conf, <b>rte_event_vector_adapter_port_conf_cb_t</b> conf_cb, void * conf_arg)</h3>
<p>Create an event vector adapter with the supplied callback.</p>

<p>This function can be used to have a more granular control over the event vector adapter creation. If a built-in port is absent, then the function uses the callback provided to create and get the port id to be used as a producer port.</p>

<p><b>Parameters</b></p>
<p><i>conf</i> The event vector adapter configuration structure.
<br/>
<i>conf_cb</i> The port config callback function.
<br/>
<i>conf_arg</i> Opaque pointer to the argument for the callback function.</p>
<p><b>Returns</b></p> <ul> <li>Pointer to the new allocated event vector adapter on success.</li> <li>NULL on error with rte_errno set appropriately Possible rte_errno values include:</li> <li>ERANGE: vector_timeout_ns is not in supported range.</li> <li>ENOMEM: Unable to allocate sufficient memory for adapter instances.</li> <li>EINVAL: Invalid event device identifier specified in config.</li> <li>ENOSPC: Maximum number of adapters already created.</li>
</ul> <h3>__rte_experimental struct <b>rte_event_vector_adapter</b> * rte_event_vector_adapter_lookup (uint32_t adapter_id)</h3>
<p>Lookup an event vector adapter using its identifier.</p>

<p>This function returns the event vector adapter based on the adapter_id. This is useful when the adapter is created in another process and the application wants to use the adapter in the current process.</p>

<p><b>Parameters</b></p>
<p><i>adapter_id</i> Identifier of the event vector adapter to look up.</p>
<p><b>Returns</b></p> <ul> <li>Pointer to the event vector adapter on success.</li> <li>NULL if the adapter is not found.</li>
</ul> <h3>__rte_experimental int rte_event_vector_adapter_destroy (struct <b>rte_event_vector_adapter</b> * adapter)</h3>
<p>Destroy an event vector adapter.</p>

<p>This function releases the resources associated with the event vector adapter.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> Pointer to the event vector adapter to be destroyed.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative value on failure with rte_errno set to the error code.</li>
</ul> <h3>__rte_experimental int rte_event_vector_adapter_info_get (uint8_t event_dev_id, struct <b>rte_event_vector_adapter_info</b> * info)</h3>
<p>Get the vector info of an event vector adapter.</p>

<p>This function retrieves the vector info of the event vector adapter.</p>

<p><b>Parameters</b></p>
<p><i>event_dev_id</i> Event device identifier.
<br/>
<i>info</i> Pointer to the structure where the vector info will be stored.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value on failure.</p><ul> <li>EINVAL if the event device identifier is invalid.</li> <li>ENOTSUP if the event device does not support vector adapters.</li>
</ul> <h3>__rte_experimental int rte_event_vector_adapter_conf_get (struct <b>rte_event_vector_adapter</b> * adapter, struct <b>rte_event_vector_adapter_conf</b> * conf)</h3>
<p>Get the configuration of an event vector adapter.</p>

<p>This function retrieves the configuration of the event vector adapter.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> Pointer to the event vector adapter.
<br/>
<i>conf</i> Pointer to the structure where the configuration will be stored.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value on failure.</p> <h3>__rte_experimental uint8_t rte_event_vector_adapter_remaining (uint8_t event_dev_id, uint8_t event_queue_id)</h3>
<p>Get the remaining event vector adapters.</p>

<p>This function retrieves the number of remaining event vector adapters available for a given event device and event queue.</p>

<p><b>Parameters</b></p>
<p><i>event_dev_id</i> Event device identifier.
<br/>
<i>event_queue_id</i> Event queue identifier.</p>
<p><b>Returns</b></p>
<p>Number of remaining slots available for enqueuing events.</p> <h3>__rte_experimental int rte_event_vector_adapter_stats_get (struct <b>rte_event_vector_adapter</b> * adapter, struct <b>rte_event_vector_adapter_stats</b> * stats)</h3>
<p>Get the event vector adapter statistics.</p>

<p>This function retrieves the statistics of the event vector adapter.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> Pointer to the event vector adapter.
<br/>
<i>stats</i> Pointer to the structure where the statistics will be stored.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value on failure.</p> <h3>__rte_experimental int rte_event_vector_adapter_stats_reset (struct <b>rte_event_vector_adapter</b> * adapter)</h3>
<p>Reset the event vector adapter statistics.</p>

<p>This function resets the statistics of the event vector adapter to their default values.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> Pointer to the event vector adapter whose statistics are to be reset.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value on failure.</p> <h3>__rte_experimental int rte_event_vector_adapter_service_id_get (struct <b>rte_event_vector_adapter</b> * adapter, uint32_t * service_id)</h3>
<p>Retrieve the service ID of the event vector adapter. If the adapter doesn't use an rte_service function, this function returns -ESRCH.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to an event vector adapter.
<br/>
<i>service_id</i> A pointer to a uint32_t, to be filled in with the service id.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li> <li>-ESRCH: the adapter does not require a service to operate</li>
</ul> <h3>__rte_experimental int rte_event_vector_adapter_enqueue (struct <b>rte_event_vector_adapter</b> * adapter, uint64_t objs[], uint16_t num_elem, uint64_t flags) [inline], [static]</h3>
<p>Enqueue objs into the event vector adapter.</p>

<p>This function enqueues a specified number of objs into the event vector adapter. The objs are combined into a single vector event, i.e., rte_event_vector, which is then enqueued to the event queue configured in the adapter.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> Pointer to the event vector adapter.
<br/>
<i>objs</i> Array of objs to be enqueued.
<br/>
<i>num_elem</i> Number of objs to be enqueued.
<br/>
<i>flags</i> Flags to be used for the enqueue operation.</p>
<p><b>Returns</b></p>
<p>Number of objs enqueued on success.</p>
<p>Definition at line <b>455</b> of file <b>rte_event_vector_adapter.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
