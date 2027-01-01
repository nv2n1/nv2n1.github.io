---
title: "RTE_EVENT_CRYPTO_ADAPTER_CAP_INTERNAL_PORT_QP_EV_BIND(3)"
name: "rte_event_crypto_adapter_cap_internal_port_qp_ev_bind"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_crypto_adapter_cap_internal_port_qp_ev_bind/"
description: "rte_eventdev.h"
---

<p>rte_eventdev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bitops.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_errno.h&gt;
#include &lt;rte_mbuf_pool_ops.h&gt;
#include &lt;rte_mempool.h&gt;
#include 'rte_eventdev_trace_fp.h'
#include &lt;rte_eventdev_core.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_event_dev_info struct rte_event_dev_config struct rte_event_queue_conf struct rte_event_port_conf struct rte_event struct rte_event_dev_xstats_name</p><h3>Macros</h3><pre><code>#define RTE_EVENT_DEV_CAP_QUEUE_QOS RTE_BIT32(0)
#define RTE_EVENT_DEV_CAP_EVENT_QOS RTE_BIT32(1)
#define RTE_EVENT_DEV_CAP_DISTRIBUTED_SCHED RTE_BIT32(2)
#define RTE_EVENT_DEV_CAP_QUEUE_ALL_TYPES RTE_BIT32(3)
#define RTE_EVENT_DEV_CAP_BURST_MODE RTE_BIT32(4)
#define RTE_EVENT_DEV_CAP_IMPLICIT_RELEASE_DISABLE RTE_BIT32(5)
#define RTE_EVENT_DEV_CAP_NONSEQ_MODE RTE_BIT32(6)
#define RTE_EVENT_DEV_CAP_RUNTIME_PORT_LINK RTE_BIT32(7)
#define RTE_EVENT_DEV_CAP_MULTIPLE_QUEUE_PORT RTE_BIT32(8)
#define RTE_EVENT_DEV_CAP_CARRY_FLOW_ID RTE_BIT32(9)
#define RTE_EVENT_DEV_CAP_MAINTENANCE_FREE RTE_BIT32(10)
#define RTE_EVENT_DEV_CAP_RUNTIME_QUEUE_ATTR RTE_BIT32(11)
#define RTE_EVENT_DEV_CAP_PROFILE_LINK RTE_BIT32(12)
#define RTE_EVENT_DEV_CAP_ATOMIC RTE_BIT32(13)
#define RTE_EVENT_DEV_CAP_ORDERED RTE_BIT32(14)
#define RTE_EVENT_DEV_CAP_PARALLEL RTE_BIT32(15)
#define RTE_EVENT_DEV_CAP_INDEPENDENT_ENQ RTE_BIT32(16)
#define RTE_EVENT_DEV_CAP_EVENT_PRESCHEDULE RTE_BIT32(17)
#define RTE_EVENT_DEV_CAP_EVENT_PRESCHEDULE_ADAPTIVE RTE_BIT32(18)
#define RTE_EVENT_DEV_CAP_PER_PORT_PRESCHEDULE RTE_BIT32(19)
#define RTE_EVENT_DEV_CAP_PRESCHEDULE_EXPLICIT RTE_BIT32(20)
#define RTE_EVENT_DEV_PRIORITY_HIGHEST 0
#define RTE_EVENT_DEV_PRIORITY_NORMAL 128
#define RTE_EVENT_DEV_PRIORITY_LOWEST 255
#define RTE_EVENT_QUEUE_WEIGHT_HIGHEST 255
#define RTE_EVENT_QUEUE_WEIGHT_LOWEST 0
#define RTE_EVENT_QUEUE_AFFINITY_HIGHEST 255
#define RTE_EVENT_QUEUE_AFFINITY_LOWEST 0
#define RTE_EVENT_DEV_ATTR_PORT_COUNT 0
#define RTE_EVENT_DEV_ATTR_QUEUE_COUNT 1
#define RTE_EVENT_DEV_ATTR_STARTED 2
#define RTE_EVENT_DEV_CFG_PER_DEQUEUE_TIMEOUT RTE_BIT32(0)
#define RTE_EVENT_QUEUE_CFG_ALL_TYPES RTE_BIT32(0)
#define RTE_EVENT_QUEUE_CFG_SINGLE_LINK RTE_BIT32(1)
#define RTE_EVENT_QUEUE_ATTR_PRIORITY 0
#define RTE_EVENT_QUEUE_ATTR_NB_ATOMIC_FLOWS 1
#define RTE_EVENT_QUEUE_ATTR_NB_ATOMIC_ORDER_SEQUENCES 2
#define RTE_EVENT_QUEUE_ATTR_EVENT_QUEUE_CFG 3
#define RTE_EVENT_QUEUE_ATTR_SCHEDULE_TYPE 4
#define RTE_EVENT_QUEUE_ATTR_WEIGHT 5
#define RTE_EVENT_QUEUE_ATTR_AFFINITY 6
#define RTE_EVENT_PORT_CFG_DISABLE_IMPL_REL RTE_BIT32(0)
#define RTE_EVENT_PORT_CFG_SINGLE_LINK RTE_BIT32(1)
#define RTE_EVENT_PORT_CFG_HINT_PRODUCER RTE_BIT32(2)
#define RTE_EVENT_PORT_CFG_HINT_CONSUMER RTE_BIT32(3)
#define RTE_EVENT_PORT_CFG_HINT_WORKER RTE_BIT32(4)
#define RTE_EVENT_PORT_CFG_INDEPENDENT_ENQ RTE_BIT32(5)
#define RTE_EVENT_PORT_ATTR_ENQ_DEPTH 0
#define RTE_EVENT_PORT_ATTR_DEQ_DEPTH 1
#define RTE_EVENT_PORT_ATTR_NEW_EVENT_THRESHOLD 2
#define RTE_EVENT_PORT_ATTR_IMPLICIT_RELEASE_DISABLE 3
#define RTE_EVENT_PORT_ATTR_INDEPENDENT_ENQ 4
#define RTE_SCHED_TYPE_ORDERED 0
#define RTE_SCHED_TYPE_ATOMIC 1
#define RTE_SCHED_TYPE_PARALLEL 2
#define RTE_EVENT_TYPE_ETHDEV 0x0
#define RTE_EVENT_TYPE_CRYPTODEV 0x1
#define RTE_EVENT_TYPE_TIMER 0x2
#define RTE_EVENT_TYPE_CPU 0x3
#define RTE_EVENT_TYPE_ETH_RX_ADAPTER 0x4
#define RTE_EVENT_TYPE_DMADEV 0x5
#define RTE_EVENT_TYPE_VECTOR 0x8
#define RTE_EVENT_TYPE_ETHDEV_VECTOR (RTE_EVENT_TYPE_VECTOR | RTE_EVENT_TYPE_ETHDEV)
#define RTE_EVENT_TYPE_CPU_VECTOR (RTE_EVENT_TYPE_VECTOR | RTE_EVENT_TYPE_CPU)
#define RTE_EVENT_TYPE_ETH_RX_ADAPTER_VECTOR (RTE_EVENT_TYPE_VECTOR | RTE_EVENT_TYPE_ETH_RX_ADAPTER)
#define RTE_EVENT_TYPE_CRYPTODEV_VECTOR (RTE_EVENT_TYPE_VECTOR | RTE_EVENT_TYPE_CRYPTODEV)
#define RTE_EVENT_TYPE_MAX 0x10
#define RTE_EVENT_OP_NEW 0
#define RTE_EVENT_OP_FORWARD 1
#define RTE_EVENT_OP_RELEASE 2
#define RTE_EVENT_ETH_RX_ADAPTER_CAP_INTERNAL_PORT 0x1
#define RTE_EVENT_ETH_RX_ADAPTER_CAP_MULTI_EVENTQ 0x2
#define RTE_EVENT_ETH_RX_ADAPTER_CAP_OVERRIDE_FLOW_ID 0x4
#define RTE_EVENT_ETH_RX_ADAPTER_CAP_EVENT_VECTOR 0x8
#define RTE_EVENT_TIMER_ADAPTER_CAP_INTERNAL_PORT RTE_BIT32(0)
#define RTE_EVENT_TIMER_ADAPTER_CAP_PERIODIC RTE_BIT32(1)
#define RTE_EVENT_CRYPTO_ADAPTER_CAP_INTERNAL_PORT_OP_NEW 0x1
#define RTE_EVENT_CRYPTO_ADAPTER_CAP_INTERNAL_PORT_OP_FWD 0x2
#define RTE_EVENT_CRYPTO_ADAPTER_CAP_INTERNAL_PORT_QP_EV_BIND 0x4
#define RTE_EVENT_CRYPTO_ADAPTER_CAP_SESSION_PRIVATE_DATA 0x8
#define RTE_EVENT_CRYPTO_ADAPTER_CAP_EVENT_VECTOR 0x10
#define RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_OP_NEW 0x1
#define RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_OP_FWD 0x2
#define RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_VCHAN_EV_BIND 0x4
#define RTE_EVENT_ETH_TX_ADAPTER_CAP_INTERNAL_PORT 0x1
#define RTE_EVENT_ETH_TX_ADAPTER_CAP_EVENT_VECTOR 0x2
#define RTE_EVENT_VECTOR_ADAPTER_CAP_INTERNAL_PORT 0x1
#define RTE_EVENT_DEV_XSTATS_NAME_SIZE 64
#define RTE_EVENT_DEV_MAINT_OP_FLUSH (1 &lt;&lt; 0)</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_eventdev_port_flush_t) (uint8_t dev_id, struct rte_event event, void *arg)
typedef void(* rte_eventdev_stop_flush_t) (uint8_t dev_id, struct rte_event event, void *arg)</code></pre><h3>Enumerations</h3><p>enum rte_event_dev_preschedule_type { RTE_EVENT_PRESCHEDULE_NONE, RTE_EVENT_PRESCHEDULE, RTE_EVENT_PRESCHEDULE_ADAPTIVE } enum rte_event_dev_xstats_mode</p><h3>Functions</h3><pre><code>uint8_t rte_event_dev_count (void)
int rte_event_dev_get_dev_id (const char *name)
int rte_event_dev_socket_id (uint8_t dev_id)
int rte_event_dev_info_get (uint8_t dev_id, struct rte_event_dev_info *dev_info)
int rte_event_dev_attr_get (uint8_t dev_id, uint32_t attr_id, uint32_t *attr_value)
int rte_event_dev_configure (uint8_t dev_id, const struct rte_event_dev_config *dev_conf)
int rte_event_queue_default_conf_get (uint8_t dev_id, uint8_t queue_id, struct rte_event_queue_conf *queue_conf)
int rte_event_queue_setup (uint8_t dev_id, uint8_t queue_id, const struct rte_event_queue_conf *queue_conf)
int rte_event_queue_attr_get (uint8_t dev_id, uint8_t queue_id, uint32_t attr_id, uint32_t *attr_value)
int rte_event_queue_attr_set (uint8_t dev_id, uint8_t queue_id, uint32_t attr_id, uint64_t attr_value)
int rte_event_port_default_conf_get (uint8_t dev_id, uint8_t port_id, struct rte_event_port_conf *port_conf)
int rte_event_port_setup (uint8_t dev_id, uint8_t port_id, const struct rte_event_port_conf *port_conf)
void rte_event_port_quiesce (uint8_t dev_id, uint8_t port_id, rte_eventdev_port_flush_t release_cb, void *args)
int rte_event_port_attr_get (uint8_t dev_id, uint8_t port_id, uint32_t attr_id, uint32_t *attr_value)
int rte_event_dev_start (uint8_t dev_id)
void rte_event_dev_stop (uint8_t dev_id)
int rte_event_dev_stop_flush_callback_register (uint8_t dev_id, rte_eventdev_stop_flush_t callback, void *userdata)
int rte_event_dev_close (uint8_t dev_id)
struct __rte_aligned (16) rte_event_vector
int rte_event_eth_rx_adapter_caps_get (uint8_t dev_id, uint16_t eth_port_id, uint32_t *caps)
int rte_event_timer_adapter_caps_get (uint8_t dev_id, uint32_t *caps)
int rte_event_crypto_adapter_caps_get (uint8_t dev_id, uint8_t cdev_id, uint32_t *caps)
__rte_experimental int rte_event_dma_adapter_caps_get (uint8_t dev_id, uint8_t dmadev_id, uint32_t *caps)
int rte_event_eth_tx_adapter_caps_get (uint8_t dev_id, uint16_t eth_port_id, uint32_t *caps)
int rte_event_dequeue_timeout_ticks (uint8_t dev_id, uint64_t ns, uint64_t *timeout_ticks)
int rte_event_port_link (uint8_t dev_id, uint8_t port_id, const uint8_t queues[], const uint8_t priorities[], uint16_t nb_links)
int rte_event_port_unlink (uint8_t dev_id, uint8_t port_id, uint8_t queues[], uint16_t nb_unlinks)
__rte_experimental int rte_event_port_profile_links_set (uint8_t dev_id, uint8_t port_id, const uint8_t queues[], const uint8_t priorities[], uint16_t nb_links, uint8_t profile_id)
__rte_experimental int rte_event_port_profile_unlink (uint8_t dev_id, uint8_t port_id, uint8_t queues[], uint16_t nb_unlinks, uint8_t profile_id)
int rte_event_port_unlinks_in_progress (uint8_t dev_id, uint8_t port_id)
int rte_event_port_links_get (uint8_t dev_id, uint8_t port_id, uint8_t queues[], uint8_t priorities[])
__rte_experimental int rte_event_port_profile_links_get (uint8_t dev_id, uint8_t port_id, uint8_t queues[], uint8_t priorities[], uint8_t profile_id)
int rte_event_dev_service_id_get (uint8_t dev_id, uint32_t *service_id)
int rte_event_dev_dump (uint8_t dev_id, FILE *f)
int rte_event_dev_xstats_names_get (uint8_t dev_id, enum rte_event_dev_xstats_mode mode, uint8_t queue_port_id, struct rte_event_dev_xstats_name *xstats_names, uint64_t *ids, unsigned int size)
int rte_event_dev_xstats_get (uint8_t dev_id, enum rte_event_dev_xstats_mode mode, uint8_t queue_port_id, const uint64_t ids[], uint64_t values[], unsigned int n)
uint64_t rte_event_dev_xstats_by_name_get (uint8_t dev_id, const char *name, uint64_t *id)
int rte_event_dev_xstats_reset (uint8_t dev_id, enum rte_event_dev_xstats_mode mode, int16_t queue_port_id, const uint64_t ids[], uint32_t nb_ids)
int rte_event_dev_selftest (uint8_t dev_id)
struct rte_mempool * rte_event_vector_pool_create (const char *name, unsigned int n, unsigned int cache_size, uint16_t nb_elem, int socket_id)
static uint16_t rte_event_enqueue_burst (uint8_t dev_id, uint8_t port_id, const struct rte_event ev[], uint16_t nb_events)
static uint16_t rte_event_enqueue_new_burst (uint8_t dev_id, uint8_t port_id, const struct rte_event ev[], uint16_t nb_events)
static uint16_t rte_event_enqueue_forward_burst (uint8_t dev_id, uint8_t port_id, const struct rte_event ev[], uint16_t nb_events)
static uint16_t rte_event_dequeue_burst (uint8_t dev_id, uint8_t port_id, struct rte_event ev[], uint16_t nb_events, uint64_t timeout_ticks)
static int rte_event_maintain (uint8_t dev_id, uint8_t port_id, int op)
static uint8_t rte_event_port_profile_switch (uint8_t dev_id, uint8_t port_id, uint8_t profile_id)
static __rte_experimental int rte_event_port_preschedule_modify (uint8_t dev_id, uint8_t port_id, enum rte_event_dev_preschedule_type type)
static __rte_experimental void rte_event_port_preschedule (uint8_t dev_id, uint8_t port_id, enum rte_event_dev_preschedule_type type)</code></pre> <h2>RTE Event Device API</h2>
<p>In a traditional DPDK application model, the application polls Ethdev port RX queues to look for work, and processing is done in a run-to-completion manner, after which the packets are transmitted on a Ethdev TX queue. Load is distributed by statically assigning ports and queues to lcores, and NIC receive-side scaling (RSS), or similar, is employed to distribute network flows (and thus work) on the same port across multiple RX queues.</p>

<p>In contrast, in an event-driven model, as supported by this &quot;eventdev&quot; library, incoming packets (or other input events) are fed into an event device, which schedules those packets across the available lcores, in accordance with its configuration. This event-driven programming model offers applications automatic multicore scaling, dynamic load balancing, pipelining, packet order maintenance, synchronization, and prioritization/quality of service.</p>

<p>The Event Device API is composed of two parts:</p>

<ul> <li>The application-oriented Event API that includes functions to setup an event device (configure it, setup its queues, ports and start it), to establish the links between queues and ports to receive events, and so on.</li> <li>The driver-oriented Event API that exports a function allowing an event poll Mode Driver (PMD) to register itself as an event device driver.</li>
</ul> <h3>Application-oriented Event API</h3>
<p>Event device components:</p>

<pre>                +-----------------+
                | +-------------+ |
   +-------+    | |    flow 0   | |
   |Packet |    | +-------------+ |
   |event  |    | +-------------+ |
   |       |    | |    flow 1   | |port_link(port0, queue0)
   +-------+    | +-------------+ |     |     +--------+
   +-------+    | +-------------+ o-----v-----o        |dequeue +------+
   |Crypto |    | |    flow n   | |           | event  +-------&gt;|Core 0|
   |work   |    | +-------------+ o----+      | port 0 |        |      |
   |done ev|    |  event queue 0  |    |      +--------+        +------+
   +-------+    +-----------------+    |
   +-------+                           |
   |Timer  |    +-----------------+    |      +--------+
   |expiry |    | +-------------+ |    +------o        |dequeue +------+
   |event  |    | |    flow 0   | o-----------o event  +-------&gt;|Core 1|
   +-------+    | +-------------+ |      +----o port 1 |        |      |
  Event enqueue | +-------------+ |      |    +--------+        +------+
o-------------&gt; | |    flow 1   | |      |
   enqueue(     | +-------------+ |      |
   queue_id,    |                 |      |    +--------+        +------+
   flow_id,     | +-------------+ |      |    |        |dequeue |Core 2|
   sched_type,  | |    flow n   | o-----------o event  +-------&gt;|      |
   event_type,  | +-------------+ |      |    | port 2 |        +------+
   subev_type,  |  event queue 1  |      |    +--------+
   event)       +-----------------+      |    +--------+
                                         |    |        |dequeue +------+
   +-------+    +-----------------+      |    | event  +-------&gt;|Core n|
   |Core   |    | +-------------+ o-----------o port n |        |      |
   |(SW)   |    | |    flow 0   | |      |    +--------+        +--+---+
   |event  |    | +-------------+ |      |                         |
   +-------+    | +-------------+ |      |                         |
       ^        | |    flow 1   | |      |                         |
       |        | +-------------+ o------+                         |
       |        | +-------------+ |                                |
       |        | |    flow n   | |                                |
       |        | +-------------+ |                                |
       |        |  event queue n  |                                |
       |        +-----------------+                                |
       |                                                           |
       +-----------------------------------------------------------+
</pre>
<p><b>Event device</b>: A hardware or software-based event scheduler.</p>

<p><b>Event</b>: Represents an item of work and is the smallest unit of scheduling. An event carries metadata, such as queue ID, scheduling type, and event priority, and data such as one or more packets or other kinds of buffers. Some examples of events are:</p>
<ul> <li>a software-generated item of work originating from a lcore, perhaps carrying a packet to be processed.</li> <li>a crypto work completion notification.</li> <li>a timer expiry notification.</li>
</ul>
<p><b>Event queue</b>: A queue containing events that are to be scheduled by the event device. An event queue contains events of different flows associated with scheduling types, such as atomic, ordered, or parallel. Each event given to an event device must have a valid event queue id field in the metadata, to specify on which event queue in the device the event must be placed, for later scheduling.</p>

<p><b>Event port</b>: An application's interface into the event dev for enqueue and dequeue operations. Each event port can be linked with one or more event queues for dequeue operations. Enqueue and dequeue from a port is not thread-safe, and the expected use-case is that each port is polled by only a single lcore. [If this is not the case, a suitable synchronization mechanism should be used to prevent simultaneous access from multiple lcores.] To schedule events to an lcore, the event device will schedule them to the event port(s) being polled by that lcore.</p>

<p><i>NOTE</i>: By default, all the functions of the Event Device API exported by a PMD are non-thread-safe functions, which must not be invoked on the same object in parallel on different logical cores. For instance, the dequeue function of a PMD cannot be invoked in parallel on two logical cores to operate on same event port. Of course, this function can be invoked in parallel by different logical cores on different ports. It is the responsibility of the upper level application to enforce this rule.</p>

<p>In all functions of the Event API, the Event device is designated by an integer &gt;= 0 named the device identifier <i>dev_id</i></p>

<p>The functions exported by the application Event API to setup a device must be invoked in the following order:</p>
<ul> <li><b>rte_event_dev_configure()</b></li> <li><b>rte_event_queue_setup()</b></li> <li><b>rte_event_port_setup()</b></li> <li><b>rte_event_port_link()</b></li> <li><b>rte_event_dev_start()</b></li>
</ul>
<p>Then, the application can invoke, in any order, the functions exported by the Event API to dequeue events, enqueue events, and link and unlink event queue(s) to event ports.</p>

<p>Before configuring a device, an application should call <b>rte_event_dev_info_get()</b> to determine the capabilities of the event device, and any queue or port limits of that device. The parameters set in the various device configuration structures may need to be adjusted based on the max values provided in the device information structure returned from the <b>rte_event_dev_info_get()</b> API. An application may use <b>rte_event_queue_default_conf_get()</b> or <b>rte_event_port_default_conf_get()</b> to get the default configuration to set up an event queue or event port by overriding few default values.</p>

<p>If the application wants to change the configuration (i.e. call <b>rte_event_dev_configure()</b>, <b>rte_event_queue_setup()</b>, or <b>rte_event_port_setup()</b>), it must call <b>rte_event_dev_stop()</b> first to stop the device and then do the reconfiguration before calling <b>rte_event_dev_start()</b> again. The schedule, enqueue and dequeue functions should not be invoked when the device is stopped.</p>

<p>Finally, an application can close an Event device by invoking the <b>rte_event_dev_close()</b> function. Once closed, a device cannot be reconfigured or restarted.</p> <h3>Driver-Oriented Event API</h3>
<p>At the Event driver level, Event devices are represented by a generic data structure of type <i>rte_event_dev</i>.</p>

<p>Event devices are dynamically registered during the PCI/SoC device probing phase performed at EAL initialization time. When an Event device is being probed, an <i>rte_event_dev</i> structure is allocated for it and the event_dev_init() function supplied by the Event driver is invoked to properly initialize the device.</p>

<p>The role of the device init function is to reset the device hardware or to initialize the software event driver implementation.</p>

<p>If the device init operation is successful, the device is assigned a device id (dev_id) for application use. Otherwise, the <i>rte_event_dev</i> structure is freed.</p>

<p>Each function of the application Event API invokes a specific function of the PMD that controls the target device designated by its device identifier.</p>

<p>For this purpose, all device-specific functions of an Event driver are supplied through a set of pointers contained in a generic structure of type <i>event_dev_ops</i>. The address of the <i>event_dev_ops</i> structure is stored in the <i>rte_event_dev</i> structure by the device init function of the Event driver, which is invoked during the PCI/SoC device probing phase, as explained earlier.</p>

<p>In other words, each function of the Event API simply retrieves the <i>rte_event_dev</i> structure associated with the device identifier and performs an indirect invocation of the corresponding driver function supplied in the <i>event_dev_ops</i> structure of the <i>rte_event_dev</i> structure.</p>

<p>For performance reasons, the addresses of the fast-path functions of the event driver are not contained in the <i>event_dev_ops</i> structure. Instead, they are directly stored at the beginning of the <i>rte_event_dev</i> structure to avoid an extra indirect memory access during their invocation.</p> <h3>Event Enqueue, Dequeue and Scheduling</h3>
<p>RTE event device drivers do not use interrupts for enqueue or dequeue operation. Instead, Event drivers export Poll-Mode enqueue and dequeue functions to applications.</p>

<p>The events are injected to event device through <i>enqueue</i> operation by event producers in the system. The typical event producers are ethdev subsystem for generating packet events, CPU(SW) for generating events based on different stages of application processing, cryptodev for generating crypto work completion notification etc</p>

<p>The <i>dequeue</i> operation gets one or more events from the event ports. The application processes the events and sends them to a downstream event queue through <b>rte_event_enqueue_burst()</b>, if it is an intermediate stage of event processing. On the final stage of processing, the application may use the Tx adapter API for maintaining the event ingress order while sending the packet/event on the wire via NIC Tx.</p>

<p>The point at which events are scheduled to ports depends on the device. For hardware devices, scheduling occurs asynchronously without any software intervention. Software schedulers can either be distributed (each worker thread schedules events to its own port) or centralized (a dedicated thread schedules to all ports). Distributed software schedulers perform the scheduling inside the enqueue or dequeue functions, whereas centralized software schedulers need a dedicated service core for scheduling. The absence of the RTE_EVENT_DEV_CAP_DISTRIBUTED_SCHED capability flag indicates that the device is centralized and thus needs a dedicated scheduling thread (generally an RTE service that should be mapped to one or more service cores) that repeatedly calls the software specific scheduling function.</p>

<p>An event driven worker thread has following typical workflow on fastpath:</p>

<pre>while (1) {
   rte_event_dequeue_burst(...);
   (event processing)
   rte_event_enqueue_burst(...);
}
</pre>
<p>Definition in file <b>rte_eventdev.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_EVENT_DEV_CAP_QUEUE_QOS <b>RTE_BIT32</b>(0)</h3>
<p>Event scheduling prioritization is based on the priority and weight associated with each event queue.</p>

<p>Events from a queue with highest priority are scheduled first. If the queues are of same priority, weight of the queues are considered to select a queue in a weighted round robin fashion. Subsequent dequeue calls from an event port could see events from the same event queue, if the queue is configured with an affinity count. Affinity count is the number of subsequent dequeue calls, in which an event port should use the same event queue if the queue is non-empty</p>

<p>NOTE: A device may use both queue prioritization and event prioritization (<b>RTE_EVENT_DEV_CAP_EVENT_QOS</b> capability) when making packet scheduling decisions.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_setup()</b></p>
<p><b>rte_event_queue_attr_set()</b></p> <p>Definition at line <b>253</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_EVENT_QOS <b>RTE_BIT32</b>(1)</h3>
<p>Event scheduling prioritization is based on the priority associated with each event.</p>

<p>Priority of each event is supplied in <i></i><b>rte_event</b><i></i><b> structure on each enqueue operation. If this capability is not set, the priority field of the event structure is ignored for each event.</b></p>

<p>NOTE: A device may use both queue prioritization (<b>RTE_EVENT_DEV_CAP_QUEUE_QOS</b> capability) and event prioritization when making packet scheduling decisions.</p>

<p><b>See also</b></p>
<p><b>rte_event_enqueue_burst()</b></p>
<p>Definition at line <b>271</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_DISTRIBUTED_SCHED <b>RTE_BIT32</b>(2)</h3>
<p>Event device operates in distributed scheduling mode.</p>

<p>In distributed scheduling mode, event scheduling happens in HW or <b>rte_event_dequeue_burst()</b> / <b>rte_event_enqueue_burst()</b> or the combination of these two. If the flag is not set then eventdev is centralized and thus needs a dedicated service core that acts as a scheduling thread.</p>

<p><b>See also</b></p>
<p><b>rte_event_dev_service_id_get()</b></p>
<p>Definition at line <b>285</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_QUEUE_ALL_TYPES <b>RTE_BIT32</b>(3)</h3>
<p>Event device is capable of accepting enqueued events, of any type advertised as supported by the device, to all destination queues.</p>

<p>When this capability is set, and <b>RTE_EVENT_QUEUE_CFG_ALL_TYPES</b> flag is set in <b>event_queue_cfg</b>, the &quot;schedule_type&quot; field of the <b>rte_event_queue_conf</b> structure is ignored when a queue is being configured. Instead the &quot;sched_type&quot; field of each event enqueued is used to select the scheduling to be performed on that event.</p>

<p>If this capability is not set, or the configuration flag is not set, the queue only supports events of the <i>RTE_SCHED_TYPE_</i> type specified in the <b>rte_event_queue_conf</b> structure at time of configuration. The behaviour when events of other scheduling types are sent to the queue is undefined.</p>

<p><b>See also</b></p>
<p><b>RTE_EVENT_QUEUE_CFG_ALL_TYPES</b></p>
<p><b>RTE_SCHED_TYPE_ATOMIC</b></p>

<p><b>RTE_SCHED_TYPE_ORDERED</b></p>

<p><b>RTE_SCHED_TYPE_PARALLEL</b></p>

<p><b>rte_event_queue_conf.event_queue_cfg</b></p>

<p><b>rte_event_queue_conf.schedule_type</b></p>

<p><b>rte_event_enqueue_burst()</b></p> <p>Definition at line <b>295</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_BURST_MODE <b>RTE_BIT32</b>(4)</h3>
<p>Event device is capable of operating in burst mode for enqueue(forward, release) and dequeue operation.</p>

<p>If this capability is not set, application can still use the <b>rte_event_dequeue_burst()</b> and <b>rte_event_enqueue_burst()</b> but PMD accepts or returns only one event at a time.</p>

<p><b>See also</b></p>
<p><b>rte_event_dequeue_burst()</b></p>
<p><b>rte_event_enqueue_burst()</b></p> <p>Definition at line <b>319</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_IMPLICIT_RELEASE_DISABLE <b>RTE_BIT32</b>(5)</h3>
<p>Event device ports support disabling the implicit release feature, in which the port will release all unreleased events in its dequeue operation.</p>

<p>If this capability is set and the port is configured with implicit release disabled, the application is responsible for explicitly releasing events using either the <b>RTE_EVENT_OP_FORWARD</b> or the <b>RTE_EVENT_OP_RELEASE</b> event enqueue operations.</p>

<p><b>See also</b></p>
<p><b>rte_event_dequeue_burst()</b></p>
<p><b>rte_event_enqueue_burst()</b></p> <p>Definition at line <b>330</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_NONSEQ_MODE <b>RTE_BIT32</b>(6)</h3>
<p>Event device is capable of operating in non-sequential mode.</p>

<p>The path of the event is not necessary to be sequential. Application can change the path of event at runtime and events may be sent to queues in any order.</p>

<p>If the flag is not set, then event each event will follow a path from queue 0 to queue 1 to queue 2 etc. The eventdev will return an error when the application enqueues an event for a qid which is not the next in the sequence.</p>
<p>Definition at line <b>343</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_RUNTIME_PORT_LINK <b>RTE_BIT32</b>(7)</h3>
<p>Event device is capable of reconfiguring the queue/port link at runtime.</p>

<p>If the flag is not set, the eventdev queue/port link is only can be configured during initialization, or by stopping the device and then later restarting it after reconfiguration.</p>

<p><b>See also</b></p>
<p><b>rte_event_port_link()</b></p>
<p><b>rte_event_port_unlink()</b></p> <p>Definition at line <b>355</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_MULTIPLE_QUEUE_PORT <b>RTE_BIT32</b>(8)</h3>
<p>Event device is capable of setting up links between multiple queues and a single port.</p>

<p>If the flag is not set, each port may only be linked to a single queue, and so can only receive events from that queue. However, each queue may be linked to multiple ports.</p>

<p><b>See also</b></p>
<p><b>rte_event_port_link()</b></p>
<p>Definition at line <b>366</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_CARRY_FLOW_ID <b>RTE_BIT32</b>(9)</h3>
<p>Event device preserves the flow ID from the enqueued event to the dequeued event.</p>

<p>If this flag is not set, the content of the flow-id field in dequeued events is implementation dependent.</p>

<p><b>See also</b></p>
<p><b>rte_event_dequeue_burst()</b></p>
<p>Definition at line <b>376</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_MAINTENANCE_FREE <b>RTE_BIT32</b>(10)</h3>
<p>Event device <i>does not</i> require calls to <b>rte_event_maintain()</b>.</p>

<p>An event device that does not set this flag requires calls to <b>rte_event_maintain()</b> during periods when neither <b>rte_event_dequeue_burst()</b> nor <b>rte_event_enqueue_burst()</b> are called on a port. This will allow the event device to perform internal processing, such as flushing buffered events, return credits to a global pool, or process signaling related to load balancing.</p>

<p><b>See also</b></p>
<p><b>rte_event_maintain()</b></p>
<p>Definition at line <b>385</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_RUNTIME_QUEUE_ATTR <b>RTE_BIT32</b>(11)</h3>
<p>Event device is capable of changing the queue attributes at runtime i.e after <b>rte_event_queue_setup()</b> or <b>rte_event_dev_start()</b> call sequence.</p>

<p>If this flag is not set, event queue attributes can only be configured during <b>rte_event_queue_setup()</b>.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_setup()</b></p>
<p>Definition at line <b>398</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_PROFILE_LINK <b>RTE_BIT32</b>(12)</h3>
<p>Event device is capable of supporting multiple link profiles per event port.</p>

<p>When set, the value of <b>rte_event_dev_info::max_profiles_per_port</b><b> is greater than one, and multiple profiles may be configured and then switched at runtime. If not set, only a single profile may be configured, which may itself be runtime adjustable (if </b><b>RTE_EVENT_DEV_CAP_RUNTIME_PORT_LINK</b><b> is set).</b></p>

<p><b>See also</b></p>
<p><b>rte_event_port_profile_links_set()</b></p>
<p><b>rte_event_port_profile_links_get()</b></p>

<p><b>rte_event_port_profile_switch()</b></p>

<p><b>RTE_EVENT_DEV_CAP_RUNTIME_PORT_LINK</b></p> <p>Definition at line <b>408</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_ATOMIC <b>RTE_BIT32</b>(13)</h3>
<p>Event device is capable of atomic scheduling. When this flag is set, the application can configure queues with scheduling type atomic on this event device.</p>

<p><b>See also</b></p>
<p><b>RTE_SCHED_TYPE_ATOMIC</b></p>
<p>Definition at line <b>422</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_ORDERED <b>RTE_BIT32</b>(14)</h3>
<p>Event device is capable of ordered scheduling. When this flag is set, the application can configure queues with scheduling type ordered on this event device.</p>

<p><b>See also</b></p>
<p><b>RTE_SCHED_TYPE_ORDERED</b></p>
<p>Definition at line <b>430</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_PARALLEL <b>RTE_BIT32</b>(15)</h3>
<p>Event device is capable of parallel scheduling. When this flag is set, the application can configure queues with scheduling type parallel on this event device.</p>

<p><b>See also</b></p>
<p><b>RTE_SCHED_TYPE_PARALLEL</b></p>
<p>Definition at line <b>438</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_INDEPENDENT_ENQ <b>RTE_BIT32</b>(16)</h3>
<p>Event device is capable of independent enqueue. A new capability, RTE_EVENT_DEV_CAP_INDEPENDENT_ENQ, will indicate that Eventdev supports the enqueue in any order or specifically in a different order than the dequeue. Eventdev PMD can either dequeue events in the changed order in which they are enqueued or restore the original order before sending them to the underlying hardware device. A flag is provided during the port configuration to inform Eventdev PMD that the application intends to use an independent enqueue order on a particular port. Note that this capability only matters for eventdevs supporting burst mode.</p>

<p>When an implicit release is enabled on a port, Eventdev PMD will also handle the insertion of RELEASE events in place of dropped events. The independent enqueue feature only applies to FORWARD and RELEASE events. New events (op=RTE_EVENT_OP_NEW) will be dequeued in the order the application enqueues them and do not maintain any order relative to FORWARD/RELEASE events. FORWARD vs NEW relaxed ordering only applies to ports that have enabled independent enqueue feature.</p>
<p>Definition at line <b>446</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_EVENT_PRESCHEDULE <b>RTE_BIT32</b>(17)</h3>
<p>Event device supports event pre-scheduling.</p>

<p>When this capability is available, the application can enable event pre-scheduling on the event device to pre-schedule events to a event port when <b>rte_event_dequeue_burst()</b><b> is issued. The pre-schedule process starts with the </b><b>rte_event_dequeue_burst()</b><b> call and the pre-scheduled events are returned on the next </b><b>rte_event_dequeue_burst()</b><b> call.</b></p>

<p><b>See also</b></p>
<p><b>rte_event_dev_configure()</b></p>
<p>Definition at line <b>465</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_EVENT_PRESCHEDULE_ADAPTIVE <b>RTE_BIT32</b>(18)</h3>
<p>Event device supports adaptive event pre-scheduling.</p>

<p>When this capability is available, the application can enable adaptive pre-scheduling on the event device where the events are pre-scheduled when there are no forward progress constraints with the currently held flow contexts. The pre-schedule process starts with the <b>rte_event_dequeue_burst()</b><b> call and the pre-scheduled events are returned on the next </b><b>rte_event_dequeue_burst()</b><b> call.</b></p>

<p><b>See also</b></p>
<p><b>rte_event_dev_configure()</b></p>
<p>Definition at line <b>477</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_PER_PORT_PRESCHEDULE <b>RTE_BIT32</b>(19)</h3>
<p>Event device supports event pre-scheduling per event port.</p>

<p>When this flag is set, the event device allows controlling the event pre-scheduling at a event port granularity.</p>

<p><b>See also</b></p>
<p><b>rte_event_dev_configure()</b></p>
<p><b>rte_event_port_preschedule_modify()</b></p> <p>Definition at line <b>489</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CAP_PRESCHEDULE_EXPLICIT <b>RTE_BIT32</b>(20)</h3>
<p>Event device supports explicit pre-scheduling.</p>

<p>When this flag is set, the application can issue pre-schedule request on a event port.</p>

<p><b>See also</b></p>
<p><b>rte_event_port_preschedule()</b></p>
<p>Definition at line <b>499</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_PRIORITY_HIGHEST 0</h3>
<p>Highest priority level for events and queues.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_setup()</b></p>
<p><b>rte_event_enqueue_burst()</b></p>

<p><b>rte_event_port_link()</b></p> <p>Definition at line <b>509</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_PRIORITY_NORMAL 128</h3>
<p>Normal priority level for events and queues.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_setup()</b></p>
<p><b>rte_event_enqueue_burst()</b></p>

<p><b>rte_event_port_link()</b></p> <p>Definition at line <b>516</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_PRIORITY_LOWEST 255</h3>
<p>Lowest priority level for events and queues.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_setup()</b></p>
<p><b>rte_event_enqueue_burst()</b></p>

<p><b>rte_event_port_link()</b></p> <p>Definition at line <b>523</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_WEIGHT_HIGHEST 255</h3>
<p>Highest weight of an event queue.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_attr_get()</b></p>
<p><b>rte_event_queue_attr_set()</b></p> <p>Definition at line <b>532</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_WEIGHT_LOWEST 0</h3>
<p>Lowest weight of an event queue.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_attr_get()</b></p>
<p><b>rte_event_queue_attr_set()</b></p> <p>Definition at line <b>538</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_AFFINITY_HIGHEST 255</h3>
<p>Highest scheduling affinity of an event queue.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_attr_get()</b></p>
<p><b>rte_event_queue_attr_set()</b></p> <p>Definition at line <b>546</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_AFFINITY_LOWEST 0</h3>
<p>Lowest scheduling affinity of an event queue.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_attr_get()</b></p>
<p><b>rte_event_queue_attr_set()</b></p> <p>Definition at line <b>552</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_ATTR_PORT_COUNT 0</h3>
<p>The count of ports.</p>
<p>Definition at line <b>709</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_ATTR_QUEUE_COUNT 1</h3>
<p>The count of queues.</p>
<p>Definition at line <b>713</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_ATTR_STARTED 2</h3>
<p>The status of the device, zero for stopped, non-zero for started.</p>
<p>Definition at line <b>717</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_CFG_PER_DEQUEUE_TIMEOUT <b>RTE_BIT32</b>(0)</h3>
<p>Override the global <i>dequeue_timeout_ns</i> and use per dequeue timeout in ns.</p>
<p><b>See also</b></p>
<p><b>rte_event_dequeue_timeout_ticks()</b>, <b>rte_event_dequeue_burst()</b></p>
<p>Definition at line <b>737</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_CFG_ALL_TYPES <b>RTE_BIT32</b>(0)</h3>
<p>Allow events with schedule types ATOMIC, ORDERED, and PARALLEL to be enqueued to this queue.</p>

<p>The scheduling type to be used is that specified in each individual event. This flag can only be set when configuring queues on devices reporting the <b>RTE_EVENT_DEV_CAP_QUEUE_ALL_TYPES</b> capability.</p>

<p>Without this flag, only events with the specific scheduling type configured at queue setup can be sent to the queue.</p>

<p><b>See also</b></p>
<p><b>RTE_EVENT_DEV_CAP_QUEUE_ALL_TYPES</b></p>
<p><b>RTE_SCHED_TYPE_ORDERED</b>, <b>RTE_SCHED_TYPE_ATOMIC</b>, <b>RTE_SCHED_TYPE_PARALLEL</b></p>

<p><b>rte_event_enqueue_burst()</b></p> <p>Definition at line <b>877</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_CFG_SINGLE_LINK <b>RTE_BIT32</b>(1)</h3>
<p>This event queue links only to a single event port.</p>

<p>No load-balancing of events is performed, as all events sent to this queue end up at the same event port. The number of queues on which this flag is to be set must be configured at device configuration time, by setting <b>nb_single_link_event_port_queues</b> parameter appropriately.</p>

<p>This flag serves as a hint only, any devices without specific support for single-link queues can fall-back automatically to using regular queues with a single destination port.</p>

<p><b>See also</b></p>
<p><b>rte_event_dev_info.max_single_link_event_port_queue_pairs</b></p>
<p><b>rte_event_dev_config.nb_single_link_event_port_queues</b></p>

<p><b>rte_event_port_setup()</b>, <b>rte_event_port_link()</b></p> <p>Definition at line <b>891</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_ATTR_PRIORITY 0</h3>
<p>Queue attribute id for the priority of the queue.</p>
<p>Definition at line <b>1041</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_ATTR_NB_ATOMIC_FLOWS 1</h3>
<p>Queue attribute id for the number of atomic flows configured for the queue.</p>
<p>Definition at line <b>1045</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_ATTR_NB_ATOMIC_ORDER_SEQUENCES 2</h3>
<p>Queue attribute id for the number of atomic order sequences configured for the queue.</p>
<p>Definition at line <b>1049</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_ATTR_EVENT_QUEUE_CFG 3</h3>
<p>Queue attribute id for the configuration flags for the queue.</p>
<p>Definition at line <b>1053</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_ATTR_SCHEDULE_TYPE 4</h3>
<p>Queue attribute id for the schedule type of the queue.</p>
<p>Definition at line <b>1057</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_ATTR_WEIGHT 5</h3>
<p>Queue attribute id for the weight of the queue.</p>
<p>Definition at line <b>1061</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_QUEUE_ATTR_AFFINITY 6</h3>
<p>Queue attribute id for the affinity of the queue.</p>
<p>Definition at line <b>1065</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_CFG_DISABLE_IMPL_REL <b>RTE_BIT32</b>(0)</h3>
<p>Configure the port not to release outstanding events in rte_event_dev_dequeue_burst(). If set, all events received through the port must be explicitly released with RTE_EVENT_OP_RELEASE or RTE_EVENT_OP_FORWARD. Must be unset if the device is not RTE_EVENT_DEV_CAP_IMPLICIT_RELEASE_DISABLE capable.</p>
<p>Definition at line <b>1117</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_CFG_SINGLE_LINK <b>RTE_BIT32</b>(1)</h3>
<p>This event port links only to a single event queue. The queue it links with should be similarly configured with the <b>RTE_EVENT_QUEUE_CFG_SINGLE_LINK</b> flag.</p>

<p><b>See also</b></p>
<p><b>RTE_EVENT_QUEUE_CFG_SINGLE_LINK</b></p>
<p><b>rte_event_port_setup()</b>, <b>rte_event_port_link()</b></p> <p>Definition at line <b>1124</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_CFG_HINT_PRODUCER <b>RTE_BIT32</b>(2)</h3>
<p>Hint that this event port will primarily enqueue events to the system. A PMD can optimize its internal workings by assuming that this port is primarily going to enqueue NEW events.</p>

<p>Note that this flag is only a hint, so PMDs must operate under the assumption that any port can enqueue an event with any type of op.</p>

<p><b>See also</b></p>
<p><b>rte_event_port_setup()</b></p>
<p>Definition at line <b>1132</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_CFG_HINT_CONSUMER <b>RTE_BIT32</b>(3)</h3>
<p>Hint that this event port will primarily dequeue events from the system. A PMD can optimize its internal workings by assuming that this port is primarily going to consume events, and not enqueue NEW or FORWARD events.</p>

<p>Note that this flag is only a hint, so PMDs must operate under the assumption that any port can enqueue an event with any type of op.</p>

<p><b>See also</b></p>
<p><b>rte_event_port_setup()</b></p>
<p>Definition at line <b>1142</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_CFG_HINT_WORKER <b>RTE_BIT32</b>(4)</h3>
<p>Hint that this event port will primarily pass existing events through. A PMD can optimize its internal workings by assuming that this port is primarily going to FORWARD events, and not enqueue NEW or RELEASE events often.</p>

<p>Note that this flag is only a hint, so PMDs must operate under the assumption that any port can enqueue an event with any type of op.</p>

<p><b>See also</b></p>
<p><b>rte_event_port_setup()</b></p>
<p>Definition at line <b>1153</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_CFG_INDEPENDENT_ENQ <b>RTE_BIT32</b>(5)</h3>
<p>Flag to enable independent enqueue. Must not be set if the device is not RTE_EVENT_DEV_CAP_INDEPENDENT_ENQ capable. This feature allows an application to enqueue RTE_EVENT_OP_FORWARD or RTE_EVENT_OP_RELEASE in an order different than the order the events were dequeued from the event device, while maintaining RTE_SCHED_TYPE_ATOMIC or RTE_SCHED_TYPE_ORDERED semantics.</p>

<p>Note that this flag only matters for Eventdevs supporting burst mode.</p>

<p><b>See also</b></p>
<p><b>rte_event_port_setup()</b></p>
<p>Definition at line <b>1164</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_ATTR_ENQ_DEPTH 0</h3>
<p>Port attribute id for the maximum size of a burst enqueue operation supported on a port.</p>
<p>Definition at line <b>1307</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_ATTR_DEQ_DEPTH 1</h3>
<p>Port attribute id for the maximum size of a dequeue burst which can be returned from a port.</p>
<p>Definition at line <b>1311</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_ATTR_NEW_EVENT_THRESHOLD 2</h3>
<p>Port attribute id for the new event threshold of the port. Once the number of events in the system exceeds this threshold, the enqueue of NEW-type events will fail.</p>
<p>Definition at line <b>1317</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_ATTR_IMPLICIT_RELEASE_DISABLE 3</h3>
<p>Port attribute id for the implicit release disable attribute of the port.</p>
<p>Definition at line <b>1321</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_PORT_ATTR_INDEPENDENT_ENQ 4</h3>
<p>Port attribute id for the Independent Enqueue feature.</p>
<p>Definition at line <b>1325</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_SCHED_TYPE_ORDERED 0</h3>
<p>Ordered scheduling</p>

<p>Events from an ordered flow of an event queue can be scheduled to multiple ports for concurrent processing while maintaining the original event order, i.e. the order in which they were first enqueued to that queue. This scheme allows events pertaining to the same, potentially large, flow to be processed in parallel on multiple cores without incurring any application-level order restoration logic overhead.</p>

<p>After events are dequeued from a set of ports, as those events are re-enqueued to another queue (with the op field set to <b>RTE_EVENT_OP_FORWARD</b>), the event device restores the original event order - including events returned from all ports in the set - before the events are placed on the destination queue, for subsequent scheduling to ports.</p>

<p>Any events not forwarded i.e. dropped explicitly via RELEASE or implicitly released by the next dequeue operation on a port, are skipped by the reordering stage and do not affect the reordering of other returned events.</p>

<p>Any NEW events sent on a port are not ordered with respect to FORWARD events sent on the same port, since they have no original event order. They also are not ordered with respect to NEW events enqueued on other ports. However, NEW events to the same destination queue from the same port are guaranteed to be enqueued in the order they were submitted via <b>rte_event_enqueue_burst()</b>.</p>

<p>NOTE: In restoring event order of forwarded events, the eventdev API guarantees that all events from the same flow (i.e. same <b>flow_id</b>, <b>priority</b> and <b>queue_id</b>) will be put in the original order before being forwarded to the destination queue. Some eventdevs may implement stricter ordering to achieve this aim, for example, restoring the order across <i>all</i> flows dequeued from the same ORDERED queue.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_setup()</b>, <b>rte_event_dequeue_burst()</b>, <b>RTE_EVENT_OP_RELEASE</b></p>
<p>Definition at line <b>1499</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_SCHED_TYPE_ATOMIC 1</h3>
<p>Atomic scheduling</p>

<p>Events from an atomic flow, identified by a combination of <b>flow_id</b>, <b>queue_id</b> and <b>priority</b>, can be scheduled only to a single port at a time. The port is guaranteed to have exclusive (atomic) access to the associated flow context, which enables the user to avoid SW synchronization. Atomic flows also maintain event ordering since only one port at a time can process events from each flow of an event queue, and events within a flow are not reordered within the scheduler.</p>

<p>An atomic flow is locked to a port when events from that flow are first scheduled to that port. That lock remains in place until the application calls <b>rte_event_dequeue_burst()</b> from the same port, which implicitly releases the lock (if <b>RTE_EVENT_PORT_CFG_DISABLE_IMPL_REL</b> flag is not set). User may allow the scheduler to release the lock earlier than that by invoking <b>rte_event_enqueue_burst()</b> with RTE_EVENT_OP_RELEASE operation for each event from that flow.</p>

<p>NOTE: Where multiple events from the same queue and atomic flow are scheduled to a port, the lock for that flow is only released once the last event from the flow is released, or forwarded to another queue. So long as there is at least one event from an atomic flow scheduled to a port/core (including any events in the port's dequeue queue, not yet read by the application), that port will hold the synchronization lock for that flow.</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_setup()</b>, <b>rte_event_dequeue_burst()</b>, <b>RTE_EVENT_OP_RELEASE</b></p>
<p>Definition at line <b>1537</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_SCHED_TYPE_PARALLEL 2</h3>
<p>Parallel scheduling</p>

<p>The scheduler performs priority scheduling, load balancing, etc. functions but does not provide additional event synchronization or ordering. It is free to schedule events from a single parallel flow of an event queue to multiple events ports for concurrent processing. The application is responsible for flow context synchronization and event ordering (SW synchronization).</p>

<p><b>See also</b></p>
<p><b>rte_event_queue_setup()</b>, <b>rte_event_dequeue_burst()</b></p>
<p>Definition at line <b>1564</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_ETHDEV 0x0</h3>
<p>The event generated from ethdev subsystem</p>
<p>Definition at line <b>1578</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_CRYPTODEV 0x1</h3>
<p>The event generated from crypodev subsystem</p>
<p>Definition at line <b>1580</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_TIMER 0x2</h3>
<p>The event generated from event timer adapter</p>
<p>Definition at line <b>1582</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_CPU 0x3</h3>
<p>The event generated from cpu for pipelining. Application may use <i>sub_event_type</i> to further classify the event</p>
<p>Definition at line <b>1584</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_ETH_RX_ADAPTER 0x4</h3>
<p>The event generated from event eth Rx adapter</p>
<p>Definition at line <b>1588</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_DMADEV 0x5</h3>
<p>The event generated from dma subsystem</p>
<p>Definition at line <b>1590</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_VECTOR 0x8</h3>
<p>Indicates that event is a vector. All vector event types should be a logical OR of EVENT_TYPE_VECTOR. This simplifies the pipeline design as one can split processing the events between vector events and normal event across event types. Example: if (ev.event_type &amp; RTE_EVENT_TYPE_VECTOR) { // Classify and handle vector event. } else { // Classify and handle event. }</p>
<p>Definition at line <b>1592</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_ETHDEV_VECTOR (<b>RTE_EVENT_TYPE_VECTOR</b> | <b>RTE_EVENT_TYPE_ETHDEV</b>)</h3>
<p>The event vector generated from ethdev subsystem</p>
<p>Definition at line <b>1604</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_CPU_VECTOR (<b>RTE_EVENT_TYPE_VECTOR</b> | <b>RTE_EVENT_TYPE_CPU</b>)</h3>
<p>The event vector generated from cpu for pipelining.</p>
<p>Definition at line <b>1607</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_ETH_RX_ADAPTER_VECTOR (<b>RTE_EVENT_TYPE_VECTOR</b> | <b>RTE_EVENT_TYPE_ETH_RX_ADAPTER</b>)</h3>
<p>The event vector generated from eth Rx adapter.</p>
<p>Definition at line <b>1609</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_CRYPTODEV_VECTOR (<b>RTE_EVENT_TYPE_VECTOR</b> | <b>RTE_EVENT_TYPE_CRYPTODEV</b>)</h3>
<p>The event vector generated from cryptodev adapter.</p>
<p>Definition at line <b>1612</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TYPE_MAX 0x10</h3>
<p>Maximum number of event types</p>
<p>Definition at line <b>1616</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_OP_NEW 0</h3>
<p>The <b>op</b> field must be set to this operation type to inject a new event, i.e. one not previously dequeued, into the event device, to be scheduled for processing.</p>
<p>Definition at line <b>1620</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_OP_FORWARD 1</h3>
<p>The application must set the <b>op</b> field to this operation type to return a previously dequeued event to the event device to be scheduled for further processing.</p>

<p>This event <i>must</i> be enqueued to the same port that the event to be forwarded was dequeued from.</p>

<p>The event's fields, including (but not limited to) flow_id, scheduling type, destination queue, and event payload e.g. mbuf pointer, may all be updated as desired by the application, but the <b>impl_opaque</b> field must be kept to the same value as was present when the event was dequeued.</p>
<p>Definition at line <b>1625</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_OP_RELEASE 2</h3>
<p>Release the flow context associated with the schedule type.</p>

<p>If current flow's scheduler type method is <b>RTE_SCHED_TYPE_ATOMIC</b> then this operation type hints the scheduler that the user has completed critical section processing for this event in the current atomic context, and that the scheduler may unlock any atomic locks held for this event. If this is the last event from an atomic flow, i.e. all flow locks are released (see <b>RTE_SCHED_TYPE_ATOMIC</b> for details), the scheduler is now allowed to schedule events from that flow from to another port. However, the atomic locks may be still held until the next <b>rte_event_dequeue_burst()</b> call; enqueuing an event with opt type <b>RTE_EVENT_OP_RELEASE</b> is a hint only, allowing the scheduler to release the atomic locks early, but not requiring it to do so.</p>

<p>Early atomic lock release may increase parallelism and thus system performance, but the user needs to design carefully the split into critical vs non-critical sections.</p>

<p>If current flow's scheduler type method is <b>RTE_SCHED_TYPE_ORDERED</b> then this operation type informs the scheduler that the current event has completed processing and will not be returned to the scheduler, i.e. it has been dropped, and so the reordering context for that event should be considered filled.</p>

<p>Events with this operation type must only be enqueued to the same port that the event to be released was dequeued from. The <b>impl_opaque</b> field in the release event must have the same value as that in the original dequeued event.</p>

<p>If a dequeued event is re-enqueued with operation type of <b>RTE_EVENT_OP_RELEASE</b>, then any subsequent enqueue of that event - or a copy of it - must be done as event of type <b>RTE_EVENT_OP_NEW</b>, not <b>RTE_EVENT_OP_FORWARD</b>. This is because any context for the originally dequeued event, i.e. atomic locks, or reorder buffer entries, will have been removed or invalidated by the release operation.</p>
<p>Definition at line <b>1637</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_ETH_RX_ADAPTER_CAP_INTERNAL_PORT 0x1</h3>
<p>This flag is sent when the packet transfer mechanism is in HW. Ethdev can send packets to the event device using internal event port.</p>
<p>Definition at line <b>1803</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_ETH_RX_ADAPTER_CAP_MULTI_EVENTQ 0x2</h3>
<p>Adapter supports multiple event queues per ethdev. Every ethdev Rx queue can be connected to a unique event queue.</p>
<p>Definition at line <b>1807</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_ETH_RX_ADAPTER_CAP_OVERRIDE_FLOW_ID 0x4</h3>
<p>The application can override the adapter generated flow ID in the event. This flow ID can be specified when adding an ethdev Rx queue to the adapter using the ev.flow_id member.</p>
<p><b>See also</b></p>
<p>struct <b>rte_event_eth_rx_adapter_queue_conf::ev</b></p>
<p>struct <b>rte_event_eth_rx_adapter_queue_conf::rx_queue_flags</b></p> <p>Definition at line <b>1811</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_ETH_RX_ADAPTER_CAP_EVENT_VECTOR 0x8</h3>
<p>Adapter supports event vectorization per ethdev.</p>
<p>Definition at line <b>1818</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TIMER_ADAPTER_CAP_INTERNAL_PORT <b>RTE_BIT32</b>(0)</h3>
<p>This flag is set when the timer mechanism is in HW.</p>
<p>Definition at line <b>1843</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_TIMER_ADAPTER_CAP_PERIODIC <b>RTE_BIT32</b>(1)</h3>
<p>This flag is set if periodic mode is supported.</p>
<p>Definition at line <b>1846</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_CRYPTO_ADAPTER_CAP_INTERNAL_PORT_OP_NEW 0x1</h3>
<p>Flag indicates HW is capable of generating events in RTE_EVENT_OP_NEW enqueue operation. Cryptodev will send packets to the event device as new events using an internal event port.</p>
<p>Definition at line <b>1866</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_CRYPTO_ADAPTER_CAP_INTERNAL_PORT_OP_FWD 0x2</h3>
<p>Flag indicates HW is capable of generating events in RTE_EVENT_OP_FORWARD enqueue operation. Cryptodev will send packets to the event device as forwarded event using an internal event port.</p>
<p>Definition at line <b>1873</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_CRYPTO_ADAPTER_CAP_INTERNAL_PORT_QP_EV_BIND 0x4</h3>
<p>Flag indicates HW is capable of mapping crypto queue pair to event queue.</p>
<p>Definition at line <b>1880</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_CRYPTO_ADAPTER_CAP_SESSION_PRIVATE_DATA 0x8</h3>
<p>Flag indicates HW/SW supports a mechanism to store and retrieve the private data information along with the crypto session.</p>
<p>Definition at line <b>1885</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_CRYPTO_ADAPTER_CAP_EVENT_VECTOR 0x10</h3>
<p>Flag indicates HW is capable of aggregating processed crypto operations into rte_event_vector.</p>
<p>Definition at line <b>1890</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_OP_NEW 0x1</h3>
<p>Flag indicates HW is capable of generating events in RTE_EVENT_OP_NEW enqueue operation. DMADEV will send packets to the event device as new events using an internal event port.</p>
<p>Definition at line <b>1919</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_OP_FWD 0x2</h3>
<p>Flag indicates HW is capable of generating events in RTE_EVENT_OP_FORWARD enqueue operation. DMADEV will send packets to the event device as forwarded event using an internal event port.</p>
<p>Definition at line <b>1926</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DMA_ADAPTER_CAP_INTERNAL_PORT_VCHAN_EV_BIND 0x4</h3>
<p>Flag indicates HW is capable of mapping DMA vchan to event queue.</p>
<p>Definition at line <b>1933</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_ETH_TX_ADAPTER_CAP_INTERNAL_PORT 0x1</h3>
<p>This flag is sent when the PMD supports a packet transmit callback</p>
<p>Definition at line <b>1961</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_ETH_TX_ADAPTER_CAP_EVENT_VECTOR 0x2</h3>
<p>Indicates that the Tx adapter is capable of handling event vector of mbufs.</p>
<p>Definition at line <b>1964</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_VECTOR_ADAPTER_CAP_INTERNAL_PORT 0x1</h3>
<p>This flag is set when the vector adapter is capable of generating events using an internal event port.</p>
<p>Definition at line <b>1990</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_XSTATS_NAME_SIZE 64</h3>
<p>Maximum name length for extended statistics counters</p>
<p>Definition at line <b>2397</b> of file <b>rte_eventdev.h</b>.</p> <h3>#define RTE_EVENT_DEV_MAINT_OP_FLUSH (1 &lt;&lt; 0)</h3>
<p>Force an immediately flush of any buffered events in the port, potentially at the cost of additional overhead.</p>

<p><b>See also</b></p>
<p><b>rte_event_maintain()</b></p>
<p>Definition at line <b>2868</b> of file <b>rte_eventdev.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_eventdev_port_flush_t) (uint8_t dev_id, struct <b>rte_event</b> event, void *arg)</h3>
<p>Callback function prototype that can be passed during rte_event_port_release(), invoked once per a released event.</p>
<p>Definition at line <b>1269</b> of file <b>rte_eventdev.h</b>.</p> <h3><b>typedef</b> void(* rte_eventdev_stop_flush_t) (uint8_t dev_id, struct <b>rte_event</b> event, void *arg)</h3>
<p>Callback function called during <b>rte_event_dev_stop()</b>, invoked once per flushed event.</p>
<p>Definition at line <b>1390</b> of file <b>rte_eventdev.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_event_dev_preschedule_type</b></h3>
<p>Event device pre-schedule type enumeration.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_EVENT_PRESCHEDULE_NONE </i></b></dt> 
<dd>Disable pre-schedule across the event device or on a given event port. <b>preschedule_type</b> <b>rte_event_port_preschedule_modify()</b></dd> 
<dt><b><i>RTE_EVENT_PRESCHEDULE </i></b></dt> 
<dd>Enable pre-schedule always across the event device or a given event port. <b>preschedule_type</b> <b>rte_event_port_preschedule_modify()</b></dd>
</dl>
<p><b>See also</b></p>
<p><b>RTE_EVENT_DEV_CAP_EVENT_PRESCHEDULE</b></p>
<p><b>RTE_EVENT_DEV_CAP_PER_PORT_PRESCHEDULE</b></p> <dl> 
<dt><b><i>RTE_EVENT_PRESCHEDULE_ADAPTIVE </i></b></dt> 
<dd>Enable adaptive pre-schedule across the event device or a given event port. Delay issuing pre-schedule until there are no forward progress constraints with the held flow contexts. <b>preschedule_type</b> <b>rte_event_port_preschedule_modify()</b></dd>
</dl>
<p><b>See also</b></p>
<p><b>RTE_EVENT_DEV_CAP_EVENT_PRESCHEDULE_ADAPTIVE</b></p>
<p><b>RTE_EVENT_DEV_CAP_PER_PORT_PRESCHEDULE</b></p> <p>Definition at line <b>743</b> of file <b>rte_eventdev.h</b>.</p> <h3>enum <b>rte_event_dev_xstats_mode</b></h3>
<p>Selects the component of the eventdev to retrieve statistics from.</p>
<p>Definition at line <b>2402</b> of file <b>rte_eventdev.h</b>.</p> <h2>Function Documentation</h2> <h3>uint8_t rte_event_dev_count (void )</h3>
<p>Get the total number of event devices.</p>

<p><b>Returns</b></p>
<p>The total number of usable event devices.</p> <h3>int rte_event_dev_get_dev_id (const char * name)</h3>
<p>Get the device identifier for the named event device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Event device name to select the event device identifier.</p>
<p><b>Returns</b></p>
<p>Event device identifier (dev_id &gt;= 0) on success. Negative error code on failure:</p><ul> <li>-EINVAL - input name parameter is invalid.</li> <li>-ENODEV - no event device found with that name.</li>
</ul> <h3>int rte_event_dev_socket_id (uint8_t dev_id)</h3>
<p>Return the NUMA socket to which a device is connected.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p>
<p>The NUMA socket id to which the device is connected or a default of zero if the socket could not be determined. -EINVAL on error, where the given dev_id value does not correspond to any event device.</p> <h3>int rte_event_dev_info_get (uint8_t dev_id, struct <b>rte_event_dev_info</b> * dev_info)</h3>
<p>Retrieve details of an event device's capabilities and configuration limits.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>dev_info</i> A pointer to a structure of type <i></i><b>rte_event_dev_info</b><i></i><b> to be filled with the information about the device's capabilities.</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, information about the event device is present in dev_info.</li> <li>&lt;0: Failure, error code returned by the function.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>-EINVAL - invalid input parameters, e.g. incorrect device id.</dd> 
<dt> •</dt> 
<dd>-ENOTSUP - device does not support returning capabilities information.</dd>
</dl> <h3>int rte_event_dev_attr_get (uint8_t dev_id, uint32_t attr_id, uint32_t * attr_value)</h3>
<p>Get an attribute from a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Eventdev id
<br/>
<i>attr_id</i> The attribute ID to retrieve
<br/>
<i>attr_value</i> A pointer that will be filled in with the attribute value if successful.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully retrieved attribute value</li> <li>-EINVAL: Invalid device or <i>attr_id</i> provided, or <i>attr_value</i> is NULL</li>
</ul> <h3>int rte_event_dev_configure (uint8_t dev_id, const struct <b>rte_event_dev_config</b> * dev_conf)</h3>
<p>Configure an event device.</p>

<p>This function must be invoked before any other configuration function in the API, when preparing an event device for application use. This function can also be re-invoked when a device is in the stopped state.</p>

<p>The caller should use <b>rte_event_dev_info_get()</b> to get the capabilities and resource limits for this event device before calling this API. Many values in the dev_conf input parameter are subject to limits given in the device information returned from <b>rte_event_dev_info_get()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device to configure.
<br/>
<i>dev_conf</i> The event device configuration structure.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, device configured.</li> <li>&lt;0: Error code returned by the driver configuration function.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>-ENOTSUP - device does not support configuration.</dd> 
<dt> •</dt> 
<dd>-EINVAL - invalid input parameter.</dd> 
<dt> •</dt> 
<dd>-EBUSY - device has already been started.</dd>
</dl> <h3>int rte_event_queue_default_conf_get (uint8_t dev_id, uint8_t queue_id, struct <b>rte_event_queue_conf</b> * queue_conf)</h3>
<p>Retrieve the default configuration information of an event queue designated by its <i>queue_id</i> from the event driver for an event device.</p>

<p>This function intended to be used in conjunction with <b>rte_event_queue_setup()</b> where caller needs to set up the queue by overriding few default values.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the event queue to get the configuration information. The value must be less than <b>nb_event_queues</b> previously supplied to <b>rte_event_dev_configure()</b>.
<br/>
<i>queue_conf</i> The pointer to the default event queue configuration data.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver updates the default event queue configuration data.</li> <li>&lt;0: Error code returned by the driver info get function.</li>
</ul> <p><b>See also</b></p>
<p><b>rte_event_queue_setup()</b></p> <h3>int rte_event_queue_setup (uint8_t dev_id, uint8_t queue_id, const struct <b>rte_event_queue_conf</b> * queue_conf)</h3>
<p>Allocate and set up an event queue for an event device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the event queue to setup. The value must be less than <b>nb_event_queues</b> previously supplied to <b>rte_event_dev_configure()</b>.
<br/>
<i>queue_conf</i> The pointer to the configuration data to be used for the event queue. NULL value is allowed, in which case default configuration used.</p>
<p><b>See also</b></p>
<p><b>rte_event_queue_default_conf_get()</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, event queue correctly set up.</li> <li>&lt;0: event queue configuration failed.</li>
</ul> <h3>int rte_event_queue_attr_get (uint8_t dev_id, uint8_t queue_id, uint32_t attr_id, uint32_t * attr_value)</h3>
<p>Get an attribute of an event queue.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the event queue to query. The value must be less than <b>nb_event_queues</b> previously supplied to <b>rte_event_dev_configure()</b>.
<br/>
<i>attr_id</i> The attribute ID to retrieve (RTE_EVENT_QUEUE_ATTR_*).
<br/>
<i>attr_value</i> A pointer that will be filled in with the attribute value if successful.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully returned value</li> <li>-EINVAL: invalid device, queue or attr_id provided, or attr_value was NULL.</li> <li>-EOVERFLOW: returned when attr_id is set to <b>RTE_EVENT_QUEUE_ATTR_SCHEDULE_TYPE</b> and <b>RTE_EVENT_QUEUE_CFG_ALL_TYPES</b> is set in the queue configuration flags.</li>
</ul> <h3>int rte_event_queue_attr_set (uint8_t dev_id, uint8_t queue_id, uint32_t attr_id, uint64_t attr_value)</h3>
<p>Set an event queue attribute.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the event queue to configure. The value must be less than <b>nb_event_queues</b> previously supplied to <b>rte_event_dev_configure()</b>.
<br/>
<i>attr_id</i> The attribute ID to set (RTE_EVENT_QUEUE_ATTR_*).
<br/>
<i>attr_value</i> The attribute value to set.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully set attribute.</li> <li>&lt;0: failed to set event queue attribute.</li> <li>-EINVAL: invalid device, queue or attr_id.</li> <li>-ENOTSUP: device does not support setting the event attribute.</li>
</ul> <h3>int rte_event_port_default_conf_get (uint8_t dev_id, uint8_t port_id, struct <b>rte_event_port_conf</b> * port_conf)</h3>
<p>Retrieve the default configuration information of an event port designated by its <i>port_id</i> from the event driver for an event device.</p>

<p>This function is intended to be used in conjunction with <b>rte_event_port_setup()</b> where the caller can set up the port by just overriding few default values.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The index of the event port to get the configuration information. The value must be less than <b>nb_event_ports</b> previously supplied to <b>rte_event_dev_configure()</b>.
<br/>
<i>port_conf</i> The pointer to a structure to store the default event port configuration data.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver updates the default event port configuration data.</li> <li>&lt;0: Error code returned by the driver info get function.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>-EINVAL - invalid input parameter.</dd> 
<dt> •</dt> 
<dd>-ENOTSUP - function is not supported for this device.</dd>
</dl> <p><b>See also</b></p>
<p><b>rte_event_port_setup()</b></p> <h3>int rte_event_port_setup (uint8_t dev_id, uint8_t port_id, const struct <b>rte_event_port_conf</b> * port_conf)</h3>
<p>Allocate and set up an event port for an event device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The index of the event port to setup. The value must be less than <b>nb_event_ports</b> previously supplied to <b>rte_event_dev_configure()</b>.
<br/>
<i>port_conf</i> The pointer to the configuration data to be used for the port. NULL value is allowed, in which case the default configuration is used.</p>
<p><b>See also</b></p>
<p><b>rte_event_port_default_conf_get()</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, event port correctly set up.</li> <li>&lt;0: Port configuration failed.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>-EINVAL - Invalid input parameter.</dd> 
<dt> •</dt> 
<dd>-EBUSY - Port already started.</dd> 
<dt> •</dt> 
<dd>-ENOTSUP - Function not supported on this device, or a NULL pointer passed as the port_conf parameter, and no default configuration function available for this device.</dd> 
<dt> •</dt> 
<dd>-EDQUOT - Application tried to link a queue configured with <b>RTE_EVENT_QUEUE_CFG_SINGLE_LINK</b> to more than one event port.</dd>
</dl> <h3>void rte_event_port_quiesce (uint8_t dev_id, uint8_t port_id, <b>rte_eventdev_port_flush_t</b> release_cb, void * args)</h3>
<p>Quiesce any core specific resources consumed by the event port.</p>

<p>Event ports are generally coupled with lcores, and a given Hardware implementation might require the PMD to store port specific data in the lcore. When the application decides to migrate the event port to another lcore or teardown the current lcore it may to call <b>rte_event_port_quiesce</b><b> to make sure that all the data associated with the event port are released from the lcore, this might also include any prefetched events. While releasing the event port from the lcore, this function calls the user-provided flush callback once per event.</b></p>

<p><b>Note</b></p>
<p>Invocation of this API does not affect the existing port configuration.</p>
<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The index of the event port to quiesce. The value must be less than <b>nb_event_ports</b> previously supplied to <b>rte_event_dev_configure()</b>.
<br/>
<i>release_cb</i> Callback function invoked once per flushed event.
<br/>
<i>args</i> Argument supplied to callback.</p> <h3>int rte_event_port_attr_get (uint8_t dev_id, uint8_t port_id, uint32_t attr_id, uint32_t * attr_value)</h3>
<p>Get an attribute from a port.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The index of the event port to query. The value must be less than <b>nb_event_ports</b> previously supplied to <b>rte_event_dev_configure()</b>.
<br/>
<i>attr_id</i> The attribute ID to retrieve (RTE_EVENT_PORT_ATTR_*)
<br/>
<i>attr_value</i> A pointer that will be filled in with the attribute value if successful</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully returned value.</li> <li>(-EINVAL) Invalid device, port or attr_id, or attr_value was NULL.</li>
</ul> <h3>int rte_event_dev_start (uint8_t dev_id)</h3>
<p>Start an event device.</p>

<p>The device start step is the last one in device setup, and enables the event ports and queues to start accepting events and scheduling them to event ports.</p>

<p>On success, all basic functions exported by the API (event enqueue, event dequeue and so on) can be invoked.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Event device identifier.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, device started.</li> <li>-EINVAL: Invalid device id provided.</li> <li>-ENOTSUP: Device does not support this operation.</li> <li>-ESTALE : Not all ports of the device are configured.</li> <li>-ENOLINK: Not all queues are linked, which could lead to deadlock.</li>
</ul> <h3>void rte_event_dev_stop (uint8_t dev_id)</h3>
<p>Stop an event device.</p>

<p>This function causes all queued events to be drained, including those residing in event ports. While draining events out of the device, this function calls the user-provided flush callback (if one was registered) once per event.</p>

<p>The device can be restarted with a call to <b>rte_event_dev_start()</b>. Threads that continue to enqueue/dequeue while the device is stopped, or being stopped, will result in undefined behavior. This includes event adapters, which must be stopped prior to stopping the eventdev.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Event device identifier.</p>
<p><b>See also</b></p>
<p><b>rte_event_dev_stop_flush_callback_register()</b></p> <h3>int rte_event_dev_stop_flush_callback_register (uint8_t dev_id, <b>rte_eventdev_stop_flush_t</b> callback, void * userdata)</h3>
<p>Registers a callback function to be invoked during <b>rte_event_dev_stop()</b> for each flushed event. This function can be used to properly dispose of queued events, for example events containing memory pointers.</p>

<p>The callback function is only registered for the calling process. The callback function must be registered in every process that can call <b>rte_event_dev_stop()</b>.</p>

<p>Only one callback function may be registered. Each new call replaces the existing registered callback function with the new function passed in.</p>

<p>To unregister a callback, call this function with a NULL callback pointer.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>callback</i> Callback function to be invoked once per flushed event. Pass NULL to unset any previously-registered callback function.
<br/>
<i>userdata</i> Argument supplied to callback.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-EINVAL if <i>dev_id</i> is invalid.</li>
</ul> <p><b>See also</b></p>
<p><b>rte_event_dev_stop()</b></p> <h3>int rte_event_dev_close (uint8_t dev_id)</h3>
<p>Close an event device. The device cannot be restarted!</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Event device identifier.</p>
<p><b>Returns</b></p> <ul> <li>0 on successfully closing device</li> <li>&lt;0 on failure to close device.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>-EINVAL - invalid device id.</dd> 
<dt> •</dt> 
<dd>-ENOTSUP - operation not supported for this device.</dd> 
<dt> •</dt> 
<dd>-EAGAIN - device is busy.</dd>
</dl> <h3>struct __rte_aligned (16 )</h3>
<p>Event vector structure. &lt; Number of elements valid in this event vector.</p>

<p>&lt; Offset into the vector array where valid elements start from.</p>

<p>&lt; Reserved for future use</p>

<p>&lt; Indicates that the below union attributes have valid information.</p>

<p>&lt; Ethernet device port id.</p>

<p>&lt; Ethernet device queue id.</p>

<p>&lt; Union to hold common attributes of the vector array.</p>

<p>&lt; Implementation specific opaque value. An implementation may use this field to hold implementation specific value to share between dequeue and enqueue operation. The application should not modify this field.</p>

<p>&lt; Start of the vector array union. Depending upon the event type the vector array can be an array of mbufs or pointers or opaque u64 values.</p>
<p>Definition at line <b>1441</b> of file <b>rte_eventdev.h</b>.</p> <h3>int rte_event_eth_rx_adapter_caps_get (uint8_t dev_id, uint16_t eth_port_id, uint32_t * caps)</h3>
<p>Retrieve the event device's ethdev Rx adapter capabilities for the specified ethernet port</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>eth_port_id</i> The identifier of the ethernet device.
<br/>
<i>caps</i> A pointer to memory filled with Rx event adapter capabilities.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver provides Rx event adapter capabilities for the ethernet device.</li> <li>&lt;0: Error code returned by the driver function.</li>
</ul> <h3>int rte_event_timer_adapter_caps_get (uint8_t dev_id, uint32_t * caps)</h3>
<p>Retrieve the event device's timer adapter capabilities.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>caps</i> A pointer to memory to be filled with event timer adapter capabilities.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver provided event timer adapter capabilities.</li> <li>&lt;0: Error code returned by the driver function.</li>
</ul> <h3>int rte_event_crypto_adapter_caps_get (uint8_t dev_id, uint8_t cdev_id, uint32_t * caps)</h3>
<p>Retrieve the event device's crypto adapter capabilities for the specified cryptodev device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>cdev_id</i> The identifier of the cryptodev device.
<br/>
<i>caps</i> A pointer to memory filled with event adapter capabilities. It is expected to be pre-allocated &amp; initialized by caller.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver provides event adapter capabilities for the cryptodev device.</li> <li>&lt;0: Error code returned by the driver function.</li>
</ul> <h3>__rte_experimental int rte_event_dma_adapter_caps_get (uint8_t dev_id, uint8_t dmadev_id, uint32_t * caps)</h3>
<p>Retrieve the event device's DMA adapter capabilities for the specified dmadev device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>dmadev_id</i> The identifier of the dmadev device.
<br/>
<i>caps</i> A pointer to memory filled with event adapter capabilities. It is expected to be pre-allocated &amp; initialized by caller.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver provides event adapter capabilities for the dmadev device.</li> <li>&lt;0: Error code returned by the driver function.</li>
</ul> <h3>int rte_event_eth_tx_adapter_caps_get (uint8_t dev_id, uint16_t eth_port_id, uint32_t * caps)</h3>
<p>Retrieve the event device's eth Tx adapter capabilities</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>eth_port_id</i> The identifier of the ethernet device.
<br/>
<i>caps</i> A pointer to memory filled with eth Tx adapter capabilities.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver provides eth Tx adapter capabilities.</li> <li>&lt;0: Error code returned by the driver function.</li>
</ul> <h3>int rte_event_dequeue_timeout_ticks (uint8_t dev_id, uint64_t ns, uint64_t * timeout_ticks)</h3>
<p>Converts nanoseconds to <i>timeout_ticks</i> value for <b>rte_event_dequeue_burst()</b></p>

<p>If the device is configured with RTE_EVENT_DEV_CFG_PER_DEQUEUE_TIMEOUT flag then application can use this function to convert timeout value in nanoseconds to implementations specific timeout value supplied in <b>rte_event_dequeue_burst()</b></p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>ns</i> Wait time in nanosecond
<br/>
<i>timeout_ticks</i> Value for the <i>timeout_ticks</i> parameter in <b>rte_event_dequeue_burst()</b></p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-ENOTSUP if the device doesn't support timeouts</li> <li>-EINVAL if <i>dev_id</i> is invalid or <i>timeout_ticks</i> is NULL</li> <li>other values &lt; 0 on failure.</li>
</ul> <p><b>See also</b></p>
<p><b>rte_event_dequeue_burst()</b>, <b>RTE_EVENT_DEV_CFG_PER_DEQUEUE_TIMEOUT</b></p>
<p><b>rte_event_dev_configure()</b></p> <h3>int rte_event_port_link (uint8_t dev_id, uint8_t port_id, const uint8_t queues[], const uint8_t priorities[], uint16_t nb_links)</h3>
<p>Link multiple source event queues supplied in <i>queues</i> to the destination event port designated by its <i>port_id</i> with associated service priority supplied in <i>priorities</i> on the event device designated by its <i>dev_id</i>.</p>

<p>The link establishment shall enable the event port <i>port_id</i> from receiving events from the specified event queue(s) supplied in <i>queues</i></p>

<p>An event queue may link to one or more event ports. The number of links can be established from an event queue to event port is implementation defined.</p>

<p>Event queue(s) to event port link establishment can be changed at runtime without re-configuring the device to support scaling and to reduce the latency of critical work by establishing the link with more event ports at runtime.</p>

<p>When the value of <b>rte_event_dev_info::max_profiles_per_port</b><b> is greater than or equal to one, this function links the event queues to the default profile_id i.e. profile_id 0 of the event port.</b></p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> Event port identifier to select the destination port to link.
<br/>
<i>queues</i> Points to an array of <i>nb_links</i> event queues to be linked to the event port. NULL value is allowed, in which case this function links all the configured event queues <i>nb_event_queues</i> which previously supplied to <b>rte_event_dev_configure()</b> to the event port <i>port_id</i>
<br/>
<i>priorities</i> Points to an array of <i>nb_links</i> service priorities associated with each event queue link to event port. The priority defines the event port's servicing priority for event queue, which may be ignored by an implementation. The requested priority should in the range of [RTE_EVENT_DEV_PRIORITY_HIGHEST, RTE_EVENT_DEV_PRIORITY_LOWEST]. The implementation shall normalize the requested priority to implementation supported priority value. NULL value is allowed, in which case this function links the event queues with RTE_EVENT_DEV_PRIORITY_NORMAL servicing priority
<br/>
<i>nb_links</i> The number of links to establish. This parameter is ignored if queues is NULL.</p>
<p><b>Returns</b></p>
<p>The number of links actually established. The return value can be less than the value of the <i>nb_links</i> parameter when the implementation has the limitation on specific queue to port link establishment or if invalid parameters are specified in <i>queues</i> If the return value is less than <i>nb_links</i>, the remaining links at the end of link[] are not established, and the caller has to take care of them. If return value is less than <i>nb_links</i> then implementation shall update the rte_errno accordingly, Possible rte_errno values are (EDQUOT) Quota exceeded(Application tried to link the queue configured with
<br/> RTE_EVENT_QUEUE_CFG_SINGLE_LINK to more than one event ports) (EINVAL) Invalid parameter</p> <h3>int rte_event_port_unlink (uint8_t dev_id, uint8_t port_id, uint8_t queues[], uint16_t nb_unlinks)</h3>
<p>Unlink multiple source event queues supplied in <i>queues</i> from the destination event port designated by its <i>port_id</i> on the event device designated by its <i>dev_id</i>.</p>

<p>The unlink call issues an async request to disable the event port <i>port_id</i> from receiving events from the specified event queue <i>queue_id</i>. Event queue(s) to event port unlink establishment can be changed at runtime without re-configuring the device.</p>

<p>When the value of <b>rte_event_dev_info::max_profiles_per_port</b><b> is greater than or equal to one, this function unlinks the event queues from the default profile identifier i.e. profile 0 of the event port.</b></p>

<p><b>See also</b></p>
<p><b>rte_event_port_unlinks_in_progress()</b> to poll for completed unlinks.</p>
<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> Event port identifier to select the destination port to unlink.
<br/>
<i>queues</i> Points to an array of <i>nb_unlinks</i> event queues to be unlinked from the event port. NULL value is allowed, in which case this function unlinks all the event queue(s) from the event port <i>port_id</i>.
<br/>
<i>nb_unlinks</i> The number of unlinks to establish. This parameter is ignored if queues is NULL.</p>
<p><b>Returns</b></p>
<p>The number of unlinks successfully requested. The return value can be less than the value of the <i>nb_unlinks</i> parameter when the implementation has the limitation on specific queue to port unlink establishment or if invalid parameters are specified. If the return value is less than <i>nb_unlinks</i>, the remaining queues at the end of queues[] are not unlinked, and the caller has to take care of them. If return value is less than <i>nb_unlinks</i> then implementation shall update the rte_errno accordingly, Possible rte_errno values are (EINVAL) Invalid parameter</p> <h3>__rte_experimental int rte_event_port_profile_links_set (uint8_t dev_id, uint8_t port_id, const uint8_t queues[], const uint8_t priorities[], uint16_t nb_links, uint8_t profile_id)</h3>
<p>Link multiple source event queues supplied in <i>queues</i> to the destination event port designated by its <i>port_id</i> with associated profile identifier supplied in <i>profile_id</i> with service priorities supplied in <i>priorities</i> on the event device designated by its <i>dev_id</i>.</p>

<p>If <i>profile_id</i> is set to 0 then, the links created by the call <b>rte_event_port_link</b><b> will be overwritten.</b></p>

<p>Event ports by default use profile_id 0 unless it is changed using the call <b>rte_event_port_profile_switch()</b><b>.</b></p>

<p>The link establishment shall enable the event port <i>port_id</i> from receiving events from the specified event queue(s) supplied in <i>queues</i></p>

<p>An event queue may link to one or more event ports. The number of links can be established from an event queue to event port is implementation defined.</p>

<p>Event queue(s) to event port link establishment can be changed at runtime without re-configuring the device to support scaling and to reduce the latency of critical work by establishing the link with more event ports at runtime.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> Event port identifier to select the destination port to link.
<br/>
<i>queues</i> Points to an array of <i>nb_links</i> event queues to be linked to the event port. NULL value is allowed, in which case this function links all the configured event queues <i>nb_event_queues</i> which previously supplied to <b>rte_event_dev_configure()</b> to the event port <i>port_id</i>
<br/>
<i>priorities</i> Points to an array of <i>nb_links</i> service priorities associated with each event queue link to event port. The priority defines the event port's servicing priority for event queue, which may be ignored by an implementation. The requested priority should in the range of [RTE_EVENT_DEV_PRIORITY_HIGHEST, RTE_EVENT_DEV_PRIORITY_LOWEST]. The implementation shall normalize the requested priority to implementation supported priority value. NULL value is allowed, in which case this function links the event queues with RTE_EVENT_DEV_PRIORITY_NORMAL servicing priority
<br/>
<i>nb_links</i> The number of links to establish. This parameter is ignored if queues is NULL.
<br/>
<i>profile_id</i> The profile identifier associated with the links between event queues and event port. Should be less than the max capability reported by <b>rte_event_dev_info::max_profiles_per_port</b><b></b></p>
<p><b>Returns</b></p>
<p>The number of links actually established. The return value can be less than the value of the <i>nb_links</i> parameter when the implementation has the limitation on specific queue to port link establishment or if invalid parameters are specified in <i>queues</i> If the return value is less than <i>nb_links</i>, the remaining links at the end of link[] are not established, and the caller has to take care of them. If return value is less than <i>nb_links</i> then implementation shall update the rte_errno accordingly, Possible rte_errno values are (EDQUOT) Quota exceeded(Application tried to link the queue configured with
<br/> RTE_EVENT_QUEUE_CFG_SINGLE_LINK to more than one event ports) (EINVAL) Invalid parameter</p> <h3>__rte_experimental int rte_event_port_profile_unlink (uint8_t dev_id, uint8_t port_id, uint8_t queues[], uint16_t nb_unlinks, uint8_t profile_id)</h3>
<p>Unlink multiple source event queues supplied in <i>queues</i> that belong to profile designated by <i>profile_id</i> from the destination event port designated by its <i>port_id</i> on the event device designated by its <i>dev_id</i>.</p>

<p>If <i>profile_id</i> is set to 0 i.e., the default profile then, then this function will act as <b>rte_event_port_unlink</b><b>.</b></p>

<p>The unlink call issues an async request to disable the event port <i>port_id</i> from receiving events from the specified event queue <i>queue_id</i>. Event queue(s) to event port unlink establishment can be changed at runtime without re-configuring the device.</p>

<p><b>See also</b></p>
<p><b>rte_event_port_unlinks_in_progress()</b> to poll for completed unlinks.</p>
<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> Event port identifier to select the destination port to unlink.
<br/>
<i>queues</i> Points to an array of <i>nb_unlinks</i> event queues to be unlinked from the event port. NULL value is allowed, in which case this function unlinks all the event queue(s) from the event port <i>port_id</i>.
<br/>
<i>nb_unlinks</i> The number of unlinks to establish. This parameter is ignored if queues is NULL.
<br/>
<i>profile_id</i> The profile identifier associated with the links between event queues and event port. Should be less than the max capability reported by <b>rte_event_dev_info::max_profiles_per_port</b><b></b></p>
<p><b>Returns</b></p>
<p>The number of unlinks successfully requested. The return value can be less than the value of the <i>nb_unlinks</i> parameter when the implementation has the limitation on specific queue to port unlink establishment or if invalid parameters are specified. If the return value is less than <i>nb_unlinks</i>, the remaining queues at the end of queues[] are not unlinked, and the caller has to take care of them. If return value is less than <i>nb_unlinks</i> then implementation shall update the rte_errno accordingly, Possible rte_errno values are (EINVAL) Invalid parameter</p> <h3>int rte_event_port_unlinks_in_progress (uint8_t dev_id, uint8_t port_id)</h3>
<p>Returns the number of unlinks in progress.</p>

<p>This function provides the application with a method to detect when an unlink has been completed by the implementation.</p>

<p><b>See also</b></p>
<p><b>rte_event_port_unlink()</b> to issue unlink requests.</p>
<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> Event port identifier to select port to check for unlinks in progress.</p>
<p><b>Returns</b></p>
<p>The number of unlinks that are in progress. A return of zero indicates that there are no outstanding unlink requests. A positive return value indicates the number of unlinks that are in progress, but are not yet complete. A negative return value indicates an error, -EINVAL indicates an invalid parameter passed for <i>dev_id</i> or <i>port_id</i>.</p> <h3>int rte_event_port_links_get (uint8_t dev_id, uint8_t port_id, uint8_t queues[], uint8_t priorities[])</h3>
<p>Retrieve the list of source event queues and its associated service priority linked to the destination event port designated by its <i>port_id</i> on the event device designated by its <i>dev_id</i>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> Event port identifier.
<br/>
<i>queues</i> Points to an array of <i>queues</i> for output. The caller has to allocate <i>RTE_EVENT_MAX_QUEUES_PER_DEV</i> bytes to store the event queue(s) linked with event port <i>port_id</i>
<br/>
<i>priorities</i> Points to an array of <i>priorities</i> for output. The caller has to allocate <i>RTE_EVENT_MAX_QUEUES_PER_DEV</i> bytes to store the service priority associated with each event queue linked</p>
<p><b>Returns</b></p>
<p>The number of links established on the event port designated by its <i>port_id</i>.</p><dl> 
<dt>•</dt> 
<dd>&lt;0 on failure.</dd>
</dl> <h3>__rte_experimental int rte_event_port_profile_links_get (uint8_t dev_id, uint8_t port_id, uint8_t queues[], uint8_t priorities[], uint8_t profile_id)</h3>
<p>Retrieve the list of source event queues and its service priority associated to a <i>profile_id</i> and linked to the destination event port designated by its <i>port_id</i> on the event device designated by its <i>dev_id</i>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> Event port identifier.
<br/>
<i>queues</i> Points to an array of <i>queues</i> for output. The caller has to allocate <i>RTE_EVENT_MAX_QUEUES_PER_DEV</i> bytes to store the event queue(s) linked with event port <i>port_id</i>
<br/>
<i>priorities</i> Points to an array of <i>priorities</i> for output. The caller has to allocate <i>RTE_EVENT_MAX_QUEUES_PER_DEV</i> bytes to store the service priority associated with each event queue linked
<br/>
<i>profile_id</i> The profile identifier associated with the links between event queues and event port. Should be less than the max capability reported by <b>rte_event_dev_info::max_profiles_per_port</b><b></b></p>
<p><b>Returns</b></p>
<p>The number of links established on the event port designated by its <i>port_id</i>.</p><dl> 
<dt>•</dt> 
<dd>&lt;0 on failure.</dd>
</dl> <h3>int rte_event_dev_service_id_get (uint8_t dev_id, uint32_t * service_id)</h3>
<p>Retrieve the service ID of the event dev. If the adapter doesn't use a rte_service function, this function returns -ESRCH.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>service_id</i> A pointer to a uint32_t, to be filled in with the service id.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>&lt;0: Error code on failure, if the event dev doesn't use a rte_service function, this function returns -ESRCH.</li>
</ul> <h3>int rte_event_dev_dump (uint8_t dev_id, FILE * f)</h3>
<p>Dump internal information about <i>dev_id</i> to the FILE* provided in <i>f</i>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>f</i> A pointer to a file for output</p>
<p><b>Returns</b></p> <ul> <li>0: on success</li> <li>&lt;0: on failure.</li>
</ul> <h3>int rte_event_dev_xstats_names_get (uint8_t dev_id, enum <b>rte_event_dev_xstats_mode</b> mode, uint8_t queue_port_id, struct <b>rte_event_dev_xstats_name</b> * xstats_names, uint64_t * ids, unsigned int size)</h3>
<p>Retrieve names of extended statistics of an event device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the event device.
<br/>
<i>mode</i> The mode of statistics to retrieve. Choices include the device statistics, port statistics or queue statistics.
<br/>
<i>queue_port_id</i> Used to specify the port or queue number in queue or port mode, and is ignored in device mode.
<br/>
<i>xstats_names</i> Block of memory to insert names into. Must be at least size in capacity. If set to NULL, function returns required capacity.
<br/>
<i>ids</i> Block of memory to insert ids into. Must be at least size in capacity. If set to NULL, function returns required capacity. The id values returned can be passed to <i>rte_event_dev_xstats_get</i> to select statistics.
<br/>
<i>size</i> Capacity of xstats_names (number of names).</p>
<p><b>Returns</b></p> <ul> <li>positive value lower or equal to size: success. The return value is the number of entries filled in the stats table.</li> <li>positive value higher than size: error, the given statistics table is too small. The return value corresponds to the size that should be given to succeed. The entries in the table are not valid and shall not be used by the caller.</li> <li>negative value on error: -ENODEV for invalid <i>dev_id</i> -EINVAL for invalid mode, queue port or id parameters -ENOTSUP if the device doesn't support this function.</li>
</ul> <h3>int rte_event_dev_xstats_get (uint8_t dev_id, enum <b>rte_event_dev_xstats_mode</b> mode, uint8_t queue_port_id, const uint64_t ids[], uint64_t values[], unsigned int n)</h3>
<p>Retrieve extended statistics of an event device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>mode</i> The mode of statistics to retrieve. Choices include the device statistics, port statistics or queue statistics.
<br/>
<i>queue_port_id</i> Used to specify the port or queue number in queue or port mode, and is ignored in device mode.
<br/>
<i>ids</i> The id numbers of the stats to get. The ids can be got from the stat position in the stat list from rte_event_dev_get_xstats_names(), or by using <b>rte_event_dev_xstats_by_name_get()</b>.
<br/>
<i>values</i> The values for each stats request by ID.
<br/>
<i>n</i> The number of stats requested</p>
<p><b>Returns</b></p> <ul> <li>positive value: number of stat entries filled into the values array</li> <li>negative value on error: -ENODEV for invalid <i>dev_id</i> -EINVAL for invalid mode, queue port or id parameters -ENOTSUP if the device doesn't support this function.</li>
</ul> <h3>uint64_t rte_event_dev_xstats_by_name_get (uint8_t dev_id, const char * name, uint64_t * id)</h3>
<p>Retrieve the value of a single stat by requesting it by name.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device
<br/>
<i>name</i> The stat name to retrieve
<br/>
<i>id</i> If non-NULL, the numerical id of the stat will be returned, so that further requests for the stat can be got using rte_event_dev_xstats_get, which will be faster as it doesn't need to scan a list of names for the stat. If the stat cannot be found, the id returned will be (unsigned)-1.</p>
<p><b>Returns</b></p> <ul> <li>positive value or zero: the stat value</li> <li>negative value: -EINVAL if stat not found, -ENOTSUP if not supported.</li>
</ul> <h3>int rte_event_dev_xstats_reset (uint8_t dev_id, enum <b>rte_event_dev_xstats_mode</b> mode, int16_t queue_port_id, const uint64_t ids[], uint32_t nb_ids)</h3>
<p>Reset the values of the xstats of the selected component in the device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device
<br/>
<i>mode</i> The mode of the statistics to reset. Choose from device, queue or port.
<br/>
<i>queue_port_id</i> The queue or port to reset. 0 and positive values select ports and queues, while -1 indicates all ports or queues.
<br/>
<i>ids</i> Selects specific statistics to be reset. When NULL, all statistics selected by <i>mode</i> will be reset. If non-NULL, must point to array of at least <i>nb_ids</i> size.
<br/>
<i>nb_ids</i> The number of ids available from the <i>ids</i> array. Ignored when ids is NULL.</p>
<p><b>Returns</b></p> <ul> <li>zero: successfully reset the statistics to zero</li> <li>negative value: -EINVAL invalid parameters, -ENOTSUP if not supported.</li>
</ul> <h3>int rte_event_dev_selftest (uint8_t dev_id)</h3>
<p>Trigger the eventdev self test.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device</p>
<p><b>Returns</b></p> <ul> <li>0: Selftest successful</li> <li>-ENOTSUP if the device doesn't support selftest</li> <li>other values &lt; 0 on failure.</li>
</ul> <h3>struct <b>rte_mempool</b> * rte_event_vector_pool_create (const char * name, unsigned int n, unsigned int cache_size, uint16_t nb_elem, int socket_id)</h3>
<p>Get the memory required per event vector based on the number of elements per vector. This should be used to create the mempool that holds the event vectors.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the vector pool.
<br/>
<i>n</i> The number of elements in the mbuf pool.
<br/>
<i>cache_size</i> Size of the per-core object cache. See <b>rte_mempool_create()</b> for details.
<br/>
<i>nb_elem</i> The number of elements that a single event vector should be able to hold.
<br/>
<i>socket_id</i> The socket identifier where the memory should be allocated. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone</p>
<p><b>Returns</b></p>
<p>The pointer to the newly allocated mempool, on success. NULL on error with rte_errno set appropriately. Possible rte_errno values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>E_RTE_SECONDARY - function was called from a secondary process instance</li> <li>EINVAL - cache size provided is too large, or priv_size is not aligned.</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li> <li>ENAMETOOLONG - mempool name requested is too long.</li>
</ul> <h3>uint16_t rte_event_enqueue_burst (uint8_t dev_id, uint8_t port_id, const struct <b>rte_event</b> ev[], uint16_t nb_events) [inline], [static]</h3>
<p>Enqueue a burst of events objects or an event object supplied in <i></i><b>rte_event</b><i></i><b> structure on an event device designated by its </b><i>dev_id</i><b> through the event port specified by </b><i>port_id</i><b>. Each event object specifies the event queue on which it will be enqueued.</b></p>

<p>The <i>nb_events</i> parameter is the number of event objects to enqueue which are supplied in the <i>ev</i> array of <i></i><b>rte_event</b><i></i><b> structure.</b></p>

<p>Event operations RTE_EVENT_OP_FORWARD and RTE_EVENT_OP_RELEASE must only be enqueued to the same port that their associated events were dequeued from.</p>

<p>The <b>rte_event_enqueue_burst()</b> function returns the number of events objects it actually enqueued. A return value equal to <i>nb_events</i> means that all event objects have been enqueued.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>ev</i> Points to an array of <i>nb_events</i> objects of type <i></i><b>rte_event</b><i></i><b> structure which contain the event object enqueue operations to be processed.</b>
<br/>
<i>nb_events</i> The number of event objects to enqueue, typically number of rte_event_port_attr_get(...RTE_EVENT_PORT_ATTR_ENQ_DEPTH...) available for this port.</p>
<p><b>Returns</b></p>
<p>The number of event objects actually enqueued on the event device. The return value can be less than the value of the <i>nb_events</i> parameter when the event devices queue is full or if invalid parameters are specified in a <i></i><b>rte_event</b><i></i><b>. If the return value is less than </b><i>nb_events</i><b>, the remaining events at the end of ev[] are not consumed and the caller has to take care of them, and rte_errno is set accordingly. Possible errno values include:</b></p><ul> <li>EINVAL The port ID is invalid, device ID is invalid, an event's queue ID is invalid, or an event's sched type doesn't match the capabilities of the destination queue.</li> <li>ENOSPC The event port was backpressured and unable to enqueue one or more events. This error code is only applicable to closed systems.</li>
</ul> <p><b>See also</b></p>
<p><b>rte_event_port_attr_get()</b>, <b>RTE_EVENT_PORT_ATTR_ENQ_DEPTH</b></p>
<p>Definition at line <b>2662</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint16_t rte_event_enqueue_new_burst (uint8_t dev_id, uint8_t port_id, const struct <b>rte_event</b> ev[], uint16_t nb_events) [inline], [static]</h3>
<p>Enqueue a burst of events objects of operation type <i>RTE_EVENT_OP_NEW</i> on an event device designated by its <i>dev_id</i> through the event port specified by <i>port_id</i>.</p>

<p>Provides the same functionality as <b>rte_event_enqueue_burst()</b>, expect that application can use this API when the all objects in the burst contains the enqueue operation of the type <i>RTE_EVENT_OP_NEW</i>. This specialized function can provide the additional hint to the PMD and optimize if possible.</p>

<p>The <b>rte_event_enqueue_new_burst()</b> result is undefined if the enqueue burst has event object of operation type != RTE_EVENT_OP_NEW.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>ev</i> Points to an array of <i>nb_events</i> objects of type <i></i><b>rte_event</b><i></i><b> structure which contain the event object enqueue operations to be processed.</b>
<br/>
<i>nb_events</i> The number of event objects to enqueue, typically number of rte_event_port_attr_get(...RTE_EVENT_PORT_ATTR_ENQ_DEPTH...) available for this port.</p>
<p><b>Returns</b></p>
<p>The number of event objects actually enqueued on the event device. The return value can be less than the value of the <i>nb_events</i> parameter when the event devices queue is full or if invalid parameters are specified in a <i></i><b>rte_event</b><i></i><b>. If the return value is less than </b><i>nb_events</i><b>, the remaining events at the end of ev[] are not consumed and the caller has to take care of them, and rte_errno is set accordingly. Possible errno values include:</b></p><ul> <li>EINVAL The port ID is invalid, device ID is invalid, an event's queue ID is invalid, or an event's sched type doesn't match the capabilities of the destination queue.</li> <li>ENOSPC The event port was backpressured and unable to enqueue one or more events. This error code is only applicable to closed systems.</li>
</ul> <p><b>See also</b></p>
<p><b>rte_event_port_attr_get()</b>, <b>RTE_EVENT_PORT_ATTR_ENQ_DEPTH</b></p>
<p><b>rte_event_enqueue_burst()</b></p> <p>Definition at line <b>2714</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint16_t rte_event_enqueue_forward_burst (uint8_t dev_id, uint8_t port_id, const struct <b>rte_event</b> ev[], uint16_t nb_events) [inline], [static]</h3>
<p>Enqueue a burst of events objects of operation type <i>RTE_EVENT_OP_FORWARD</i> on an event device designated by its <i>dev_id</i> through the event port specified by <i>port_id</i>.</p>

<p>Provides the same functionality as <b>rte_event_enqueue_burst()</b>, expect that application can use this API when the all objects in the burst contains the enqueue operation of the type <i>RTE_EVENT_OP_FORWARD</i>. This specialized function can provide the additional hint to the PMD and optimize if possible.</p>

<p>The <b>rte_event_enqueue_new_burst()</b> result is undefined if the enqueue burst has event object of operation type != RTE_EVENT_OP_FORWARD.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>ev</i> Points to an array of <i>nb_events</i> objects of type <i></i><b>rte_event</b><i></i><b> structure which contain the event object enqueue operations to be processed.</b>
<br/>
<i>nb_events</i> The number of event objects to enqueue, typically number of rte_event_port_attr_get(...RTE_EVENT_PORT_ATTR_ENQ_DEPTH...) available for this port.</p>
<p><b>Returns</b></p>
<p>The number of event objects actually enqueued on the event device. The return value can be less than the value of the <i>nb_events</i> parameter when the event devices queue is full or if invalid parameters are specified in a <i></i><b>rte_event</b><i></i><b>. If the return value is less than </b><i>nb_events</i><b>, the remaining events at the end of ev[] are not consumed and the caller has to take care of them, and rte_errno is set accordingly. Possible errno values include:</b></p><ul> <li>EINVAL The port ID is invalid, device ID is invalid, an event's queue ID is invalid, or an event's sched type doesn't match the capabilities of the destination queue.</li> <li>ENOSPC The event port was backpressured and unable to enqueue one or more events. This error code is only applicable to closed systems.</li>
</ul> <p><b>See also</b></p>
<p><b>rte_event_port_attr_get()</b>, <b>RTE_EVENT_PORT_ATTR_ENQ_DEPTH</b></p>
<p><b>rte_event_enqueue_burst()</b></p> <p>Definition at line <b>2766</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint16_t rte_event_dequeue_burst (uint8_t dev_id, uint8_t port_id, struct <b>rte_event</b> ev[], uint16_t nb_events, uint64_t timeout_ticks) [inline], [static]</h3>
<p>Dequeue a burst of events objects or an event object from the event port designated by its <i>event_port_id</i>, on an event device designated by its <i>dev_id</i>.</p>

<p><b>rte_event_dequeue_burst()</b> does not dictate the specifics of scheduling algorithm as each eventdev driver may have different criteria to schedule an event. However, in general, from an application perspective scheduler may use the following scheme to dispatch an event to the port.</p>

<p>1) Selection of event queue based on a) The list of event queues are linked to the event port. b) If the device has RTE_EVENT_DEV_CAP_QUEUE_QOS capability then event queue selection from list is based on event queue priority relative to other event queue supplied as <i>priority</i> in <b>rte_event_queue_setup()</b> c) If the device has RTE_EVENT_DEV_CAP_EVENT_QOS capability then event queue selection from the list is based on event priority supplied as <i>priority</i> in <b>rte_event_enqueue_burst()</b> 2) Selection of event a) The number of flows available in selected event queue. b) Schedule type method associated with the event</p>

<p>The <i>nb_events</i> parameter is the maximum number of event objects to dequeue which are returned in the <i>ev</i> array of <i></i><b>rte_event</b><i></i><b> structure.</b></p>

<p>The <b>rte_event_dequeue_burst()</b> function returns the number of events objects it actually dequeued. A return value equal to <i>nb_events</i> means that all event objects have been dequeued.</p>

<p>The number of events dequeued is the number of scheduler contexts held by this port. These contexts are automatically released in the next <b>rte_event_dequeue_burst()</b> invocation if the port supports implicit releases, or invoking <b>rte_event_enqueue_burst()</b> with RTE_EVENT_OP_RELEASE operation can be used to release the contexts early.</p>

<p>Event operations RTE_EVENT_OP_FORWARD and RTE_EVENT_OP_RELEASE must only be enqueued to the same port that their associated events were dequeued from.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>ev</i> Points to an array of <i>nb_events</i> objects of type <i></i><b>rte_event</b><i></i><b> structure for output to be populated with the dequeued event objects.</b>
<br/>
<i>nb_events</i> The maximum number of event objects to dequeue, typically number of rte_event_port_dequeue_depth() available for this port.
<br/>
<i>timeout_ticks</i></p><ul> <li>0 no-wait, returns immediately if there is no event.</li> <li>&gt;0 wait for the event, if the device is configured with RTE_EVENT_DEV_CFG_PER_DEQUEUE_TIMEOUT then this function will wait until at least one event is available or <i>timeout_ticks</i> time. if the device is not configured with RTE_EVENT_DEV_CFG_PER_DEQUEUE_TIMEOUT then this function will wait until the event available or <i>dequeue_timeout_ns</i> ns which was previously supplied to <b>rte_event_dev_configure()</b></li>
</ul> <p><b>Returns</b></p>
<p>The number of event objects actually dequeued from the port. The return value can be less than the value of the <i>nb_events</i> parameter when the event port's queue is not full.</p>
<p><b>See also</b></p>
<p>rte_event_port_dequeue_depth()</p>
<p>Definition at line <b>2843</b> of file <b>rte_eventdev.h</b>.</p> <h3>int rte_event_maintain (uint8_t dev_id, uint8_t port_id, int op) [inline], [static]</h3>
<p>Maintain an event device.</p>

<p>This function is only relevant for event devices which do not have the <b>RTE_EVENT_DEV_CAP_MAINTENANCE_FREE</b> flag set. Such devices require an application thread using a particular port to periodically call <b>rte_event_maintain()</b> on that port during periods which it is neither attempting to enqueue events to nor dequeue events from the port. <b>rte_event_maintain()</b> is a low-overhead function and should be called at a high rate (e.g., in the application's poll loop).</p>

<p>No port may be left unmaintained.</p>

<p>At the application thread's convenience, <b>rte_event_maintain()</b> may (but is not required to) be called even during periods when enqueue or dequeue functions are being called, at the cost of a slight increase in overhead.</p>

<p><b>rte_event_maintain()</b> may be called on event devices which have set <b>RTE_EVENT_DEV_CAP_MAINTENANCE_FREE</b>, in which case it is a no-operation.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>op</i> 0, or <b>RTE_EVENT_DEV_MAINT_OP_FLUSH</b>.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-EINVAL if <i>dev_id</i>, <i>port_id</i>, or <i>op</i> is invalid.</li>
</ul> <p><b>See also</b></p>
<p><b>RTE_EVENT_DEV_CAP_MAINTENANCE_FREE</b></p>
<p>Definition at line <b>2911</b> of file <b>rte_eventdev.h</b>.</p> <h3>uint8_t rte_event_port_profile_switch (uint8_t dev_id, uint8_t port_id, uint8_t profile_id) [inline], [static]</h3>
<p>Change the active profile on an event port.</p>

<p>This function is used to change the current active profile on an event port when multiple link profiles are configured on an event port through the function call <b>rte_event_port_profile_links_set</b><b>.</b></p>

<p>On the subsequent <b>rte_event_dequeue_burst</b><b> call, only the event queues that were associated with the newly active profile will participate in scheduling.</b></p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>profile_id</i> The identifier of the profile.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-EINVAL if <i>dev_id</i>, <i>port_id</i>, or <i>profile_id</i> is invalid.</li>
</ul> <p>Definition at line <b>2959</b> of file <b>rte_eventdev.h</b>.</p> <h3>__rte_experimental int rte_event_port_preschedule_modify (uint8_t dev_id, uint8_t port_id, enum <b>rte_event_dev_preschedule_type</b> type) [inline], [static]</h3>
<p>Modify the pre-schedule type to use on an event port.</p>

<p>This function is used to change the current pre-schedule type configured on an event port, the pre-schedule type can be set to none to disable pre-scheduling. This effects the subsequent <b>rte_event_dequeue_burst</b><b> call. The event device should support RTE_EVENT_DEV_CAP_PER_PORT_PRESCHEDULE capability.</b></p>

<p>To avoid fastpath capability checks if an event device does not support RTE_EVENT_DEV_CAP_PER_PORT_PRESCHEDULE capability, then this function will return -ENOTSUP.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>type</i> The preschedule type to use on the event port.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-EINVAL if <i>dev_id</i>, <i>port_id</i>, or <i>type</i> is invalid.</li> <li>-ENOTSUP if the device does not support per port preschedule capability.</li>
</ul> <p>Definition at line <b>3008</b> of file <b>rte_eventdev.h</b>.</p> <h3>__rte_experimental void rte_event_port_preschedule (uint8_t dev_id, uint8_t port_id, enum <b>rte_event_dev_preschedule_type</b> type) [inline], [static]</h3>
<p>Provide a hint to the event device to pre-schedule events to event port .</p>

<p>Hint the event device to pre-schedule events to the event port. The call doesn't not guarantee that the events will be pre-scheduleed. The call doesn't release the flow context currently held by the event port. The event device should support RTE_EVENT_DEV_CAP_PRESCHEDULE_EXPLICIT capability.</p>

<p>When pre-scheduling is enabled at an event device/port level or if the capability is not supported, then the hint is ignored.</p>

<p>Subsequent calls to <b>rte_event_dequeue_burst()</b> will dequeue the pre-schedule events but pre-schedule operation is not issued again.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>type</i> The pre-schedule type to use on the event port.</p>
<p>Definition at line <b>3052</b> of file <b>rte_eventdev.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
