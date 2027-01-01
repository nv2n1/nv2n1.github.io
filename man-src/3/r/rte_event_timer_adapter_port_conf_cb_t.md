---
title: "rte_event_timer_adapter_port_conf_cb_t(3)"
name: "rte_event_timer_adapter_port_conf_cb_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_timer_adapter_port_conf_cb_t/"
description: "rte_event_timer_adapter.h"
---

<p>rte_event_timer_adapter.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include 'rte_eventdev.h'
#include 'rte_eventdev_trace_fp.h'</code></pre><h3>Data Structures</h3><p>struct rte_event_timer_adapter_conf struct rte_event_timer_adapter_stats struct rte_event_timer_adapter_info struct rte_event_timer</p><h3>Macros</h3><pre><code>#define RTE_EVENT_TIMER_ADAPTER_F_ADJUST_RES (1ULL &lt;&lt; 0)
#define RTE_EVENT_TIMER_ADAPTER_F_SP_PUT (1ULL &lt;&lt; 1)
#define RTE_EVENT_TIMER_ADAPTER_F_PERIODIC (1ULL &lt;&lt; 2)</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_event_timer_adapter_port_conf_cb_t) (uint16_t id, uint8_t event_dev_id, uint8_t *event_port_id, void *conf_arg)</code></pre><h3>Enumerations</h3><p>enum rte_event_timer_adapter_clk_src { RTE_EVENT_TIMER_ADAPTER_CPU_CLK, RTE_EVENT_TIMER_ADAPTER_EXT_CLK0, RTE_EVENT_TIMER_ADAPTER_EXT_CLK1, RTE_EVENT_TIMER_ADAPTER_EXT_CLK2, RTE_EVENT_TIMER_ADAPTER_EXT_CLK3 } enum rte_event_timer_state { RTE_EVENT_TIMER_NOT_ARMED = 0, RTE_EVENT_TIMER_ARMED = 1, RTE_EVENT_TIMER_CANCELED = 2, RTE_EVENT_TIMER_ERROR = -1, RTE_EVENT_TIMER_ERROR_TOOEARLY = -2, RTE_EVENT_TIMER_ERROR_TOOLATE = -3 }</p><h3>Functions</h3><pre><code>struct rte_event_timer_adapter * rte_event_timer_adapter_create (const struct rte_event_timer_adapter_conf *conf)
struct rte_event_timer_adapter * rte_event_timer_adapter_create_ext (const struct rte_event_timer_adapter_conf *conf, rte_event_timer_adapter_port_conf_cb_t conf_cb, void *conf_arg)
int rte_event_timer_adapter_get_info (const struct rte_event_timer_adapter *adapter, struct rte_event_timer_adapter_info *adapter_info)
int rte_event_timer_adapter_start (const struct rte_event_timer_adapter *adapter)
int rte_event_timer_adapter_stop (const struct rte_event_timer_adapter *adapter)
struct rte_event_timer_adapter * rte_event_timer_adapter_lookup (uint16_t adapter_id)
int rte_event_timer_adapter_free (struct rte_event_timer_adapter *adapter)
int rte_event_timer_adapter_service_id_get (struct rte_event_timer_adapter *adapter, uint32_t *service_id)
int rte_event_timer_adapter_stats_get (struct rte_event_timer_adapter *adapter, struct rte_event_timer_adapter_stats *stats)
int rte_event_timer_adapter_stats_reset (struct rte_event_timer_adapter *adapter)
static uint16_t rte_event_timer_arm_burst (const struct rte_event_timer_adapter *adapter, struct rte_event_timer **evtims, uint16_t nb_evtims)
static uint16_t rte_event_timer_arm_tmo_tick_burst (const struct rte_event_timer_adapter *adapter, struct rte_event_timer **evtims, const uint64_t timeout_ticks, const uint16_t nb_evtims)
static uint16_t rte_event_timer_cancel_burst (const struct rte_event_timer_adapter *adapter, struct rte_event_timer **evtims, uint16_t nb_evtims)
__rte_experimental int rte_event_timer_remaining_ticks_get (const struct rte_event_timer_adapter *adapter, const struct rte_event_timer *evtim, uint64_t *ticks_remaining)</code></pre><h2>Detailed Description</h2>
<p>RTE Event Timer Adapter</p>

<p>An event timer adapter has the following abstract working model:</p>

<pre>                          timer_tick_ns
                              +
                 +-------+    |
                 |       |    |
         +-------+ bkt 0 +----v---+
         |       |       |        |
         |       +-------+        |
     +---+---+                +---+---+  +---+---+---+---+
     |       |                |       |  |   |   |   |   |
     | bkt n |                | bkt 1 |&lt;-&gt; t0| t1| t2| tn|
     |       |                |       |  |   |   |   |   |
     +---+---+                +---+---+  +---+---+---+---+
         |     Timer adapter      |
     +---+---+                +---+---+
     |       |                |       |
     | bkt 4 |                | bkt 2 |&lt;--- Current bucket
     |       |                |       |
     +---+---+                +---+---+
          |      +-------+       |
          |      |       |       |
          +------+ bkt 3 +-------+
                 |       |
                 +-------+
</pre>
<ul> <li>It has a virtual monotonically increasing 64-bit timer adapter clock based on <i>enum </i><b>rte_event_timer_adapter_clk_src</b><i></i><b> clock source. The clock source could be a CPU clock, or a platform dependent external clock.</b></li> <li>The application creates a timer adapter instance with given the clock source, the total number of event timers, and a resolution(expressed in ns) to traverse between the buckets.</li> <li>Each timer adapter may have 0 to n buckets based on the configured max timeout(max_tmo_ns) and resolution(timer_tick_ns). Upon starting the timer adapter, the adapter starts ticking at <i>timer_tick_ns</i> resolution.</li> <li>The application arms an event timer that will expire <i>timer_tick_ns</i> from now.</li> <li>The application can cancel an armed timer and no timer expiry event will be generated.</li> <li>If a timer expires then the library injects the timer expiry event in the designated event queue.</li> <li>The timer expiry event will be received through <i>rte_event_dequeue_burst</i>.</li> <li>The application frees the timer adapter instance.</li>
</ul>
<p>Multiple timer adapters can be created with a varying level of resolution for various expiry use cases that run in parallel.</p>

<p>Before using the timer adapter, the application has to create and configure an event device along with the event port. Based on the event device capability it might require creating an additional event port to be used by the timer adapter.</p>

<p>The application creates the event timer adapter using the <b>rte_event_timer_adapter_create()</b><b>. The event device id is passed to this function, inside this function the event device capability is checked, and if an in-built port is absent the application uses the default function to create a new producer port.</b></p>

<p>The application may also use the function <b>rte_event_timer_adapter_create_ext()</b><b> to have granular control over producer port creation in a case where the in-built port is absent.</b></p>

<p>After creating the timer adapter, the application has to start it using <b>rte_event_timer_adapter_start()</b><b>. The buckets are traversed from 0 to n; when the adapter ticks, the next bucket is visited. Each time, the list per bucket is processed, and timer expiry events are sent to the designated event queue.</b></p>

<p>The application can arm one or more event timers using the <b>rte_event_timer_arm_burst()</b><b>. The </b><i>timeout_ticks</i><b> represents the number of </b><i>timer_tick_ns</i><b> after which the timer has to expire. The timeout at which the timers expire can be grouped or be independent of each event timer instance. </b><b>rte_event_timer_arm_tmo_tick_burst()</b><b> addresses the former case and </b><b>rte_event_timer_arm_burst()</b><b> addresses the latter case.</b></p>

<p>The application can cancel the timers from expiring using the <b>rte_event_timer_cancel_burst()</b><b>.</b></p>

<p>On the secondary process, <b>rte_event_timer_adapter_lookup()</b><b> can be used to get the timer adapter pointer from its id and use it to invoke fastpath operations such as arm and cancel.</b></p>

<p>Some of the use cases of event timer adapter are Beacon Timers, Generic SW Timeout, Wireless MAC Scheduling, 3G Frame Protocols, Packet Scheduling, Protocol Retransmission Timers, Supervision Timers. All these use cases require high resolution and low time drift.</p>
<p>Definition in file <b>rte_event_timer_adapter.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_EVENT_TIMER_ADAPTER_F_ADJUST_RES (1ULL &lt;&lt; 0)</h3>
<p>The event timer adapter implementation may have constraints on the resolution (timer_tick_ns) and maximum timer expiry timeout(max_tmo_ns) based on the given timer adapter or system. If this flag is set, the implementation adjusts the resolution and maximum timeout to the best possible configuration. On successful timer adapter creation, the application can get the configured resolution and max timeout with <b>rte_event_timer_adapter_get_info()</b><b>.</b></p>

<p><b>See also</b></p>
<p>struct <b>rte_event_timer_adapter_info::min_resolution_ns</b></p>
<p>struct <b>rte_event_timer_adapter_info::max_tmo_ns</b></p> <p>Definition at line <b>134</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>#define RTE_EVENT_TIMER_ADAPTER_F_SP_PUT (1ULL &lt;&lt; 1)</h3>
<p><b>rte_event_timer_arm_burst()</b><b> API to be used in single producer mode.</b></p>

<p><b>See also</b></p>
<p>struct <b>rte_event_timer_adapter_conf::flags</b></p>
<p>Definition at line <b>146</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>#define RTE_EVENT_TIMER_ADAPTER_F_PERIODIC (1ULL &lt;&lt; 2)</h3>
<p>Flag to configure an event timer adapter in periodic mode; non-periodic mode is the default. A timer will fire once or periodically until the timer is cancelled based on the adapter mode.</p>

<p><b>See also</b></p>
<p>struct <b>rte_event_timer_adapter_conf::flags</b></p>
<p>Definition at line <b>152</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_event_timer_adapter_port_conf_cb_t) (uint16_t id, uint8_t event_dev_id, uint8_t *event_port_id, void *conf_arg)</h3>
<p>Callback function type for producer port creation.</p>
<p>Definition at line <b>205</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_event_timer_adapter_clk_src</b></h3>
<p>Timer adapter clock source</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_EVENT_TIMER_ADAPTER_CPU_CLK </i></b></dt> 
<dd>Use CPU clock as the clock source.</dd> 
<dt><b><i>RTE_EVENT_TIMER_ADAPTER_EXT_CLK0 </i></b></dt> 
<dd>Platform dependent external clock source 0.</dd> 
<dt><b><i>RTE_EVENT_TIMER_ADAPTER_EXT_CLK1 </i></b></dt> 
<dd>Platform dependent external clock source 1.</dd> 
<dt><b><i>RTE_EVENT_TIMER_ADAPTER_EXT_CLK2 </i></b></dt> 
<dd>Platform dependent external clock source 2.</dd> 
<dt><b><i>RTE_EVENT_TIMER_ADAPTER_EXT_CLK3 </i></b></dt> 
<dd>Platform dependent external clock source 3.</dd>
</dl>
<p>Definition at line <b>121</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>enum <b>rte_event_timer_state</b></h3>
<p>Event timer state.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_EVENT_TIMER_NOT_ARMED </i></b></dt> 
<dd>Event timer not armed.</dd> 
<dt><b><i>RTE_EVENT_TIMER_ARMED </i></b></dt> 
<dd>Event timer successfully armed.</dd> 
<dt><b><i>RTE_EVENT_TIMER_CANCELED </i></b></dt> 
<dd>Event timer successfully canceled.</dd> 
<dt><b><i>RTE_EVENT_TIMER_ERROR </i></b></dt> 
<dd>Generic event timer error.</dd> 
<dt><b><i>RTE_EVENT_TIMER_ERROR_TOOEARLY </i></b></dt> 
<dd>Event timer timeout tick value is too small for the adapter to handle, given its configured resolution.</dd> 
<dt><b><i>RTE_EVENT_TIMER_ERROR_TOOLATE </i></b></dt> 
<dd>Event timer timeout tick is greater than the maximum timeout.</dd>
</dl>
<p>Definition at line <b>455</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_event_timer_adapter * rte_event_timer_adapter_create (const struct <b>rte_event_timer_adapter_conf</b> * conf)</h3>
<p>Create an event timer adapter.</p>

<p>This function must be invoked first before any other function in the API.</p>

<p>When this API is used for creating adapter instance, <b>rte_event_dev_config::nb_event_ports</b><b> is automatically incremented, and the event device is reconfigured with additional event port during service initialization. This event device reconfigure logic also increments the </b><b>rte_event_dev_config::nb_single_link_event_port_queues</b><b> parameter if the adapter event port config is of type </b><b>RTE_EVENT_PORT_CFG_SINGLE_LINK</b><b>.</b></p>

<p>Application no longer needs to account for <b>rte_event_dev_config::nb_event_ports</b><b> and </b><b>rte_event_dev_config::nb_single_link_event_port_queues</b><b> parameters required for Timer adapter in event device configuration when the adapter is created with this API.</b></p>

<p><b>Parameters</b></p>
<p><i>conf</i> The event timer adapter configuration structure.</p>
<p><b>Returns</b></p>
<p>A pointer to the new allocated event timer adapter on success. NULL on error with rte_errno set appropriately. Possible rte_errno values include:</p><ul> <li>ERANGE: timer_tick_ns is not in supported range.</li> <li>ENOMEM: unable to allocate sufficient memory for adapter instances</li> <li>EINVAL: invalid event device identifier specified in config</li> <li>ENOSPC: maximum number of adapters already created</li> <li>EIO: event device reconfiguration and restart error. The adapter reconfigures the event device with an additional port by default if it is required to use a service to manage timers. If the device had been started before this call, this error code indicates an error in restart following an error in reconfiguration, i.e., a combination of the two error codes.</li>
</ul> <h3>struct rte_event_timer_adapter * rte_event_timer_adapter_create_ext (const struct <b>rte_event_timer_adapter_conf</b> * conf, <b>rte_event_timer_adapter_port_conf_cb_t</b> conf_cb, void * conf_arg)</h3>
<p>Create a timer adapter with the supplied callback.</p>

<p>This function can be used to have a more granular control over the timer adapter creation. If a built-in port is absent, then the function uses the callback provided to create and get the port id to be used as a producer port.</p>

<p><b>Parameters</b></p>
<p><i>conf</i> The timer adapter configuration structure
<br/>
<i>conf_cb</i> The port config callback function.
<br/>
<i>conf_arg</i> Opaque pointer to the argument for the callback function</p>
<p><b>Returns</b></p>
<p>A pointer to the new allocated event timer adapter on success. NULL on error with rte_errno set appropriately. Possible rte_errno values include:</p><ul> <li>ERANGE: timer_tick_ns is not in supported range.</li> <li>ENOMEM: unable to allocate sufficient memory for adapter instances</li> <li>EINVAL: invalid event device identifier specified in config</li> <li>ENOSPC: maximum number of adapters already created</li>
</ul> <h3>int rte_event_timer_adapter_get_info (const struct rte_event_timer_adapter * adapter, struct <b>rte_event_timer_adapter_info</b> * adapter_info)</h3>
<p>Retrieve the contextual information of an event timer adapter.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to the event timer adapter structure.
<br/>
<i>adapter_info</i> A pointer to a structure of type <i></i><b>rte_event_timer_adapter_info</b><i></i><b> to be filled with the contextual information of the adapter.</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver updates the contextual information of the timer adapter</li> <li>&lt;0: Error code returned by the driver info get function.</li> <li>-EINVAL: adapter identifier invalid</li>
</ul> <p><b>See also</b></p>
<p><b>RTE_EVENT_TIMER_ADAPTER_F_ADJUST_RES</b>, struct <b>rte_event_timer_adapter_info</b></p> <h3>int rte_event_timer_adapter_start (const struct rte_event_timer_adapter * adapter)</h3>
<p>Start a timer adapter.</p>

<p>The adapter start step is the last one and consists of setting the timer adapter to start accepting the timers and schedules to event queues.</p>

<p>On success, all basic functions exported by the API (timer arm, timer cancel and so on) can be invoked.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to the event timer adapter structure.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, adapter started.</li> <li>&lt;0: Error code returned by the driver start function.</li> <li>-EINVAL if adapter identifier invalid</li> <li>-ENOENT if software adapter but no service core mapped</li> <li>-ENOTSUP if software adapter and more than one service core mapped</li> <li>-EALREADY if adapter has already been started</li>
</ul> <p><b>Note</b></p>
<p>The eventdev to which the event_timer_adapter is connected needs to be started before calling <b>rte_event_timer_adapter_start()</b>.</p> <h3>int rte_event_timer_adapter_stop (const struct rte_event_timer_adapter * adapter)</h3>
<p>Stop an event timer adapter.</p>

<p>The adapter can be restarted with a call to <b>rte_event_timer_adapter_start()</b><b>.</b></p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to the event timer adapter structure.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, adapter stopped.</li> <li>&lt;0: Error code returned by the driver stop function.</li> <li>-EINVAL if adapter identifier invalid</li>
</ul> <h3>struct rte_event_timer_adapter * rte_event_timer_adapter_lookup (uint16_t adapter_id)</h3>
<p>Lookup an event timer adapter using its identifier.</p>

<p>If an event timer adapter was created in another process with the same identifier, this function will locate its state and set up access to it so that it can be used in this process.</p>

<p><b>Parameters</b></p>
<p><i>adapter_id</i> The event timer adapter identifier.</p>
<p><b>Returns</b></p>
<p>A pointer to the event timer adapter matching the identifier on success. NULL on error with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - requested entry not available to return.</dd>
</dl> <h3>int rte_event_timer_adapter_free (struct rte_event_timer_adapter * adapter)</h3>
<p>Free an event timer adapter.</p>

<p>Destroy an event timer adapter, freeing all resources.</p>

<p>Before invoking this function, the application must wait for all the armed timers to expire or cancel the outstanding armed timers.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to an event timer adapter structure.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully freed the event timer adapter resources.</li> <li>&lt;0: Failed to free the event timer adapter resources.</li> <li>-EAGAIN: adapter is busy; timers outstanding</li> <li>-EBUSY: stop hasn't been called for this adapter yet</li> <li>-EINVAL: adapter id invalid, or adapter invalid</li>
</ul> <h3>int rte_event_timer_adapter_service_id_get (struct rte_event_timer_adapter * adapter, uint32_t * service_id)</h3>
<p>Retrieve the service ID of the event timer adapter. If the adapter doesn't use an rte_service function, this function returns -ESRCH.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to an event timer adapter.
<br/>
<i>service_id</i> A pointer to a uint32_t, to be filled in with the service id.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure</li> <li>-ESRCH: the adapter does not require a service to operate</li>
</ul> <h3>int rte_event_timer_adapter_stats_get (struct rte_event_timer_adapter * adapter, struct <b>rte_event_timer_adapter_stats</b> * stats)</h3>
<p>Retrieve statistics for an event timer adapter instance.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to an event timer adapter structure.
<br/>
<i>stats</i> A pointer to a structure to fill with statistics.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully retrieved.</li> <li>&lt;0: Failure; error code returned.</li>
</ul> <h3>int rte_event_timer_adapter_stats_reset (struct rte_event_timer_adapter * adapter)</h3>
<p>Reset statistics for an event timer adapter instance.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to an event timer adapter structure.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully reset;</li> <li>&lt;0: Failure; error code returned.</li>
</ul> <h3>uint16_t rte_event_timer_arm_burst (const struct rte_event_timer_adapter * adapter, struct <b>rte_event_timer</b> ** evtims, uint16_t nb_evtims) [inline], [static]</h3>
<p>Arm a burst of event timers with separate expiration timeout tick for each event timer.</p>

<p>Before calling this function, the application allocates struct <b>rte_event_timer</b><b> objects from mempool or huge page backed application buffers of desired size. On successful allocation, application updates the </b>struct <b>rte_event_timer</b><b> attributes such as expiry event attributes, timeout ticks from now. This function submits the event timer arm requests to the event timer adapter and on expiry, the events will be injected to designated event queue. Timer expiry events will be generated once or periodically until cancellation based on the adapter mode.</b></p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to an event timer adapter structure.
<br/>
<i>evtims</i> Pointer to an array of objects of type <i></i><b>rte_event_timer</b><i></i><b> structure.</b>
<br/>
<i>nb_evtims</i> Number of event timers in the supplied array.</p>
<p><b>Returns</b></p>
<p>The number of successfully armed event timers. The return value can be less than the value of the <i>nb_evtims</i> parameter. If the return value is less than <i>nb_evtims</i>, the remaining event timers at the end of <i>evtims</i> are not consumed, and the caller has to take care of them, and rte_errno is set accordingly. Possible errno values include:</p><ul> <li>EINVAL Invalid timer adapter, expiry event queue ID is invalid, or an expiry event's sched type doesn't match the capabilities of the destination event queue.</li> <li>EAGAIN Specified timer adapter is not running</li> <li>EALREADY A timer was encountered that was already armed</li>
</ul> <p><b>See also</b></p>
<p><b>RTE_EVENT_TIMER_ADAPTER_F_PERIODIC</b></p>
<p>Definition at line <b>598</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint16_t rte_event_timer_arm_tmo_tick_burst (const struct rte_event_timer_adapter * adapter, struct <b>rte_event_timer</b> ** evtims, const uint64_t timeout_ticks, const uint16_t nb_evtims) [inline], [static]</h3>
<p>Arm a burst of event timers with same expiration timeout tick.</p>

<p>Provides the same functionality as <b>rte_event_timer_arm_burst()</b><b>, except that application can use this API when all the event timers have the same timeout expiration tick. This specialized function can provide the additional hint to the adapter implementation and optimize if possible.</b></p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to an event timer adapter structure.
<br/>
<i>evtims</i> Points to an array of objects of type <i></i><b>rte_event_timer</b><i></i><b> structure.</b>
<br/>
<i>timeout_ticks</i> The number of ticks in which the timers should expire.
<br/>
<i>nb_evtims</i> Number of event timers in the supplied array.</p>
<p><b>Returns</b></p>
<p>The number of successfully armed event timers. The return value can be less than the value of the <i>nb_evtims</i> parameter. If the return value is less than <i>nb_evtims</i>, the remaining event timers at the end of <i>evtims</i> are not consumed, and the caller has to take care of them, and rte_errno is set accordingly. Possible errno values include:</p><ul> <li>EINVAL Invalid timer adapter, expiry event queue ID is invalid, or an expiry event's sched type doesn't match the capabilities of the destination event queue.</li> <li>EAGAIN Specified event timer adapter is not running</li> <li>EALREADY A timer was encountered that was already armed</li>
</ul> <p>Definition at line <b>641</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>uint16_t rte_event_timer_cancel_burst (const struct rte_event_timer_adapter * adapter, struct <b>rte_event_timer</b> ** evtims, uint16_t nb_evtims) [inline], [static]</h3>
<p>Cancel a burst of event timers from being scheduled to the event device.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to an event timer adapter structure.
<br/>
<i>evtims</i> Points to an array of objects of type <i></i><b>rte_event_timer</b><i></i><b> structure</b>
<br/>
<i>nb_evtims</i> Number of event timer instances in the supplied array.</p>
<p><b>Returns</b></p>
<p>The number of successfully canceled event timers. The return value can be less than the value of the <i>nb_evtims</i> parameter. If the return value is less than <i>nb_evtims</i>, the remaining event timers at the end of <i>evtims</i> are not consumed, and the caller has to take care of them, and rte_errno is set accordingly. Possible errno values include:</p><ul> <li>EINVAL Invalid timer adapter identifier</li> <li>EAGAIN Specified timer adapter is not running</li> <li>EALREADY A timer was encountered that was already canceled</li>
</ul> <p>Definition at line <b>678</b> of file <b>rte_event_timer_adapter.h</b>.</p> <h3>__rte_experimental int rte_event_timer_remaining_ticks_get (const struct rte_event_timer_adapter * adapter, const struct <b>rte_event_timer</b> * evtim, uint64_t * ticks_remaining)</h3>
<p>Get the number of ticks remaining until event timer expiry.</p>

<p><b>Parameters</b></p>
<p><i>adapter</i> A pointer to an event timer adapter structure
<br/>
<i>evtim</i> A pointer to an <b>rte_event_timer</b> structure
<br/>
<i>ticks_remaining</i> Pointer to variable into which to write the number of ticks remaining until event timer expiry</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-EINVAL Invalid timer adapter identifier or the event timer is not in the armed state or ticks_remaining is NULL</li> <li>-ENOTSUP The timer adapter implementation does not support this API.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
