---
title: "rte_vhost_get_negotiated_protocol_features(3)"
name: "rte_vhost_get_negotiated_protocol_features"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vhost_get_negotiated_protocol_features/"
description: "rte_vhost.h"
---

<p>rte_vhost.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;sys/eventfd.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_memory.h&gt;
#include &lt;rte_mempool.h&gt;
#include &lt;linux/vhost.h&gt;
#include &lt;linux/virtio_ring.h&gt;
#include &lt;linux/virtio_net.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_vhost_mem_region struct rte_vhost_memory struct rte_vhost_user_extern_ops struct rte_vhost_device_ops struct rte_vhost_power_monitor_cond struct rte_vhost_stat struct rte_vhost_stat_name</p><h3>Macros</h3><pre><code>#define VHOST_USER_PROTOCOL_F_MQ 0
#define VHOST_USER_F_PROTOCOL_FEATURES 30
#define RTE_VHOST_STATS_NAME_SIZE 64</code></pre><h3>Typedefs</h3><pre><code>typedef enum rte_vhost_msg_result(* rte_vhost_msg_handle) (int vid, void *msg)</code></pre><h3>Enumerations</h3><p>enum rte_vhost_msg_result</p><h3>Functions</h3><pre><code>static __rte_always_inline uint64_t rte_vhost_va_from_guest_pa (struct rte_vhost_memory *mem, uint64_t gpa, uint64_t *len)
void rte_vhost_log_write (int vid, uint64_t addr, uint64_t len)
void rte_vhost_log_used_vring (int vid, uint16_t vring_idx, uint64_t offset, uint64_t len)
__rte_experimental void rte_vhost_notify_guest (int vid, uint16_t queue_id)
int rte_vhost_driver_register (const char *path, uint64_t flags)
int rte_vhost_driver_attach_vdpa_device (const char *path, struct rte_vdpa_device *dev)
int rte_vhost_driver_detach_vdpa_device (const char *path)
struct rte_vdpa_device * rte_vhost_driver_get_vdpa_device (const char *path)
int rte_vhost_driver_get_vdpa_dev_type (const char *path, uint32_t *type)
int rte_vhost_driver_set_features (const char *path, uint64_t features)
int rte_vhost_driver_enable_features (const char *path, uint64_t features)
int rte_vhost_driver_disable_features (const char *path, uint64_t features)
int rte_vhost_driver_get_features (const char *path, uint64_t *features)
int rte_vhost_driver_set_protocol_features (const char *path, uint64_t protocol_features)
int rte_vhost_driver_get_protocol_features (const char *path, uint64_t *protocol_features)
int rte_vhost_driver_get_queue_num (const char *path, uint32_t *queue_num)
int rte_vhost_driver_set_max_queue_num (const char *path, uint32_t max_queue_pairs)
int rte_vhost_get_negotiated_features (int vid, uint64_t *features)
int rte_vhost_get_negotiated_protocol_features (int vid, uint64_t *protocol_features)
int rte_vhost_driver_start (const char *path)
int rte_vhost_get_mtu (int vid, uint16_t *mtu)
int rte_vhost_get_numa_node (int vid)
uint16_t rte_vhost_get_vring_num (int vid)
int rte_vhost_get_ifname (int vid, char *buf, size_t len)
uint16_t rte_vhost_avail_entries (int vid, uint16_t queue_id)
uint16_t rte_vhost_enqueue_burst (int vid, uint16_t queue_id, struct rte_mbuf **pkts, uint16_t count)
uint16_t rte_vhost_dequeue_burst (int vid, uint16_t queue_id, struct rte_mempool *mbuf_pool, struct rte_mbuf **pkts, uint16_t count)
int rte_vhost_get_mem_table (int vid, struct rte_vhost_memory **mem)
int rte_vhost_get_vhost_vring (int vid, uint16_t vring_idx, struct rte_vhost_vring *vring)
int rte_vhost_get_vhost_ring_inflight (int vid, uint16_t vring_idx, struct rte_vhost_ring_inflight *vring)
int rte_vhost_set_inflight_desc_split (int vid, uint16_t vring_idx, uint16_t idx)
int rte_vhost_set_inflight_desc_packed (int vid, uint16_t vring_idx, uint16_t head, uint16_t last, uint16_t *inflight_entry)
int rte_vhost_set_last_inflight_io_split (int vid, uint16_t vring_idx, uint16_t idx)
int rte_vhost_set_last_inflight_io_packed (int vid, uint16_t vring_idx, uint16_t head)
int rte_vhost_clr_inflight_desc_split (int vid, uint16_t vring_idx, uint16_t last_used_idx, uint16_t idx)
int rte_vhost_clr_inflight_desc_packed (int vid, uint16_t vring_idx, uint16_t head)
int rte_vhost_vring_call (int vid, uint16_t vring_idx)
int rte_vhost_vring_call_nonblock (int vid, uint16_t vring_idx)
uint32_t rte_vhost_rx_queue_count (int vid, uint16_t qid)
int rte_vhost_get_monitor_addr (int vid, uint16_t queue_id, struct rte_vhost_power_monitor_cond *pmc)
int rte_vhost_get_log_base (int vid, uint64_t *log_base, uint64_t *log_size)
int rte_vhost_get_vring_base (int vid, uint16_t queue_id, uint16_t *last_avail_idx, uint16_t *last_used_idx)
int rte_vhost_get_vring_base_from_inflight (int vid, uint16_t queue_id, uint16_t *last_avail_idx, uint16_t *last_used_idx)
int rte_vhost_set_vring_base (int vid, uint16_t queue_id, uint16_t last_avail_idx, uint16_t last_used_idx)
int rte_vhost_extern_callback_register (int vid, struct rte_vhost_user_extern_ops const *const ops, void *ctx)
struct rte_vdpa_device * rte_vhost_get_vdpa_device (int vid)
int rte_vhost_backend_config_change (int vid, bool need_reply)
int rte_vhost_vring_stats_get_names (int vid, uint16_t queue_id, struct rte_vhost_stat_name *name, unsigned int size)
int rte_vhost_vring_stats_get (int vid, uint16_t queue_id, struct rte_vhost_stat *stats, unsigned int n)
int rte_vhost_vring_stats_reset (int vid, uint16_t queue_id)</code></pre><h2>Detailed Description</h2>
<p>Interface to vhost-user</p>
<p>Definition in file <b>rte_vhost.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define VHOST_USER_PROTOCOL_F_MQ 0</h3>
<p>Protocol features.</p>
<p>Definition at line <b>65</b> of file <b>rte_vhost.h</b>.</p> <h3>#define VHOST_USER_F_PROTOCOL_FEATURES 30</h3>
<p>Indicate whether protocol features negotiation is supported.</p>
<p>Definition at line <b>118</b> of file <b>rte_vhost.h</b>.</p> <h3>#define RTE_VHOST_STATS_NAME_SIZE 64</h3>
<p>Maximum name length for the statistics counters</p>
<p>Definition at line <b>337</b> of file <b>rte_vhost.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> enum <b>rte_vhost_msg_result</b>(* rte_vhost_msg_handle) (int vid, void *msg)</h3>
<p>Function prototype for the vhost backend to handle specific vhost user messages.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device id
<br/>
<i>msg</i> Message pointer.</p>
<p><b>Returns</b></p>
<p>RTE_VHOST_MSG_RESULT_OK on success, RTE_VHOST_MSG_RESULT_REPLY on success with reply, RTE_VHOST_MSG_RESULT_ERR on failure, RTE_VHOST_MSG_RESULT_NOT_HANDLED if message was not handled.</p>
<p>Definition at line <b>1</b> of file <b>rte_vhost.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_vhost_msg_result</b></h3>
<p>Possible results of the vhost user message handling callbacks</p>
<p>Definition at line <b>237</b> of file <b>rte_vhost.h</b>.</p> <h2>Function Documentation</h2> <h3><b>__rte_always_inline</b> uint64_t rte_vhost_va_from_guest_pa (struct <b>rte_vhost_memory</b> * mem, uint64_t gpa, uint64_t * len) [static]</h3>
<p>Convert guest physical address to host virtual address</p>

<p><b>Parameters</b></p>
<p><i>mem</i> the guest memory regions
<br/>
<i>gpa</i> the guest physical address for querying
<br/>
<i>len</i> the size of the requested area to map, updated with actual size mapped</p>
<p><b>Returns</b></p>
<p>the host virtual address on success, 0 on failure</p>
<p>Definition at line <b>375</b> of file <b>rte_vhost.h</b>.</p> <h3>void rte_vhost_log_write (int vid, uint64_t addr, uint64_t len)</h3>
<p>Log the memory write start with given address.</p>

<p>This function only need be invoked when the live migration starts. Therefore, we won't need call it at all in the most of time. For making the performance impact be minimum, it's suggested to do a check before calling it:</p>

<pre>   if (unlikely(RTE_VHOST_NEED_LOG(features)))
           rte_vhost_log_write(vid, addr, len);
</pre>
<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>addr</i> the starting address for write (in guest physical address space)
<br/>
<i>len</i> the length to write</p> <h3>void rte_vhost_log_used_vring (int vid, uint16_t vring_idx, uint64_t offset, uint64_t len)</h3>
<p>Log the used ring update start at given offset.</p>

<p>Same as rte_vhost_log_write, it's suggested to do a check before calling it:</p>

<pre>   if (unlikely(RTE_VHOST_NEED_LOG(features)))
           rte_vhost_log_used_vring(vid, vring_idx, offset, len);
</pre>
<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> the vring index
<br/>
<i>offset</i> the offset inside the used ring
<br/>
<i>len</i> the length to write</p> <h3>__rte_experimental void rte_vhost_notify_guest (int vid, uint16_t queue_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice.</p>
<p>Inject the offloaded interrupt into the vhost device's queue.</p>
<p><b>See also</b></p>
<p>guest_notify vhost device operation</p>
<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> virtio queue index</p> <h3>int rte_vhost_driver_register (const char * path, uint64_t flags)</h3>
<p>Register vhost driver. path could be different for multiple instance support.</p> <h3>int rte_vhost_driver_attach_vdpa_device (const char * path, struct rte_vdpa_device * dev)</h3>
<p>Set the vdpa device id, enforce single connection per socket</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path
<br/>
<i>dev</i> vDPA device pointer</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_driver_detach_vdpa_device (const char * path)</h3>
<p>Unset the vdpa device id</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>struct rte_vdpa_device * rte_vhost_driver_get_vdpa_device (const char * path)</h3>
<p>Get the device id</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path</p>
<p><b>Returns</b></p>
<p>vDPA device pointer, NULL on failure</p> <h3>int rte_vhost_driver_get_vdpa_dev_type (const char * path, uint32_t * type)</h3>
<p>Get the device type of the vdpa device.</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path
<br/>
<i>type</i> the device type of the vdpa device</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_driver_set_features (const char * path, uint64_t features)</h3>
<p>Set the feature bits the vhost-user driver supports.</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path
<br/>
<i>features</i> Supported features</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_driver_enable_features (const char * path, uint64_t features)</h3>
<p>Enable vhost-user driver features.</p>

<p>Note that</p>
<ul> <li>the param features should be a subset of the feature bits provided by <b>rte_vhost_driver_set_features()</b>.</li> <li>it must be invoked before vhost-user negotiation starts.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path
<br/>
<i>features</i> Features to enable</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_driver_disable_features (const char * path, uint64_t features)</h3>
<p>Disable vhost-user driver features.</p>

<p>The two notes at <b>rte_vhost_driver_enable_features()</b> also apply here.</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path
<br/>
<i>features</i> Features to disable</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_driver_get_features (const char * path, uint64_t * features)</h3>
<p>Get the feature bits before feature negotiation.</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path
<br/>
<i>features</i> A pointer to store the queried feature bits</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_driver_set_protocol_features (const char * path, uint64_t protocol_features)</h3>
<p>Set the protocol feature bits before feature negotiation.</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path
<br/>
<i>protocol_features</i> Supported protocol features</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_driver_get_protocol_features (const char * path, uint64_t * protocol_features)</h3>
<p>Get the protocol feature bits before feature negotiation.</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path
<br/>
<i>protocol_features</i> A pointer to store the queried protocol feature bits</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_driver_get_queue_num (const char * path, uint32_t * queue_num)</h3>
<p>Get the queue number bits before feature negotiation.</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path
<br/>
<i>queue_num</i> A pointer to store the queried queue number bits</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_driver_set_max_queue_num (const char * path, uint32_t max_queue_pairs)</h3>
<p>Set the maximum number of queue pairs supported by the device. The value set is ignored for Vhost-user backends. It is only taken into account with VDUSE backends.</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path
<br/>
<i>max_queue_pairs</i> The maximum number of queue pairs</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_get_negotiated_features (int vid, uint64_t * features)</h3>
<p>Get the feature bits after negotiation</p>

<p><b>Parameters</b></p>
<p><i>vid</i> Vhost device ID
<br/>
<i>features</i> A pointer to store the queried feature bits</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_get_negotiated_protocol_features (int vid, uint64_t * protocol_features)</h3>
<p>Get the protocol feature bits after negotiation</p>

<p><b>Parameters</b></p>
<p><i>vid</i> Vhost device ID
<br/>
<i>protocol_features</i> A pointer to store the queried protocol feature bits</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_driver_start (const char * path)</h3>
<p>Start the vhost-user driver.</p>

<p>This function triggers the vhost-user negotiation.</p>

<p><b>Parameters</b></p>
<p><i>path</i> The vhost-user socket file path</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_get_mtu (int vid, uint16_t * mtu)</h3>
<p>Get the MTU value of the device if set in QEMU.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> virtio-net device ID
<br/>
<i>mtu</i> The variable to store the MTU value</p>
<p><b>Returns</b></p>
<p>0: success -EAGAIN: device not yet started -ENOTSUP: device does not support MTU feature</p> <h3>int rte_vhost_get_numa_node (int vid)</h3>
<p>Get the numa node from which the virtio net device's memory is allocated.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID</p>
<p><b>Returns</b></p>
<p>The numa node, -1 on failure</p> <h3>uint16_t rte_vhost_get_vring_num (int vid)</h3>
<p>Get the number of vrings the device supports.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID</p>
<p><b>Returns</b></p>
<p>The number of vrings, 0 on failure</p> <h3>int rte_vhost_get_ifname (int vid, char * buf, size_t len)</h3>
<p>Get the virtio net device's ifname, which is the vhost-user socket file path.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>buf</i> The buffer to stored the queried ifname
<br/>
<i>len</i> The length of buf</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>uint16_t rte_vhost_avail_entries (int vid, uint16_t queue_id)</h3>
<p>Get how many avail entries are left in the queue</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> virtio queue index</p>
<p><b>Returns</b></p>
<p>num of avail entries left</p> <h3>uint16_t rte_vhost_enqueue_burst (int vid, uint16_t queue_id, struct <b>rte_mbuf</b> ** pkts, uint16_t count)</h3>
<p>This function adds buffers to the virtio devices RX virtqueue. Buffers can be received from the physical port or from another virtual device. A packet count is returned to indicate the number of packets that were successfully added to the RX queue.</p>
<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> virtio queue index in mq case
<br/>
<i>pkts</i> array to contain packets to be enqueued
<br/>
<i>count</i> packets num to be enqueued</p>
<p><b>Returns</b></p>
<p>num of packets enqueued</p> <h3>uint16_t rte_vhost_dequeue_burst (int vid, uint16_t queue_id, struct <b>rte_mempool</b> * mbuf_pool, struct <b>rte_mbuf</b> ** pkts, uint16_t count)</h3>
<p>This function gets guest buffers from the virtio device TX virtqueue, construct host mbufs, copies guest buffer content to host mbufs and store them in pkts to be processed.</p>
<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> virtio queue index in mq case
<br/>
<i>mbuf_pool</i> mbuf_pool where host mbuf is allocated.
<br/>
<i>pkts</i> array to contain packets to be dequeued
<br/>
<i>count</i> packets num to be dequeued</p>
<p><b>Returns</b></p>
<p>num of packets dequeued</p> <h3>int rte_vhost_get_mem_table (int vid, struct <b>rte_vhost_memory</b> ** mem)</h3>
<p>Get guest mem table: a list of memory regions.</p>

<p>An rte_vhost_vhost_memory object will be allocated internally, to hold the guest memory regions. Application should free it at destroy_device() callback.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>mem</i> To store the returned mem regions</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_get_vhost_vring (int vid, uint16_t vring_idx, struct rte_vhost_vring * vring)</h3>
<p>Get guest vring info, including the vring address, vring size, etc.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> vring index
<br/>
<i>vring</i> the structure to hold the requested vring info</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_get_vhost_ring_inflight (int vid, uint16_t vring_idx, struct rte_vhost_ring_inflight * vring)</h3>
<p>Get guest inflight vring info, including inflight ring and resubmit list.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> vring index
<br/>
<i>vring</i> the structure to hold the requested inflight vring info</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_set_inflight_desc_split (int vid, uint16_t vring_idx, uint16_t idx)</h3>
<p>Set split inflight descriptor.</p>

<p>This function save descriptors that has been consumed in available ring</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> vring index
<br/>
<i>idx</i> inflight entry index</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_set_inflight_desc_packed (int vid, uint16_t vring_idx, uint16_t head, uint16_t last, uint16_t * inflight_entry)</h3>
<p>Set packed inflight descriptor and get corresponding inflight entry</p>

<p>This function save descriptors that has been consumed</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> vring index
<br/>
<i>head</i> head of descriptors
<br/>
<i>last</i> last of descriptors
<br/>
<i>inflight_entry</i> corresponding inflight entry</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_set_last_inflight_io_split (int vid, uint16_t vring_idx, uint16_t idx)</h3>
<p>Save the head of list that the last batch of used descriptors.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> vring index
<br/>
<i>idx</i> descriptor entry index</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_set_last_inflight_io_packed (int vid, uint16_t vring_idx, uint16_t head)</h3>
<p>Update the inflight free_head, used_idx and used_wrap_counter.</p>

<p>This function will update status first before updating descriptors to used</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> vring index
<br/>
<i>head</i> head of descriptors</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_clr_inflight_desc_split (int vid, uint16_t vring_idx, uint16_t last_used_idx, uint16_t idx)</h3>
<p>Clear the split inflight status.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> vring index
<br/>
<i>last_used_idx</i> last used idx of used ring
<br/>
<i>idx</i> inflight entry index</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_clr_inflight_desc_packed (int vid, uint16_t vring_idx, uint16_t head)</h3>
<p>Clear the packed inflight status.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> vring index
<br/>
<i>head</i> inflight entry index</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_vring_call (int vid, uint16_t vring_idx)</h3>
<p>Notify the guest that used descriptors have been added to the vring. This function acts as a memory barrier.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> vring index</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_vring_call_nonblock (int vid, uint16_t vring_idx)</h3>
<p>Notify the guest that used descriptors have been added to the vring. This function acts as a memory barrier. This function will return -EAGAIN when vq's access lock is held by other thread, user should try again later.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>vring_idx</i> vring index</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure, -EAGAIN for another retry</p> <h3>uint32_t rte_vhost_rx_queue_count (int vid, uint16_t qid)</h3>
<p>Get vhost RX queue avail count.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>qid</i> virtio queue index in mq case</p>
<p><b>Returns</b></p>
<p>num of desc available</p> <h3>int rte_vhost_get_monitor_addr (int vid, uint16_t queue_id, struct <b>rte_vhost_power_monitor_cond</b> * pmc)</h3>
<p>Get power monitor address of the vhost device</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> vhost queue ID
<br/>
<i>pmc</i> power monitor condition</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_get_log_base (int vid, uint64_t * log_base, uint64_t * log_size)</h3>
<p>Get log base and log size of the vhost device</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>log_base</i> vhost log base
<br/>
<i>log_size</i> vhost log size</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_get_vring_base (int vid, uint16_t queue_id, uint16_t * last_avail_idx, uint16_t * last_used_idx)</h3>
<p>Get last_avail/used_idx of the vhost virtqueue</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> vhost queue index
<br/>
<i>last_avail_idx</i> vhost last_avail_idx to get
<br/>
<i>last_used_idx</i> vhost last_used_idx to get</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_get_vring_base_from_inflight (int vid, uint16_t queue_id, uint16_t * last_avail_idx, uint16_t * last_used_idx)</h3>
<p>Get last_avail/last_used of the vhost virtqueue</p>

<p>This function is designed for the reconnection and it's specific for the packed ring as we can get the two parameters from the inflight queueregion</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> vhost queue index
<br/>
<i>last_avail_idx</i> vhost last_avail_idx to get
<br/>
<i>last_used_idx</i> vhost last_used_idx to get</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_set_vring_base (int vid, uint16_t queue_id, uint16_t last_avail_idx, uint16_t last_used_idx)</h3>
<p>Set last_avail/used_idx of the vhost virtqueue</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> vhost queue index
<br/>
<i>last_avail_idx</i> last_avail_idx to set
<br/>
<i>last_used_idx</i> last_used_idx to set</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vhost_extern_callback_register (int vid, struct <b>rte_vhost_user_extern_ops</b> const *const ops, void * ctx)</h3>
<p>Register external message handling callbacks</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>ops</i> virtio external callbacks to register
<br/>
<i>ctx</i> additional context passed to the callbacks</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>struct rte_vdpa_device * rte_vhost_get_vdpa_device (int vid)</h3>
<p>Get vdpa device id for vhost device.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device id</p>
<p><b>Returns</b></p>
<p>vDPA device pointer on success, NULL on failure</p> <h3>int rte_vhost_backend_config_change (int vid, bool need_reply)</h3>
<p>Notify the guest that should get virtio configuration space from backend.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>need_reply</i> wait for the frontend response the status of this operation</p>
<p><b>Returns</b></p>
<p>0 on success, &lt; 0 on failure</p> <h3>int rte_vhost_vring_stats_get_names (int vid, uint16_t queue_id, struct <b>rte_vhost_stat_name</b> * name, unsigned int size)</h3>
<p>Retrieve names of statistics of a Vhost virtqueue.</p>

<p>There is an assumption that 'stat_names' and 'stats' arrays are matched by array index: stats_names[i].name =&gt; stats[i].value</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> vhost queue index
<br/>
<i>name</i> array of at least size elements to be filled. If set to NULL, the function returns the required number of elements.
<br/>
<i>size</i> The number of elements in stats_names array.</p>
<p><b>Returns</b></p> <ul> <li>Success if greater than 0 and lower or equal to <i>size</i>. The return value indicates the number of elements filled in the <i>names</i> array.</li> <li>Failure if greater than <i>size</i>. The return value indicates the number of elements the <i>names</i> array that should be given to succeed.</li> <li>Failure if lower than 0. The device ID or queue ID is invalid or</li>
</ul> <dl> 
<dt>•</dt> 
<dd>statistics collection is not enabled.</dd>
</dl> <h3>int rte_vhost_vring_stats_get (int vid, uint16_t queue_id, struct <b>rte_vhost_stat</b> * stats, unsigned int n)</h3>
<p>Retrieve statistics of a Vhost virtqueue.</p>

<p>There is an assumption that 'stat_names' and 'stats' arrays are matched by array index: stats_names[i].name =&gt; stats[i].value</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> vhost queue index
<br/>
<i>stats</i> A pointer to a table of structure of type <b>rte_vhost_stat</b> to be filled with virtqueue statistics ids and values.
<br/>
<i>n</i> The number of elements in stats array.</p>
<p><b>Returns</b></p> <ul> <li>Success if greater than 0 and lower or equal to <i>n</i>. The return value indicates the number of elements filled in the <i>stats</i> array.</li> <li>Failure if greater than <i>n</i>. The return value indicates the number of elements the <i>stats</i> array that should be given to succeed.</li> <li>Failure if lower than 0. The device ID or queue ID is invalid, or statistics collection is not enabled.</li>
</ul> <h3>int rte_vhost_vring_stats_reset (int vid, uint16_t queue_id)</h3>
<p>Reset statistics of a Vhost virtqueue.</p>

<p><b>Parameters</b></p>
<p><i>vid</i> vhost device ID
<br/>
<i>queue_id</i> vhost queue index</p>
<p><b>Returns</b></p> <ul> <li>Success if 0. Statistics have been reset.</li> <li>Failure if lower than 0. The device ID or queue ID is invalid, or statistics collection is not enabled.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
