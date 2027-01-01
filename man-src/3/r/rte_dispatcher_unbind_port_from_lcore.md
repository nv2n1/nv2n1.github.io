---
title: "rte_dispatcher_unbind_port_from_lcore(3)"
name: "rte_dispatcher_unbind_port_from_lcore"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dispatcher_unbind_port_from_lcore/"
description: "rte_dispatcher.h"
---

<p>rte_dispatcher.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_eventdev.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_dispatcher_stats</p><h3>Typedefs</h3><pre><code>typedef bool(* rte_dispatcher_match_t) (const struct rte_event *event, void *cb_data)
typedef void(* rte_dispatcher_process_t) (uint8_t event_dev_id, uint8_t event_port_id, struct rte_event *events, uint16_t num, void *cb_data)
typedef void(* rte_dispatcher_finalize_t) (uint8_t event_dev_id, uint8_t event_port_id, void *cb_data)</code></pre><h3>Functions</h3><pre><code>__rte_experimental struct rte_dispatcher * rte_dispatcher_create (uint8_t event_dev_id)
__rte_experimental int rte_dispatcher_free (struct rte_dispatcher *dispatcher)
__rte_experimental uint32_t rte_dispatcher_service_id_get (const struct rte_dispatcher *dispatcher)
__rte_experimental int rte_dispatcher_bind_port_to_lcore (struct rte_dispatcher *dispatcher, uint8_t event_port_id, uint16_t batch_size, uint64_t timeout, unsigned int lcore_id)
__rte_experimental int rte_dispatcher_unbind_port_from_lcore (struct rte_dispatcher *dispatcher, uint8_t event_port_id, unsigned int lcore_id)
__rte_experimental int rte_dispatcher_register (struct rte_dispatcher *dispatcher, rte_dispatcher_match_t match_fun, void *match_cb_data, rte_dispatcher_process_t process_fun, void *process_cb_data)
__rte_experimental int rte_dispatcher_unregister (struct rte_dispatcher *dispatcher, int handler_id)
__rte_experimental int rte_dispatcher_finalize_register (struct rte_dispatcher *dispatcher, rte_dispatcher_finalize_t finalize_fun, void *finalize_data)
__rte_experimental int rte_dispatcher_finalize_unregister (struct rte_dispatcher *dispatcher, int reg_id)
__rte_experimental void rte_dispatcher_start (struct rte_dispatcher *dispatcher)
__rte_experimental void rte_dispatcher_stop (struct rte_dispatcher *dispatcher)
__rte_experimental void rte_dispatcher_stats_get (const struct rte_dispatcher *dispatcher, struct rte_dispatcher_stats *stats)
__rte_experimental void rte_dispatcher_stats_reset (struct rte_dispatcher *dispatcher)</code></pre><h2>Detailed Description</h2>
<p>RTE Dispatcher</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> All functions in this file may be changed or removed without prior notice.</p>
<p>The purpose of the dispatcher is to help decouple different parts of an application (e.g., modules), sharing the same underlying event device.</p>
<p>Definition in file <b>rte_dispatcher.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> bool(* rte_dispatcher_match_t) (const struct <b>rte_event</b> *event, void *cb_data)</h3>
<p>Function prototype for match callbacks.</p>

<p>Match callbacks are used by an application to decide how the dispatcher distributes events to different parts of the application.</p>

<p>The application is not expected to process the event at the point of the match call. Such matters should be deferred to the process callback invocation.</p>

<p>The match callback may be used as an opportunity to prefetch data.</p>

<p><b>Parameters</b></p>
<p><i>event</i> Pointer to event
<br/>
<i>cb_data</i> The pointer supplied by the application in <b>rte_dispatcher_register()</b>.</p>
<p><b>Returns</b></p>
<p>Returns true in case this event should be delivered (via the process callback), and false otherwise.</p>
<p>Definition at line <b>56</b> of file <b>rte_dispatcher.h</b>.</p> <h3><b>typedef</b> void(* rte_dispatcher_process_t) (uint8_t event_dev_id, uint8_t event_port_id, struct <b>rte_event</b> *events, uint16_t num, void *cb_data)</h3>
<p>Function prototype for process callbacks.</p>

<p>The process callbacks are used by the dispatcher to deliver events for processing.</p>

<p><b>Parameters</b></p>
<p><i>event_dev_id</i> The originating event device id.
<br/>
<i>event_port_id</i> The originating event port.
<br/>
<i>events</i> Pointer to an array of events.
<br/>
<i>num</i> The number of events in the events array.
<br/>
<i>cb_data</i> The pointer supplied by the application in <b>rte_dispatcher_register()</b>.</p>
<p>Definition at line <b>81</b> of file <b>rte_dispatcher.h</b>.</p> <h3><b>typedef</b> void(* rte_dispatcher_finalize_t) (uint8_t event_dev_id, uint8_t event_port_id, void *cb_data)</h3>
<p>Function prototype for finalize callbacks.</p>

<p>The finalize callbacks are used by the dispatcher to notify the application it has delivered all events from a particular batch dequeued from the event device.</p>

<p><b>Parameters</b></p>
<p><i>event_dev_id</i> The originating event device id.
<br/>
<i>event_port_id</i> The originating event port.
<br/>
<i>cb_data</i> The pointer supplied by the application in <b>rte_dispatcher_finalize_register()</b>.</p>
<p>Definition at line <b>102</b> of file <b>rte_dispatcher.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental struct rte_dispatcher * rte_dispatcher_create (uint8_t event_dev_id)</h3>
<p>Create a dispatcher with the specified id.</p>

<p><b>Parameters</b></p>
<p><i>event_dev_id</i> The identifier of the event device from which this dispatcher will dequeue events.</p>
<p><b>Returns</b></p>
<p>A pointer to a new dispatcher instance, or NULL on failure, in which case rte_errno is set.</p> <h3>__rte_experimental int rte_dispatcher_free (struct rte_dispatcher * dispatcher)</h3>
<p>Free a dispatcher.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li>
</ul> <h3>__rte_experimental uint32_t rte_dispatcher_service_id_get (const struct rte_dispatcher * dispatcher)</h3>
<p>Retrieve the service identifier of a dispatcher.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.</p>
<p><b>Returns</b></p>
<p>The dispatcher service's id.</p> <h3>__rte_experimental int rte_dispatcher_bind_port_to_lcore (struct rte_dispatcher * dispatcher, uint8_t event_port_id, uint16_t batch_size, uint64_t timeout, unsigned int lcore_id)</h3>
<p>Binds an event device port to a specific lcore on the specified dispatcher.</p>

<p>This function configures the event port id to be used by the event dispatcher service, if run on the specified lcore.</p>

<p>Multiple event device ports may be bound to the same lcore. A particular port must not be bound to more than one lcore.</p>

<p>If the dispatcher service is mapped (with <b>rte_service_map_lcore_set()</b>) to a lcore to which no ports are bound, the service function will be a no-operation.</p>

<p>This function may be called by any thread (including unregistered non-EAL threads), but not while the dispatcher is running on lcore specified by lcore_id.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.
<br/>
<i>event_port_id</i> The event device port identifier.
<br/>
<i>batch_size</i> The batch size to use in <b>rte_event_dequeue_burst()</b>, for the configured event device port and lcore.
<br/>
<i>timeout</i> The timeout parameter to use in <b>rte_event_dequeue_burst()</b>, for the configured event device port and lcore.
<br/>
<i>lcore_id</i> The lcore by which this event port will be used.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-ENOMEM: Unable to allocate sufficient resources.</li> <li>-EEXISTS: Event port is already configured.</li> <li>-EINVAL: Invalid arguments.</li>
</ul> <h3>__rte_experimental int rte_dispatcher_unbind_port_from_lcore (struct rte_dispatcher * dispatcher, uint8_t event_port_id, unsigned int lcore_id)</h3>
<p>Unbind an event device port from a specific lcore.</p>

<p>This function may be called by any thread (including unregistered non-EAL threads), but not while the dispatcher is running on lcore specified by lcore_id.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.
<br/>
<i>event_port_id</i> The event device port identifier.
<br/>
<i>lcore_id</i> The lcore which was using this event port.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-ENOENT: Event port id not bound to this lcore_id.</li>
</ul> <h3>__rte_experimental int rte_dispatcher_register (struct rte_dispatcher * dispatcher, <b>rte_dispatcher_match_t</b> match_fun, void * match_cb_data, <b>rte_dispatcher_process_t</b> process_fun, void * process_cb_data)</h3>
<p>Register an event handler.</p>

<p>The match callback function is used to select if a particular event should be delivered, using the corresponding process callback function.</p>

<p>The reason for having two distinct steps is to allow the dispatcher to deliver all events as a batch. This in turn will cause processing of a particular kind of events to happen in a back-to-back manner, improving cache locality.</p>

<p>The list of handler callback functions is shared among all lcores, but will only be executed on lcores which has an eventdev port bound to them, and which are running the dispatcher service.</p>

<p>An event is delivered to at most one handler. Events where no handler is found are dropped.</p>

<p>The application must not depend on the order of which the match functions are invoked.</p>

<p>Ordering of events is not guaranteed to be maintained between different deliver callbacks. For example, suppose there are two callbacks registered, matching different subsets of events arriving on an atomic queue. A batch of events [ev0, ev1, ev2] are dequeued on a particular port, all pertaining to the same flow. The match callback for registration A returns true for ev0 and ev2, and the matching function for registration B for ev1. In that scenario, the dispatcher may choose to deliver first [ev0, ev2] using A's deliver function, and then [ev1] to B - or vice versa.</p>

<p><b>rte_dispatcher_register()</b> may be called by any thread (including unregistered non-EAL threads), but not while the event dispatcher is running on any service lcore.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.
<br/>
<i>match_fun</i> The match callback function.
<br/>
<i>match_cb_data</i> A pointer to some application-specific opaque data (or NULL), which is supplied back to the application when match_fun is called.
<br/>
<i>process_fun</i> The process callback function.
<br/>
<i>process_cb_data</i> A pointer to some application-specific opaque data (or NULL), which is supplied back to the application when process_fun is called.</p>
<p><b>Returns</b></p> <ul> <li>&gt;= 0: The identifier for this registration.</li> <li>-ENOMEM: Unable to allocate sufficient resources.</li>
</ul> <h3>__rte_experimental int rte_dispatcher_unregister (struct rte_dispatcher * dispatcher, int handler_id)</h3>
<p>Unregister an event handler.</p>

<p>This function may be called by any thread (including unregistered non-EAL threads), but not while the dispatcher is running on any service lcore.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.
<br/>
<i>handler_id</i> The handler registration id returned by the original <b>rte_dispatcher_register()</b> call.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-EINVAL: The handler_id parameter was invalid.</li>
</ul> <h3>__rte_experimental int rte_dispatcher_finalize_register (struct rte_dispatcher * dispatcher, <b>rte_dispatcher_finalize_t</b> finalize_fun, void * finalize_data)</h3>
<p>Register a finalize callback function.</p>

<p>An application may optionally install one or more finalize callbacks.</p>

<p>All finalize callbacks are invoked by the dispatcher when a complete batch of events (retrieve using <b>rte_event_dequeue_burst()</b>) have been delivered to the application (or have been dropped).</p>

<p>The finalize callback is not tied to any particular handler.</p>

<p>The finalize callback provides an opportunity for the application to do per-batch processing. One case where this may be useful is if an event output buffer is used, and is shared among several handlers. In such a case, proper output buffer flushing may be assured using a finalize callback.</p>

<p><b>rte_dispatcher_finalize_register()</b> may be called by any thread (including unregistered non-EAL threads), but not while the dispatcher is running on any service lcore.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.
<br/>
<i>finalize_fun</i> The function called after completing the processing of a dequeue batch.
<br/>
<i>finalize_data</i> A pointer to some application-specific opaque data (or NULL), which is supplied back to the application when finalize_fun is called.</p>
<p><b>Returns</b></p> <ul> <li>&gt;= 0: The identifier for this registration.</li> <li>-ENOMEM: Unable to allocate sufficient resources.</li>
</ul> <h3>__rte_experimental int rte_dispatcher_finalize_unregister (struct rte_dispatcher * dispatcher, int reg_id)</h3>
<p>Unregister a finalize callback.</p>

<p>This function may be called by any thread (including unregistered non-EAL threads), but not while the dispatcher is running on any service lcore.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.
<br/>
<i>reg_id</i> The finalize registration id returned by the original <b>rte_dispatcher_finalize_register()</b> call.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-EINVAL: The reg_id parameter was invalid.</li>
</ul> <h3>__rte_experimental void rte_dispatcher_start (struct rte_dispatcher * dispatcher)</h3>
<p>Start a dispatcher instance.</p>

<p>Enables the dispatcher service.</p>

<p>The underlying event device must have been started prior to calling <b>rte_dispatcher_start()</b>.</p>

<p>For the dispatcher to actually perform work (i.e., dispatch events), its service must have been mapped to one or more service lcores, and its service run state set to '1'. A dispatcher's service is retrieved using <b>rte_dispatcher_service_id_get()</b>.</p>

<p>Each service lcore to which the dispatcher is mapped should have at least one event port configured. Such configuration is performed by calling <b>rte_dispatcher_bind_port_to_lcore()</b>, prior to starting the dispatcher.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.</p> <h3>__rte_experimental void rte_dispatcher_stop (struct rte_dispatcher * dispatcher)</h3>
<p>Stop a running dispatcher instance.</p>

<p>Disables the dispatcher service.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.</p> <h3>__rte_experimental void rte_dispatcher_stats_get (const struct rte_dispatcher * dispatcher, struct <b>rte_dispatcher_stats</b> * stats)</h3>
<p>Retrieve statistics for a dispatcher instance.</p>

<p>This function is MT safe and may be called by any thread (including unregistered non-EAL threads).</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.
<br/>
<i>stats</i> A pointer to a structure to fill with statistics.</p> <h3>__rte_experimental void rte_dispatcher_stats_reset (struct rte_dispatcher * dispatcher)</h3>
<p>Reset statistics for a dispatcher instance.</p>

<p>This function may be called by any thread (including unregistered non-EAL threads), but may not produce the correct result if the dispatcher is running on any service lcore.</p>

<p><b>Parameters</b></p>
<p><i>dispatcher</i> The dispatcher instance.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
