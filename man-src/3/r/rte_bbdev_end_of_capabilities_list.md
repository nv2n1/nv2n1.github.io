---
title: "RTE_BBDEV_END_OF_CAPABILITIES_LIST(3)"
name: "rte_bbdev_end_of_capabilities_list"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_end_of_capabilities_list/"
description: "rte_bbdev.h"
---

<p>rte_bbdev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_cpuflags.h&gt;
#include 'rte_bbdev_op.h'
#include 'rte_bbdev_trace_fp.h'</code></pre><h3>Data Structures</h3><p>struct rte_bbdev_queue_conf struct rte_bbdev_stats struct rte_bbdev_driver_info struct rte_bbdev_info struct rte_bbdev_queue_info</p><h3>Macros</h3><pre><code>#define RTE_BBDEV_MAX_DEVS 128
#define RTE_BBDEV_FOREACH(i)
#define RTE_BBDEV_END_OF_CAPABILITIES_LIST()
#define RTE_BBDEV_NAME_MAX_LEN 64</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_bbdev_cb_fn) (uint16_t dev_id, enum rte_bbdev_event_type event, void *cb_arg, void *ret_param)</code></pre><h3>Enumerations</h3><p>enum rte_bbdev_state enum rte_bbdev_enqueue_status { RTE_BBDEV_ENQ_STATUS_NONE, RTE_BBDEV_ENQ_STATUS_QUEUE_FULL, RTE_BBDEV_ENQ_STATUS_RING_FULL, RTE_BBDEV_ENQ_STATUS_INVALID_OP } enum rte_bbdev_device_status { RTE_BBDEV_DEV_NOSTATUS, RTE_BBDEV_DEV_NOT_SUPPORTED, RTE_BBDEV_DEV_RESET, RTE_BBDEV_DEV_CONFIGURED, RTE_BBDEV_DEV_ACTIVE, RTE_BBDEV_DEV_FATAL_ERR, RTE_BBDEV_DEV_RESTART_REQ, RTE_BBDEV_DEV_RECONFIG_REQ, RTE_BBDEV_DEV_CORRECT_ERR } enum rte_bbdev_event_type { RTE_BBDEV_EVENT_UNKNOWN, RTE_BBDEV_EVENT_ERROR, RTE_BBDEV_EVENT_DEQUEUE, RTE_BBDEV_EVENT_MAX }</p><h3>Functions</h3><pre><code>uint16_t rte_bbdev_count (void)
bool rte_bbdev_is_valid (uint16_t dev_id)
uint16_t rte_bbdev_find_next (uint16_t dev_id)
int rte_bbdev_setup_queues (uint16_t dev_id, uint16_t num_queues, int socket_id)
int rte_bbdev_intr_enable (uint16_t dev_id)
int rte_bbdev_queue_configure (uint16_t dev_id, uint16_t queue_id, const struct rte_bbdev_queue_conf *conf)
int rte_bbdev_start (uint16_t dev_id)
int rte_bbdev_stop (uint16_t dev_id)
int rte_bbdev_close (uint16_t dev_id)
int rte_bbdev_queue_start (uint16_t dev_id, uint16_t queue_id)
int rte_bbdev_queue_stop (uint16_t dev_id, uint16_t queue_id)
int rte_bbdev_stats_get (uint16_t dev_id, struct rte_bbdev_stats *stats)
int rte_bbdev_stats_reset (uint16_t dev_id)
int rte_bbdev_info_get (uint16_t dev_id, struct rte_bbdev_info *dev_info)
int rte_bbdev_queue_info_get (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_queue_info *queue_info)
RTE_TAILQ_HEAD (rte_bbdev_cb_list, rte_bbdev_callback)
static uint16_t rte_bbdev_enqueue_enc_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_enc_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_enqueue_dec_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_dec_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_enqueue_ldpc_enc_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_enc_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_enqueue_ldpc_dec_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_dec_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_enqueue_fft_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_fft_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_enqueue_mldts_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_mldts_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_dequeue_enc_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_enc_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_dequeue_dec_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_dec_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_dequeue_ldpc_enc_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_enc_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_dequeue_ldpc_dec_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_dec_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_dequeue_fft_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_fft_op **ops, uint16_t num_ops)
static uint16_t rte_bbdev_dequeue_mldts_ops (uint16_t dev_id, uint16_t queue_id, struct rte_bbdev_mldts_op **ops, uint16_t num_ops)
int rte_bbdev_callback_register (uint16_t dev_id, enum rte_bbdev_event_type event, rte_bbdev_cb_fn cb_fn, void *cb_arg)
int rte_bbdev_callback_unregister (uint16_t dev_id, enum rte_bbdev_event_type event, rte_bbdev_cb_fn cb_fn, void *cb_arg)
int rte_bbdev_queue_intr_enable (uint16_t dev_id, uint16_t queue_id)
int rte_bbdev_queue_intr_disable (uint16_t dev_id, uint16_t queue_id)
int rte_bbdev_queue_intr_ctl (uint16_t dev_id, uint16_t queue_id, int epfd, int op, void *data)
const char * rte_bbdev_device_status_str (enum rte_bbdev_device_status status)
const char * rte_bbdev_enqueue_status_str (enum rte_bbdev_enqueue_status status)
__rte_experimental int rte_bbdev_queue_ops_dump (uint16_t dev_id, uint16_t queue_index, FILE *file)
__rte_experimental char * rte_bbdev_ops_param_string (void *op, enum rte_bbdev_op_type op_type, char *str, uint32_t len)
__rte_experimental void rte_bbdev_ops_trace (void *op, enum rte_bbdev_op_type op_type)</code></pre><h2>Detailed Description</h2>
<p>Wireless base band device abstraction APIs.</p>

<p>This API allows an application to discover, configure and use a device to process operations. An asynchronous API (enqueue, followed by later dequeue) is used for processing operations.</p>

<p>The functions in this API are not thread-safe when called on the same target object (a device, or a queue on a device), with the exception that one thread can enqueue operations to a queue while another thread dequeues from the same queue.</p>
<p>Definition in file <b>rte_bbdev.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_BBDEV_MAX_DEVS 128</h3>
<p>Max number of devices</p>
<p>Definition at line <b>38</b> of file <b>rte_bbdev.h</b>.</p> <h3>#define RTE_BBDEV_FOREACH( i)</h3>
<p><b>Value:</b></p>
<pre>        for (i = rte_bbdev_find_next(-1); \
        i &lt; RTE_BBDEV_MAX_DEVS; \
        i = rte_bbdev_find_next(i))</pre>

<p>Iterate through all enabled devices</p>
<p>Definition at line <b>89</b> of file <b>rte_bbdev.h</b>.</p> <h3>#define RTE_BBDEV_END_OF_CAPABILITIES_LIST()</h3>
<p><b>Value:</b></p>
<pre>    { RTE_BBDEV_OP_NONE }</pre>

<p>Macro used at end of bbdev PMD list</p>
<p>Definition at line <b>364</b> of file <b>rte_bbdev.h</b>.</p> <h3>#define RTE_BBDEV_NAME_MAX_LEN 64</h3>
<p>Max length of device name</p>
<p>Definition at line <b>479</b> of file <b>rte_bbdev.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_bbdev_cb_fn) (uint16_t dev_id, enum <b>rte_bbdev_event_type</b> event, void *cb_arg, void *ret_param)</h3>
<p>Typedef for application callback function registered by application software for notification of device events</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device identifier
<br/>
<i>event</i> Device event to register for notification of.
<br/>
<i>cb_arg</i> User specified parameter to be passed to user's callback function.
<br/>
<i>ret_param</i> To pass data back to user application.</p>
<p>Definition at line <b>968</b> of file <b>rte_bbdev.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_bbdev_state</b></h3>
<p>Flags indicate current state of BBDEV device</p>
<p>Definition at line <b>49</b> of file <b>rte_bbdev.h</b>.</p> <h3>enum <b>rte_bbdev_enqueue_status</b></h3>
<p>Flags to indicate the reason why a previous enqueue may not have consumed all requested operations. In case of multiple reasons the latter supersedes a previous one. The related macro RTE_BBDEV_ENQ_STATUS_SIZE_MAX can be used as an absolute maximum for notably sizing array while allowing for future enumeration insertion.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_ENQ_STATUS_NONE </i></b></dt> 
<dd>Nothing to report.</dd> 
<dt><b><i>RTE_BBDEV_ENQ_STATUS_QUEUE_FULL </i></b></dt> 
<dd>Not enough room in queue.</dd> 
<dt><b><i>RTE_BBDEV_ENQ_STATUS_RING_FULL </i></b></dt> 
<dd>Not enough room in ring.</dd> 
<dt><b><i>RTE_BBDEV_ENQ_STATUS_INVALID_OP </i></b></dt> 
<dd>Operation was rejected as invalid.</dd>
</dl>
<p>Definition at line <b>244</b> of file <b>rte_bbdev.h</b>.</p> <h3>enum <b>rte_bbdev_device_status</b></h3>
<p>Flags to indicate the status of the device.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_DEV_NOSTATUS </i></b></dt> 
<dd>Nothing being reported.</dd> 
<dt><b><i>RTE_BBDEV_DEV_NOT_SUPPORTED </i></b></dt> 
<dd>Device status is not supported on the PMD.</dd> 
<dt><b><i>RTE_BBDEV_DEV_RESET </i></b></dt> 
<dd>Device in reset and un-configured state.</dd> 
<dt><b><i>RTE_BBDEV_DEV_CONFIGURED </i></b></dt> 
<dd>Device is configured and ready to use.</dd> 
<dt><b><i>RTE_BBDEV_DEV_ACTIVE </i></b></dt> 
<dd>Device is configured and VF is being used.</dd> 
<dt><b><i>RTE_BBDEV_DEV_FATAL_ERR </i></b></dt> 
<dd>Device has hit a fatal uncorrectable error.</dd> 
<dt><b><i>RTE_BBDEV_DEV_RESTART_REQ </i></b></dt> 
<dd>Device requires application to restart.</dd> 
<dt><b><i>RTE_BBDEV_DEV_RECONFIG_REQ </i></b></dt> 
<dd>Device requires application to reconfigure queues.</dd> 
<dt><b><i>RTE_BBDEV_DEV_CORRECT_ERR </i></b></dt> 
<dd>Warning of a correctable error event happened.</dd>
</dl>
<p>Definition at line <b>255</b> of file <b>rte_bbdev.h</b>.</p> <h3>enum <b>rte_bbdev_event_type</b></h3>
<p>Definitions of device event types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BBDEV_EVENT_UNKNOWN </i></b></dt> 
<dd>unknown event type</dd> 
<dt><b><i>RTE_BBDEV_EVENT_ERROR </i></b></dt> 
<dd>error interrupt event</dd> 
<dt><b><i>RTE_BBDEV_EVENT_DEQUEUE </i></b></dt> 
<dd>dequeue event</dd> 
<dt><b><i>RTE_BBDEV_EVENT_MAX </i></b></dt> 
<dd>max value of this enum</dd>
</dl>
<p>Definition at line <b>948</b> of file <b>rte_bbdev.h</b>.</p> <h2>Function Documentation</h2> <h3>uint16_t rte_bbdev_count (void )</h3>
<p>Get the total number of devices that have been successfully initialised.</p>

<p><b>Returns</b></p>
<p>The total number of usable devices.</p> <h3>bool rte_bbdev_is_valid (uint16_t dev_id)</h3>
<p>Check if a device is valid.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p>
<p>true if device ID is valid and device is attached, false otherwise.</p> <h3>uint16_t rte_bbdev_find_next (uint16_t dev_id)</h3>
<p>Get the next enabled device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The current device</p>
<p><b>Returns</b></p> <ul> <li>The next device, or</li> <li>RTE_BBDEV_MAX_DEVS if none found</li>
</ul> <h3>int rte_bbdev_setup_queues (uint16_t dev_id, uint16_t num_queues, int socket_id)</h3>
<p>Setup up device queues. This function must be called on a device before setting up the queues and starting the device. It can also be called when a device is in the stopped state. If any device queues have been configured their configuration will be cleared by a call to this function.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>num_queues</i> Number of queues to configure on device.
<br/>
<i>socket_id</i> ID of a socket which will be used to allocate memory.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>-ENODEV if dev_id is invalid or the device is corrupted</li> <li>-EINVAL if num_queues is invalid, 0 or greater than maximum</li> <li>-EBUSY if the identified device has already started</li> <li>-ENOMEM if unable to allocate memory</li>
</ul> <h3>int rte_bbdev_intr_enable (uint16_t dev_id)</h3>
<p>Enable interrupts. This function may be called before starting the device to enable the interrupts if they are available.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>-ENODEV if dev_id is invalid or the device is corrupted</li> <li>-EBUSY if the identified device has already started</li> <li>-ENOTSUP if the interrupts are not supported by the device</li>
</ul> <h3>int rte_bbdev_queue_configure (uint16_t dev_id, uint16_t queue_id, const struct <b>rte_bbdev_queue_conf</b> * conf)</h3>
<p>Configure a queue on a device. This function can be called after device configuration, and before starting. It can also be called when the device or the queue is in the stopped state.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>conf</i> The queue configuration. If NULL, a default configuration will be used.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>EINVAL if the identified queue size or priority are invalid</li> <li>EBUSY if the identified queue or its device have already started</li>
</ul> <h3>int rte_bbdev_start (uint16_t dev_id)</h3>
<p>Start a device. This is the last step needed before enqueueing operations is possible.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>negative value on failure - as returned from PMD</li>
</ul> <h3>int rte_bbdev_stop (uint16_t dev_id)</h3>
<p>Stop a device. The device can be reconfigured, and restarted after being stopped.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0 on success</dd>
</dl> <h3>int rte_bbdev_close (uint16_t dev_id)</h3>
<p>Close a device. The device cannot be restarted without reconfiguration!</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0 on success</dd>
</dl> <h3>int rte_bbdev_queue_start (uint16_t dev_id, uint16_t queue_id)</h3>
<p>Start a specified queue on a device. This is only needed if the queue has been stopped, or if the deferred_start flag has been set when configuring the queue.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>negative value on failure - as returned from PMD</li>
</ul> <h3>int rte_bbdev_queue_stop (uint16_t dev_id, uint16_t queue_id)</h3>
<p>Stop a specified queue on a device, to allow re configuration.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>negative value on failure - as returned from PMD</li>
</ul> <h3>int rte_bbdev_stats_get (uint16_t dev_id, struct <b>rte_bbdev_stats</b> * stats)</h3>
<p>Retrieve the general I/O statistics of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>stats</i> Pointer to structure to where statistics will be copied. On error, this location may or may not have been modified.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>EINVAL if invalid parameter pointer is provided</li>
</ul> <h3>int rte_bbdev_stats_reset (uint16_t dev_id)</h3>
<p>Reset the statistics of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0 on success</dd>
</dl> <h3>int rte_bbdev_info_get (uint16_t dev_id, struct <b>rte_bbdev_info</b> * dev_info)</h3>
<p>Retrieve information about a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>dev_info</i> Pointer to structure to where information will be copied. On error, this location may or may not have been modified.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>EINVAL if invalid parameter pointer is provided</li>
</ul> <h3>int rte_bbdev_queue_info_get (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_queue_info</b> * queue_info)</h3>
<p>Retrieve information about a specific queue on a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>queue_info</i> Pointer to structure to where information will be copied. On error, this location may or may not have been modified.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>EINVAL if invalid parameter pointer is provided</li>
</ul> <h3>RTE_TAILQ_HEAD (rte_bbdev_cb_list , rte_bbdev_callback )</h3>
<p>Structure to keep track of registered callbacks</p> <h3>uint16_t rte_bbdev_enqueue_enc_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_enc_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Enqueue a burst of processed encode operations to a queue of the device. This functions only enqueues as many operations as currently possible and does not block until num_ops entries in the queue are available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array containing operations to be enqueued Must have at least num_ops entries
<br/>
<i>num_ops</i> The maximum number of operations to enqueue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually enqueued (this is the number of processed entries in the ops array).</p>
<p>Definition at line <b>569</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_enqueue_dec_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_dec_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Enqueue a burst of processed decode operations to a queue of the device. This functions only enqueues as many operations as currently possible and does not block until num_ops entries in the queue are available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array containing operations to be enqueued Must have at least num_ops entries
<br/>
<i>num_ops</i> The maximum number of operations to enqueue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually enqueued (this is the number of processed entries in the ops array).</p>
<p>Definition at line <b>601</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_enqueue_ldpc_enc_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_enc_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Enqueue a burst of processed encode operations to a queue of the device. This functions only enqueues as many operations as currently possible and does not block until num_ops entries in the queue are available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array containing operations to be enqueued Must have at least num_ops entries
<br/>
<i>num_ops</i> The maximum number of operations to enqueue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually enqueued (this is the number of processed entries in the ops array).</p>
<p>Definition at line <b>633</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_enqueue_ldpc_dec_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_dec_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Enqueue a burst of processed decode operations to a queue of the device. This functions only enqueues as many operations as currently possible and does not block until num_ops entries in the queue are available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array containing operations to be enqueued Must have at least num_ops entries
<br/>
<i>num_ops</i> The maximum number of operations to enqueue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually enqueued (this is the number of processed entries in the ops array).</p>
<p>Definition at line <b>665</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_enqueue_fft_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_fft_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Enqueue a burst of FFT operations to a queue of the device. This functions only enqueues as many operations as currently possible and does not block until num_ops entries in the queue are available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array containing operations to be enqueued. Must have at least num_ops entries.
<br/>
<i>num_ops</i> The maximum number of operations to enqueue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually enqueued. (This is the number of processed entries in the ops array.)</p>
<p>Definition at line <b>697</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_enqueue_mldts_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_mldts_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Enqueue a burst of MLDTS operations to a queue of the device. This functions only enqueues as many operations as currently possible and does not block until num_ops entries in the queue are available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array containing operations to be enqueued Must have at least num_ops entries
<br/>
<i>num_ops</i> The maximum number of operations to enqueue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually enqueued (this is the number of processed entries in the ops array).</p>
<p>Definition at line <b>729</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_dequeue_enc_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_enc_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Dequeue a burst of processed encode operations from a queue of the device. This functions returns only the current contents of the queue, and does not block until @ num_ops is available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array where operations will be dequeued to. Must have at least num_ops entries, i.e. a pointer to a table of void * pointers (ops) that will be filled.
<br/>
<i>num_ops</i> The maximum number of operations to dequeue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually dequeued. (This is the number of entries copied into the ops array.)</p>
<p>Definition at line <b>762</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_dequeue_dec_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_dec_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Dequeue a burst of processed decode operations from a queue of the device. This functions returns only the current contents of the queue, and does not block until @ num_ops is available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array where operations will be dequeued to. Must have at least num_ops entries ie. A pointer to a table of void * pointers (ops) that will be filled.
<br/>
<i>num_ops</i> The maximum number of operations to dequeue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually dequeued (this is the number of entries copied into the ops array).</p>
<p>Definition at line <b>798</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_dequeue_ldpc_enc_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_enc_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Dequeue a burst of processed encode operations from a queue of the device. This functions returns only the current contents of the queue, and does not block until @ num_ops is available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array where operations will be dequeued to. Must have at least num_ops entries
<br/>
<i>num_ops</i> The maximum number of operations to dequeue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually dequeued (this is the number of entries copied into the ops array).</p>
<p>Definition at line <b>833</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_dequeue_ldpc_dec_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_dec_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Dequeue a burst of processed decode operations from a queue of the device. This functions returns only the current contents of the queue, and does not block until @ num_ops is available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array where operations will be dequeued to. Must have at least num_ops entries
<br/>
<i>num_ops</i> The maximum number of operations to dequeue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually dequeued (this is the number of entries copied into the ops array).</p>
<p>Definition at line <b>867</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_dequeue_fft_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_fft_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Dequeue a burst of FFT operations from a queue of the device. This functions returns only the current contents of the queue, and does not block until @ num_ops is available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array where operations will be dequeued to. Must have at least num_ops entries
<br/>
<i>num_ops</i> The maximum number of operations to dequeue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually dequeued (this is the number of entries copied into the ops array).</p>
<p>Definition at line <b>901</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t rte_bbdev_dequeue_mldts_ops (uint16_t dev_id, uint16_t queue_id, struct <b>rte_bbdev_mldts_op</b> ** ops, uint16_t num_ops) [inline], [static]</h3>
<p>Dequeue a burst of MLDTS operations from a queue of the device. This functions returns only the current contents of the queue, and does not block until num_ops is available. This function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>ops</i> Pointer array where operations will be dequeued to. Must have at least num_ops entries
<br/>
<i>num_ops</i> The maximum number of operations to dequeue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually dequeued (this is the number of entries copied into the ops array).</p>
<p>Definition at line <b>935</b> of file <b>rte_bbdev.h</b>.</p> <h3>int rte_bbdev_callback_register (uint16_t dev_id, enum <b>rte_bbdev_event_type</b> event, <b>rte_bbdev_cb_fn</b> cb_fn, void * cb_arg)</h3>
<p>Register a callback function for specific device id. Multiple callbacks can be added and will be called in the order they are added when an event is triggered. Callbacks are called in a separate thread created by the DPDK EAL.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device id.
<br/>
<i>event</i> The event that the callback will be registered for.
<br/>
<i>cb_fn</i> User supplied callback function to be called.
<br/>
<i>cb_arg</i> Pointer to parameter that will be passed to the callback.</p>
<p><b>Returns</b></p>
<p>Zero on success, negative value on failure.</p> <h3>int rte_bbdev_callback_unregister (uint16_t dev_id, enum <b>rte_bbdev_event_type</b> event, <b>rte_bbdev_cb_fn</b> cb_fn, void * cb_arg)</h3>
<p>Unregister a callback function for specific device id.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.
<br/>
<i>event</i> The event that the callback will be unregistered for.
<br/>
<i>cb_fn</i> User supplied callback function to be unregistered.
<br/>
<i>cb_arg</i> Pointer to the parameter supplied when registering the callback. (void *)-1 means to remove all registered callbacks with the specified function address.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>EINVAL if invalid parameter pointer is provided</li> <li>EAGAIN if the provided callback pointer does not exist</li>
</ul> <h3>int rte_bbdev_queue_intr_enable (uint16_t dev_id, uint16_t queue_id)</h3>
<p>Enable a one-shot interrupt on the next operation enqueued to a particular queue. The interrupt will be triggered when the operation is ready to be dequeued. To handle the interrupt, an epoll file descriptor must be registered using <b>rte_bbdev_queue_intr_ctl()</b>, and then an application thread/lcore can wait for the interrupt using <b>rte_epoll_wait()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.
<br/>
<i>queue_id</i> The index of the queue.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>negative value on failure - as returned from PMD</li>
</ul> <h3>int rte_bbdev_queue_intr_disable (uint16_t dev_id, uint16_t queue_id)</h3>
<p>Disable a one-shot interrupt on the next operation enqueued to a particular queue (if it has been enabled).</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.
<br/>
<i>queue_id</i> The index of the queue.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>negative value on failure - as returned from PMD</li>
</ul> <h3>int rte_bbdev_queue_intr_ctl (uint16_t dev_id, uint16_t queue_id, int epfd, int op, void * data)</h3>
<p>Control interface for per-queue interrupts.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.
<br/>
<i>queue_id</i> The index of the queue.
<br/>
<i>epfd</i> Epoll file descriptor that will be associated with the interrupt source. If the special value RTE_EPOLL_PER_THREAD is provided, a per thread epoll file descriptor created by the EAL is used (RTE_EPOLL_PER_THREAD can also be used when calling <b>rte_epoll_wait()</b>).
<br/>
<i>op</i> The operation be performed for the vector.RTE_INTR_EVENT_ADD or RTE_INTR_EVENT_DEL.
<br/>
<i>data</i> User context, that will be returned in the epdata.data field of the <b>rte_epoll_event</b> structure filled in by <b>rte_epoll_wait()</b>.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>ENOTSUP if interrupts are not supported by the identified device</li> <li>negative value on failure - as returned from PMD</li>
</ul> <h3>const char * rte_bbdev_device_status_str (enum <b>rte_bbdev_device_status</b> status)</h3>
<p>Convert device status from enum to string.</p>

<p><b>Parameters</b></p>
<p><i>status</i> Device status as enum.</p>
<p><b>Returns</b></p>
<p>Device status as string or NULL if invalid.</p> <h3>const char * rte_bbdev_enqueue_status_str (enum <b>rte_bbdev_enqueue_status</b> status)</h3>
<p>Convert queue status from enum to string.</p>

<p><b>Parameters</b></p>
<p><i>status</i> Queue status as enum.</p>
<p><b>Returns</b></p>
<p>Queue status as string or NULL if op_type is invalid.</p> <h3>__rte_experimental int rte_bbdev_queue_ops_dump (uint16_t dev_id, uint16_t queue_index, FILE * file)</h3>
<p>Dump operations info from device to a file. This API is used for debugging provided input operations, not a dataplane API.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The device identifier.
<br/>
<i>queue_index</i> Index of queue.
<br/>
<i>file</i> A pointer to a file for output.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>ENOTSUP if interrupts are not supported by the identified device</li> <li>negative value on failure - as returned from PMD</li>
</ul> <h3>__rte_experimental char * rte_bbdev_ops_param_string (void * op, enum <b>rte_bbdev_op_type</b> op_type, char * str, uint32_t len)</h3>
<p>String of parameters related to the parameters of an operation of a given type.</p>

<p><b>Parameters</b></p>
<p><i>op</i> Pointer to an operation.
<br/>
<i>op_type</i> Operation type enum.
<br/>
<i>str</i> String being describing the operations.
<br/>
<i>len</i> Size of the string buffer.</p>
<p><b>Returns</b></p>
<p>String describing the provided operation.</p> <h3>__rte_experimental void rte_bbdev_ops_trace (void * op, enum <b>rte_bbdev_op_type</b> op_type)</h3>
<p>Add a trace with detail of operation.</p>

<p><b>Parameters</b></p>
<p><i>op</i> Pointer to an operation.
<br/>
<i>op_type</i> Operation type enum.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
