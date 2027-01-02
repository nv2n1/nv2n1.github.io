---
title: "rte_pdump_enable_bpf_by_deviceid(3)"
name: "rte_pdump_enable_bpf_by_deviceid"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdump_enable_bpf_by_deviceid/"
description: "rte_pdump.h"
---

<p>rte_pdump.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_bpf.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pdump_stats</p><h3>Functions</h3><pre><code>int rte_pdump_init (void)
int rte_pdump_uninit (void)
int rte_pdump_enable (uint16_t port, uint16_t queue, uint32_t flags, struct rte_ring *ring, struct rte_mempool *mp, void *filter)
int rte_pdump_enable_bpf (uint16_t port_id, uint16_t queue, uint32_t flags, uint32_t snaplen, struct rte_ring *ring, struct rte_mempool *mp, const struct rte_bpf_prm *prm)
int rte_pdump_disable (uint16_t port, uint16_t queue, uint32_t flags)
int rte_pdump_enable_by_deviceid (char *device_id, uint16_t queue, uint32_t flags, struct rte_ring *ring, struct rte_mempool *mp, void *filter)
int rte_pdump_enable_bpf_by_deviceid (const char *device_id, uint16_t queue, uint32_t flags, uint32_t snaplen, struct rte_ring *ring, struct rte_mempool *mp, const struct rte_bpf_prm *filter)
int rte_pdump_disable_by_deviceid (char *device_id, uint16_t queue, uint32_t flags)
int rte_pdump_stats (uint16_t port_id, struct rte_pdump_stats *stats)</code></pre><h2>Detailed Description</h2>
<p>RTE pdump</p>

<p>packet dump library to provide packet capturing support on dpdk.</p>
<p>Definition in file <b>rte_pdump.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_pdump_init (void )</h3>
<p>Initialize packet capturing handling</p>

<p>Register the IPC action for communication with target (primary) process.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error</p> <h3>int rte_pdump_uninit (void )</h3>
<p>Un initialize packet capturing handling</p>

<p>Unregister the IPC action for communication with target (primary) process.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error</p> <h3>int rte_pdump_enable (uint16_t port, uint16_t queue, uint32_t flags, struct <b>rte_ring</b> * ring, struct <b>rte_mempool</b> * mp, void * filter)</h3>
<p>Enables packet capturing on given port and queue.</p>

<p><b>Parameters</b></p>
<p><i>port</i> port on which packet capturing should be enabled.
<br/>
<i>queue</i> queue of a given port on which packet capturing should be enabled. users should pass on value UINT16_MAX to enable packet capturing on all queues of a given port.
<br/>
<i>flags</i> flags specifies RTE_PDUMP_FLAG_RX/RTE_PDUMP_FLAG_TX/RTE_PDUMP_FLAG_RXTX on which packet capturing should be enabled for a given port and queue.
<br/>
<i>ring</i> ring on which captured packets will be enqueued for user.
<br/>
<i>mp</i> mempool on to which original packets will be mirrored or duplicated.
<br/>
<i>filter</i> Unused should be NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error, rte_errno is set accordingly.</p> <h3>int rte_pdump_enable_bpf (uint16_t port_id, uint16_t queue, uint32_t flags, uint32_t snaplen, struct <b>rte_ring</b> * ring, struct <b>rte_mempool</b> * mp, const struct <b>rte_bpf_prm</b> * prm)</h3>
<p>Enables packet capturing on given port and queue with filtering.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The Ethernet port on which packet capturing should be enabled.
<br/>
<i>queue</i> The queue on the Ethernet port which packet capturing should be enabled. Pass UINT16_MAX to enable packet capturing on all queues of a given port.
<br/>
<i>flags</i> Pdump library flags that specify direction and packet format.
<br/>
<i>snaplen</i> The upper limit on bytes to copy. Passing UINT32_MAX means capture all the possible data.
<br/>
<i>ring</i> The ring on which captured packets will be enqueued for user.
<br/>
<i>mp</i> The mempool on to which original packets will be mirrored or duplicated.
<br/>
<i>prm</i> Use BPF program to run to filter packes (can be NULL)</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error, rte_errno is set accordingly.</p> <h3>int rte_pdump_disable (uint16_t port, uint16_t queue, uint32_t flags)</h3>
<p>Disables packet capturing on given port and queue.</p>

<p><b>Parameters</b></p>
<p><i>port</i> port on which packet capturing should be disabled.
<br/>
<i>queue</i> queue of a given port on which packet capturing should be disabled. users should pass on value UINT16_MAX to disable packet capturing on all queues of a given port.
<br/>
<i>flags</i> flags specifies RTE_PDUMP_FLAG_RX/RTE_PDUMP_FLAG_TX/RTE_PDUMP_FLAG_RXTX on which packet capturing should be enabled for a given port and queue.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error, rte_errno is set accordingly.</p> <h3>int rte_pdump_enable_by_deviceid (char * device_id, uint16_t queue, uint32_t flags, struct <b>rte_ring</b> * ring, struct <b>rte_mempool</b> * mp, void * filter)</h3>
<p>Enables packet capturing on given device id and queue. device_id can be name or pci address of device.</p>

<p><b>Parameters</b></p>
<p><i>device_id</i> device id on which packet capturing should be enabled.
<br/>
<i>queue</i> queue of a given device id on which packet capturing should be enabled. users should pass on value UINT16_MAX to enable packet capturing on all queues of a given device id.
<br/>
<i>flags</i> flags specifies RTE_PDUMP_FLAG_RX/RTE_PDUMP_FLAG_TX/RTE_PDUMP_FLAG_RXTX on which packet capturing should be enabled for a given port and queue.
<br/>
<i>ring</i> ring on which captured packets will be enqueued for user.
<br/>
<i>mp</i> mempool on to which original packets will be mirrored or duplicated.
<br/>
<i>filter</i> unused should be NULL</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error, rte_errno is set accordingly.</p> <h3>int rte_pdump_enable_bpf_by_deviceid (const char * device_id, uint16_t queue, uint32_t flags, uint32_t snaplen, struct <b>rte_ring</b> * ring, struct <b>rte_mempool</b> * mp, const struct <b>rte_bpf_prm</b> * filter)</h3>
<p>Enables packet capturing on given device id and queue with filtering. device_id can be name or pci address of device.</p>

<p><b>Parameters</b></p>
<p><i>device_id</i> device id on which packet capturing should be enabled.
<br/>
<i>queue</i> The queue on the Ethernet port which packet capturing should be enabled. Pass UINT16_MAX to enable packet capturing on all queues of a given port.
<br/>
<i>flags</i> Pdump library flags that specify direction and packet format.
<br/>
<i>snaplen</i> The upper limit on bytes to copy. Passing UINT32_MAX means capture all the possible data.
<br/>
<i>ring</i> The ring on which captured packets will be enqueued for user.
<br/>
<i>mp</i> The mempool on to which original packets will be mirrored or duplicated.
<br/>
<i>filter</i> Use BPF program to run to filter packes (can be NULL)</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error, rte_errno is set accordingly.</p> <h3>int rte_pdump_disable_by_deviceid (char * device_id, uint16_t queue, uint32_t flags)</h3>
<p>Disables packet capturing on given device_id and queue. device_id can be name or pci address of device.</p>

<p><b>Parameters</b></p>
<p><i>device_id</i> pci address or name of the device on which packet capturing should be disabled.
<br/>
<i>queue</i> queue of a given device on which packet capturing should be disabled. users should pass on value UINT16_MAX to disable packet capturing on all queues of a given device id.
<br/>
<i>flags</i> flags specifies RTE_PDUMP_FLAG_RX/RTE_PDUMP_FLAG_TX/RTE_PDUMP_FLAG_RXTX on which packet capturing should be enabled for a given port and queue.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error, rte_errno is set accordingly.</p> <h3>int rte_pdump_stats (uint16_t port_id, struct rte_pdump_stats * stats)</h3>
<p>Retrieve the packet capture statistics for a queue.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>stats</i> A pointer to structure of type <i></i><b>rte_pdump_stats</b><i></i><b> to be filled in.</b></p>
<p><b>Returns</b></p>
<p>Zero if successful. -1 on error and rte_errno is set.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
