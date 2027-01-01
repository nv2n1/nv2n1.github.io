---
title: "rte_event_dma_adapter_runtime_params_init(3)"
name: "rte_event_dma_adapter_runtime_params_init"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_dma_adapter_runtime_params_init/"
description: "rte_event_dma_adapter.h"
---

<p>rte_event_dma_adapter.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_dmadev.h&gt;
#include &lt;rte_eventdev.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_event_dma_adapter_conf struct rte_event_dma_adapter_runtime_params struct rte_event_dma_adapter_stats</p><h3>Typedefs</h3><pre><code>typedef int(* rte_event_dma_adapter_conf_cb) (uint8_t id, uint8_t evdev_id, struct rte_event_dma_adapter_conf *conf, void *arg)</code></pre><h3>Enumerations</h3><p>enum rte_event_dma_adapter_mode { RTE_EVENT_DMA_ADAPTER_OP_NEW, RTE_EVENT_DMA_ADAPTER_OP_FORWARD }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_event_dma_adapter_create_ext (uint8_t id, uint8_t evdev_id, rte_event_dma_adapter_conf_cb conf_cb, enum rte_event_dma_adapter_mode mode, void *conf_arg)
__rte_experimental int rte_event_dma_adapter_create (uint8_t id, uint8_t evdev_id, struct rte_event_port_conf *port_config, enum rte_event_dma_adapter_mode mode)
__rte_experimental int rte_event_dma_adapter_free (uint8_t id)
__rte_experimental int rte_event_dma_adapter_event_port_get (uint8_t id, uint8_t *event_port_id)
__rte_experimental int rte_event_dma_adapter_vchan_add (uint8_t id, int16_t dmadev_id, uint16_t vchan, const struct rte_event *event)
__rte_experimental int rte_event_dma_adapter_vchan_del (uint8_t id, int16_t dmadev_id, uint16_t vchan)
__rte_experimental int rte_event_dma_adapter_service_id_get (uint8_t id, uint32_t *service_id)
__rte_experimental int rte_event_dma_adapter_start (uint8_t id)
__rte_experimental int rte_event_dma_adapter_stop (uint8_t id)
__rte_experimental int rte_event_dma_adapter_runtime_params_init (struct rte_event_dma_adapter_runtime_params *params)
__rte_experimental int rte_event_dma_adapter_runtime_params_set (uint8_t id, struct rte_event_dma_adapter_runtime_params *params)
__rte_experimental int rte_event_dma_adapter_runtime_params_get (uint8_t id, struct rte_event_dma_adapter_runtime_params *params)
__rte_experimental int rte_event_dma_adapter_stats_get (uint8_t id, struct rte_event_dma_adapter_stats *stats)
__rte_experimental int rte_event_dma_adapter_stats_reset (uint8_t id)
__rte_experimental uint16_t rte_event_dma_adapter_enqueue (uint8_t evdev_id, uint8_t port_id, struct rte_event ev[], uint16_t nb_events)</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> All functions in this file may be changed or removed without prior notice.</p>
<p>DMA Event Adapter API.</p>

<p>Eventdev library provides adapters to bridge between various components for providing new event source. The event DMA adapter is one of those adapters which is intended to bridge between event devices and DMA devices.</p>

<p>The DMA adapter adds support to enqueue / dequeue DMA operations to / from event device. The packet flow between DMA device and the event device can be accomplished using both SW and HW based transfer mechanisms. The adapter uses an EAL service core function for SW based packet transfer and uses the eventdev PMD functions to configure HW based packet transfer between the DMA device and the event device.</p>

<p>The application can choose to submit a DMA operation directly to an DMA device or send it to the DMA adapter via eventdev based on RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_OP_FWD capability. The first mode is known as the event new (RTE_EVENT_DMA_ADAPTER_OP_NEW) mode and the second as the event forward (RTE_EVENT_DMA_ADAPTER_OP_FORWARD) mode. The choice of mode can be specified while creating the adapter. In the former mode, it is an application responsibility to enable ingress packet ordering. In the latter mode, it is the adapter responsibility to enable the ingress packet ordering.</p>

<p>Working model of RTE_EVENT_DMA_ADAPTER_OP_NEW mode:</p>

<pre>           +--------------+         +--------------+
           |              |         |   DMA stage  |
           | Application  |---[2]--&gt;| + enqueue to |
           |              |         |     dmadev   |
           +--------------+         +--------------+
               ^   ^                       |
               |   |                      [3]
              [6] [1]                      |
               |   |                       |
           +--------------+                |
           |              |                |
           | Event device |                |
           |              |                |
           +--------------+                |
                  ^                        |
                  |                        |
                 [5]                       |
                  |                        v
           +--------------+         +--------------+
           |              |         |              |
           |  DMA adapter |&lt;--[4]---|    dmadev    |
           |              |         |              |
           +--------------+         +--------------+
    [1] Application dequeues events from the previous stage.
    [2] Application prepares the DMA operations.
    [3] DMA operations are submitted to dmadev by application.
    [4] DMA adapter dequeues DMA completions from dmadev.
    [5] DMA adapter enqueues events to the eventdev.
    [6] Application dequeues from eventdev for further processing.
</pre>
<p>In the RTE_EVENT_DMA_ADAPTER_OP_NEW mode, application submits DMA operations directly to DMA device. The DMA adapter then dequeues DMA completions from DMA device and enqueue events to the event device. This mode does not ensure ingress ordering, if the application directly enqueues to dmadev without going through DMA / atomic stage i.e. removing item [1] and [2].</p>

<p>Events dequeued from the adapter will be treated as new events. In this mode, application needs to specify event information (response information) which is needed to enqueue an event after the DMA operation is completed.</p>

<p>Working model of RTE_EVENT_DMA_ADAPTER_OP_FORWARD mode:</p>

<pre>           +--------------+         +--------------+
   --[1]--&gt;|              |---[2]--&gt;|  Application |
           | Event device |         |      in      |
   &lt;--[8]--|              |&lt;--[3]---| Ordered stage|
           +--------------+         +--------------+
               ^      |
               |     [4]
              [7]     |
               |      v
          +----------------+       +--------------+
          |                |--[5]-&gt;|              |
          |   DMA adapter  |       |     dmadev   |
          |                |&lt;-[6]--|              |
          +----------------+       +--------------+
    [1] Events from the previous stage.
    [2] Application in ordered stage dequeues events from eventdev.
    [3] Application enqueues DMA operations as events to eventdev.
    [4] DMA adapter dequeues event from eventdev.
    [5] DMA adapter submits DMA operations to dmadev (Atomic stage).
    [6] DMA adapter dequeues DMA completions from dmadev
    [7] DMA adapter enqueues events to the eventdev
    [8] Events to the next stage
</pre>
<p>In the event forward (RTE_EVENT_DMA_ADAPTER_OP_FORWARD) mode, if the HW supports the capability RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_OP_FWD, application can directly submit the DMA operations to the dmadev. If not, application retrieves the event port of the DMA adapter through the API, rte_event_DMA_adapter_event_port_get(). Then, links its event queue to this port and starts enqueuing DMA operations as events to the eventdev. The adapter then dequeues the events and submits the DMA operations to the dmadev. After the DMA completions, the adapter enqueues events to the event device.</p>

<p>Application can use this mode, when ingress packet ordering is needed. Events dequeued from the adapter will be treated as forwarded events. In this mode, the application needs to specify the dmadev ID and queue pair ID (request information) needed to enqueue an DMA operation in addition to the event information (response information) needed to enqueue an event after the DMA operation has completed.</p>

<p>The event DMA adapter provides common APIs to configure the packet flow from the DMA device to event devices for both SW and HW based transfers. The DMA event adapter's functions are:</p>

<ul> <li><b>rte_event_dma_adapter_create_ext()</b></li> <li><b>rte_event_dma_adapter_create()</b></li> <li><b>rte_event_dma_adapter_free()</b></li> <li><b>rte_event_dma_adapter_vchan_add()</b></li> <li><b>rte_event_dma_adapter_vchan_del()</b></li> <li><b>rte_event_dma_adapter_start()</b></li> <li><b>rte_event_dma_adapter_stop()</b></li> <li><b>rte_event_dma_adapter_stats_get()</b></li> <li><b>rte_event_dma_adapter_stats_reset()</b></li>
</ul>
<p>The application creates an instance using <b>rte_event_dma_adapter_create()</b> or <b>rte_event_dma_adapter_create_ext()</b>.</p>

<p>dmadev queue pair addition / deletion is done using the <b>rte_event_dma_adapter_vchan_add()</b> / <b>rte_event_dma_adapter_vchan_del()</b> APIs. If HW supports the capability RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_VCHAN_EV_BIND, event information must be passed to the add API.</p>
<p>Definition in file <b>rte_event_dma_adapter.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_event_dma_adapter_conf_cb) (uint8_t id, uint8_t evdev_id, struct <b>rte_event_dma_adapter_conf</b> *conf, void *arg)</h3>
<p>Function type used for adapter configuration callback. The callback is used to fill in members of the struct <b>rte_event_dma_adapter_conf</b>, this callback is invoked when creating a SW service for packet transfer from dmadev vchan to the event device. The SW service is created within the function, <b>rte_event_dma_adapter_vchan_add()</b>, if SW based packet transfers from dmadev vchan to the event device are required.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>evdev_id</i> Event device identifier.
<br/>
<i>conf</i> Structure that needs to be populated by this callback.
<br/>
<i>arg</i> Argument to the callback. This is the same as the conf_arg passed to the <b>rte_event_dma_adapter_create_ext()</b>.</p>
<p>Definition at line <b>234</b> of file <b>rte_event_dma_adapter.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_event_dma_adapter_mode</b></h3>
<p>DMA event adapter mode</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_EVENT_DMA_ADAPTER_OP_NEW </i></b></dt> 
<dd>Start the DMA adapter in event new mode.</dd>
</dl>
<p><b>See also</b></p>
<p><b>RTE_EVENT_OP_NEW</b>.</p>
<p>Application submits DMA operations to the dmadev. Adapter only dequeues the DMA completions from dmadev and enqueue events to the eventdev.</p>
<dl> 
<dt><b><i>RTE_EVENT_DMA_ADAPTER_OP_FORWARD </i></b></dt> 
<dd>Start the DMA adapter in event forward mode.</dd>
</dl>
<p><b>See also</b></p>
<p><b>RTE_EVENT_OP_FORWARD</b>.</p>
<p>Application submits DMA requests as events to the DMA adapter or DMA device based on RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_OP_FWD capability. DMA completions are enqueued back to the eventdev by DMA adapter.</p>
<p>Definition at line <b>157</b> of file <b>rte_event_dma_adapter.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_event_dma_adapter_create_ext (uint8_t id, uint8_t evdev_id, <b>rte_event_dma_adapter_conf_cb</b> conf_cb, enum <b>rte_event_dma_adapter_mode</b> mode, void * conf_arg)</h3>
<p>Create a new event DMA adapter with the specified identifier.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>evdev_id</i> Event device identifier.
<br/>
<i>conf_cb</i> Callback function that fills in members of a struct <b>rte_event_dma_adapter_conf</b> struct passed into it.
<br/>
<i>mode</i> Flag to indicate the mode of the adapter.</p>
<p><b>See also</b></p>
<p><b>rte_event_dma_adapter_mode</b></p>
<p><b>Parameters</b></p>
<p><i>conf_arg</i> Argument that is passed to the conf_cb function.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_create (uint8_t id, uint8_t evdev_id, struct <b>rte_event_port_conf</b> * port_config, enum <b>rte_event_dma_adapter_mode</b> mode)</h3>
<p>Create a new event DMA adapter with the specified identifier. This function uses an internal configuration function that creates an event port. This default function reconfigures the event device with an additional event port and set up the event port using the port_config parameter passed into this function. In case the application needs more control in configuration of the service, it should use the <b>rte_event_dma_adapter_create_ext()</b> version.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>evdev_id</i> Event device identifier.
<br/>
<i>port_config</i> Argument of type <i></i><b>rte_event_port_conf</b><i></i><b> that is passed to the conf_cb function.</b>
<br/>
<i>mode</i> Flag to indicate the mode of the adapter.</p>
<p><b>See also</b></p>
<p><b>rte_event_dma_adapter_mode</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_free (uint8_t id)</h3>
<p>Free an event DMA adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure, If the adapter still has queue pairs added to it, the function returns -EBUSY.</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_event_port_get (uint8_t id, uint8_t * event_port_id)</h3>
<p>Retrieve the event port of an adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>event_port_id</i> Application links its event queue to this adapter port which is used in RTE_EVENT_DMA_ADAPTER_OP_FORWARD mode.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_vchan_add (uint8_t id, int16_t dmadev_id, uint16_t vchan, const struct <b>rte_event</b> * event)</h3>
<p>Add a vchan to an event DMA adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>dmadev_id</i> dmadev identifier.
<br/>
<i>vchan</i> DMA device vchan identifier. If vchan is set -1, adapter adds all the preconfigured vchan to the instance.
<br/>
<i>event</i> If HW supports dmadev vchan to event queue binding, application is expected to fill in event information, else it will be NULL.</p>
<p><b>See also</b></p>
<p><b>RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_VCHAN_EV_BIND</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, vchan added correctly.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_vchan_del (uint8_t id, int16_t dmadev_id, uint16_t vchan)</h3>
<p>Delete a vchan from an event DMA adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>dmadev_id</i> DMA device identifier.
<br/>
<i>vchan</i> DMA device vchan identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, vchan deleted successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_service_id_get (uint8_t id, uint32_t * service_id)</h3>
<p>Retrieve the service ID of an adapter. If the adapter doesn't use a rte_service function, this function returns -ESRCH.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>service_id</i> A pointer to a uint32_t, to be filled in with the service id.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure, if the adapter doesn't use a rte_service function, this function returns -ESRCH.</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_start (uint8_t id)</h3>
<p>Start event DMA adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, adapter started successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <p><b>Note</b></p>
<p>The eventdev and dmadev to which the event_dma_adapter is connected should be started before calling <b>rte_event_dma_adapter_start()</b>.</p> <h3>__rte_experimental int rte_event_dma_adapter_stop (uint8_t id)</h3>
<p>Stop event DMA adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, adapter stopped successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_runtime_params_init (struct <b>rte_event_dma_adapter_runtime_params</b> * params)</h3>
<p>Initialize the adapter runtime configuration parameters</p>

<p><b>Parameters</b></p>
<p><i>params</i> A pointer to structure of type struct <b>rte_event_dma_adapter_runtime_params</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_runtime_params_set (uint8_t id, struct <b>rte_event_dma_adapter_runtime_params</b> * params)</h3>
<p>Set the adapter runtime configuration parameters</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier
<br/>
<i>params</i> A pointer to structure of type struct <b>rte_event_dma_adapter_runtime_params</b> with configuration parameter values. The reserved fields of this structure must be initialized to zero and the valid fields need to be set appropriately. This struct can be initialized using <b>rte_event_dma_adapter_runtime_params_init()</b> API to default values or application may reset this struct and update required fields.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_runtime_params_get (uint8_t id, struct <b>rte_event_dma_adapter_runtime_params</b> * params)</h3>
<p>Get the adapter runtime configuration parameters</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier
<br/>
<i>params</i> A pointer to structure of type struct <b>rte_event_dma_adapter_runtime_params</b> containing valid adapter parameters when return value is 0.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_stats_get (uint8_t id, struct <b>rte_event_dma_adapter_stats</b> * stats)</h3>
<p>Retrieve statistics for an adapter</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.
<br/>
<i>stats</i> A pointer to structure used to retrieve statistics for an adapter.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, retrieved successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_stats_reset (uint8_t id)</h3>
<p>Reset statistics for an adapter.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Adapter identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, statistics reset successfully.</li> <li>&lt;0: Error code on failure.</li>
</ul> <h3>__rte_experimental uint16_t rte_event_dma_adapter_enqueue (uint8_t evdev_id, uint8_t port_id, struct <b>rte_event</b> ev[], uint16_t nb_events)</h3>
<p>Enqueue a burst of DMA operations as event objects supplied in <i></i><b>rte_event</b><i></i><b> structure on an event DMA adapter designated by its event </b><i>evdev_id</i><b> through the event port specified by </b><i>port_id</i><b>. This function is supported if the eventdev PMD has the </b><b>RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_OP_FWD</b><b> capability flag set.</b></p>

<p>The <i>nb_events</i> parameter is the number of event objects to enqueue that are supplied in the <i>ev</i> array of <i></i><b>rte_event</b><i></i><b> structure.</b></p>

<p>The <b>rte_event_dma_adapter_enqueue()</b> function returns the number of event objects it actually enqueued. A return value equal to <i>nb_events</i> means that all event objects have been enqueued.</p>

<p><b>Parameters</b></p>
<p><i>evdev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>ev</i> Points to an array of <i>nb_events</i> objects of type <i></i><b>rte_event</b><i></i><b> structure which contain the event object enqueue operations to be processed.</b>
<br/>
<i>nb_events</i> The number of event objects to enqueue, typically number of rte_event_port_attr_get(...RTE_EVENT_PORT_ATTR_ENQ_DEPTH...) available for this port.</p>
<p><b>Returns</b></p>
<p>The number of event objects actually enqueued on the event device. The return value can be less than the value of the <i>nb_events</i> parameter when the event devices queue is full or if invalid parameters are specified in a <i></i><b>rte_event</b><i></i><b>. If the return value is less than </b><i>nb_events</i><b>, the remaining events at the end of ev[] are not consumed and the caller has to take care of them, and rte_errno is set accordingly. Possible errno values include:</b></p><ul> <li>EINVAL: The port ID is invalid, device ID is invalid, an event's queue ID is invalid, or an event's sched type doesn't match the capabilities of the destination queue.</li> <li>ENOSPC: The event port was backpressured and unable to enqueue one or more events. This error code is only applicable to closed systems.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
