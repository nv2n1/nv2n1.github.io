---
title: "RTE_CRYPTODEV_SCHEDULER_MAX_NB_WORKER_CORES(3)"
name: "rte_cryptodev_scheduler_max_nb_worker_cores"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cryptodev_scheduler_max_nb_worker_cores/"
description: "rte_cryptodev_scheduler.h"
---

<p>rte_cryptodev_scheduler.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include 'rte_cryptodev_scheduler_operations.h'</code></pre><h3>Data Structures</h3><p>struct rte_cryptodev_scheduler</p><h3>Macros</h3><pre><code>#define RTE_CRYPTODEV_SCHEDULER_MAX_NB_WORKERS (8)
#define RTE_CRYPTODEV_SCHEDULER_MAX_NB_WORKER_CORES (RTE_MAX_LCORE - 1)
#define SCHEDULER_MODE_NAME_ROUND_ROBIN round-robin
#define SCHEDULER_MODE_NAME_PKT_SIZE_DISTR packet-size-distr
#define SCHEDULER_MODE_NAME_FAIL_OVER fail-over
#define SCHEDULER_MODE_NAME_MULTI_CORE multi-core
#define RTE_CRYPTODEV_SCHEDULER_PARAM_THRES 'threshold'</code></pre><h3>Enumerations</h3><p>enum rte_cryptodev_scheduler_mode { } enum rte_cryptodev_schedule_option_type</p><h3>Functions</h3><pre><code>int rte_cryptodev_scheduler_load_user_scheduler (uint8_t scheduler_id, struct rte_cryptodev_scheduler *scheduler)
int rte_cryptodev_scheduler_worker_attach (uint8_t scheduler_id, uint8_t worker_id)
int rte_cryptodev_scheduler_worker_detach (uint8_t scheduler_id, uint8_t worker_id)
int rte_cryptodev_scheduler_mode_set (uint8_t scheduler_id, enum rte_cryptodev_scheduler_mode mode)
enum rte_cryptodev_scheduler_mode rte_cryptodev_scheduler_mode_get (uint8_t scheduler_id)
int rte_cryptodev_scheduler_ordering_set (uint8_t scheduler_id, uint32_t enable_reorder)
int rte_cryptodev_scheduler_ordering_get (uint8_t scheduler_id)
int rte_cryptodev_scheduler_workers_get (uint8_t scheduler_id, uint8_t *workers)
int rte_cryptodev_scheduler_option_set (uint8_t scheduler_id, enum rte_cryptodev_schedule_option_type option_type, void *option)
int rte_cryptodev_scheduler_option_get (uint8_t scheduler_id, enum rte_cryptodev_schedule_option_type option_type, void *option)</code></pre><h3>Variables</h3><p>struct rte_cryptodev_scheduler * crypto_scheduler_roundrobin struct rte_cryptodev_scheduler * crypto_scheduler_pkt_size_based_distr struct rte_cryptodev_scheduler * crypto_scheduler_failover struct rte_cryptodev_scheduler * crypto_scheduler_multicore</p><h2>Detailed Description</h2>
<p>RTE Cryptodev Scheduler Device</p>

<p>The RTE Cryptodev Scheduler Device allows the aggregation of multiple worker Cryptodevs into a single logical crypto device, and the scheduling the crypto operations to the workers based on the mode of the specified mode of operation specified and supported. This implementation supports 3 modes of operation: round robin, packet-size based, and fail-over.</p>
<p>Definition in file <b>rte_cryptodev_scheduler.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_CRYPTODEV_SCHEDULER_MAX_NB_WORKERS (8)</h3>
<p>Maximum number of bonding devices per device</p>
<p>Definition at line <b>29</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h3>#define RTE_CRYPTODEV_SCHEDULER_MAX_NB_WORKER_CORES (RTE_MAX_LCORE - 1)</h3>
<p>Maximum number of multi-core worker cores</p>
<p>Definition at line <b>33</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h3>#define SCHEDULER_MODE_NAME_ROUND_ROBIN round-robin</h3>
<p>Round-robin scheduling mode string</p>
<p>Definition at line <b>36</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h3>#define SCHEDULER_MODE_NAME_PKT_SIZE_DISTR packet-size-distr</h3>
<p>Packet-size based distribution scheduling mode string</p>
<p>Definition at line <b>38</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h3>#define SCHEDULER_MODE_NAME_FAIL_OVER fail-over</h3>
<p>Fail-over scheduling mode string</p>
<p>Definition at line <b>40</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h3>#define SCHEDULER_MODE_NAME_MULTI_CORE multi-core</h3>
<p>multi-core scheduling mode string</p>
<p>Definition at line <b>42</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h3>#define RTE_CRYPTODEV_SCHEDULER_PARAM_THRES 'threshold'</h3>
<p>Threshold option structure</p>
<p>Definition at line <b>79</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_cryptodev_scheduler_mode</b></h3>
<p>Crypto scheduler PMD operation modes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>CDEV_SCHED_MODE_USERDEFINED </i></b></dt> 
<dd>User defined mode</dd> 
<dt><b><i>CDEV_SCHED_MODE_ROUNDROBIN </i></b></dt> 
<dd>Round-robin mode</dd> 
<dt><b><i>CDEV_SCHED_MODE_PKT_SIZE_DISTR </i></b></dt> 
<dd>Packet-size based distribution mode</dd> 
<dt><b><i>CDEV_SCHED_MODE_FAILOVER </i></b></dt> 
<dd>Fail-over mode</dd> 
<dt><b><i>CDEV_SCHED_MODE_MULTICORE </i></b></dt> 
<dd>multi-core mode</dd> 
<dt><b><i>CDEV_SCHED_MODE_COUNT </i></b></dt> 
<dd>number of modes</dd>
</dl>
<p>Definition at line <b>47</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h3>enum <b>rte_cryptodev_schedule_option_type</b></h3>
<p>Crypto scheduler option types</p>
<p>Definition at line <b>69</b> of file <b>rte_cryptodev_scheduler.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_cryptodev_scheduler_load_user_scheduler (uint8_t scheduler_id, struct <b>rte_cryptodev_scheduler</b> * scheduler)</h3>
<p>Load a user defined scheduler</p>

<p><b>Parameters</b></p>
<p><i>scheduler_id</i> The target scheduler device ID
<br/>
<i>scheduler</i> Pointer to the user defined scheduler</p>
<p><b>Returns</b></p> <ul> <li>0 if the scheduler is successfully loaded</li> <li>-ENOTSUP if the operation is not supported.</li> <li>-EBUSY if device is started.</li> <li>-EINVAL if input values are invalid.</li>
</ul> <h3>int rte_cryptodev_scheduler_worker_attach (uint8_t scheduler_id, uint8_t worker_id)</h3>
<p>Attach a crypto device to the scheduler</p>

<p><b>Parameters</b></p>
<p><i>scheduler_id</i> The target scheduler device ID
<br/>
<i>worker_id</i> Crypto device ID to be attached</p>
<p><b>Returns</b></p> <ul> <li>0 if the worker is attached.</li> <li>-ENOTSUP if the operation is not supported.</li> <li>-EBUSY if device is started.</li> <li>-ENOMEM if the scheduler's worker list is full.</li>
</ul> <h3>int rte_cryptodev_scheduler_worker_detach (uint8_t scheduler_id, uint8_t worker_id)</h3>
<p>Detach a crypto device from the scheduler</p>

<p><b>Parameters</b></p>
<p><i>scheduler_id</i> The target scheduler device ID
<br/>
<i>worker_id</i> Crypto device ID to be detached</p>
<p><b>Returns</b></p> <ul> <li>0 if the worker is detached.</li> <li>-ENOTSUP if the operation is not supported.</li> <li>-EBUSY if device is started.</li>
</ul> <h3>int rte_cryptodev_scheduler_mode_set (uint8_t scheduler_id, enum <b>rte_cryptodev_scheduler_mode</b> mode)</h3>
<p>Set the scheduling mode</p>

<p><b>Parameters</b></p>
<p><i>scheduler_id</i> The target scheduler device ID
<br/>
<i>mode</i> The scheduling mode</p>
<p><b>Returns</b></p> <ul> <li>0 if the mode is set.</li> <li>-ENOTSUP if the operation is not supported.</li> <li>-EBUSY if device is started.</li>
</ul> <h3>enum <b>rte_cryptodev_scheduler_mode</b> rte_cryptodev_scheduler_mode_get (uint8_t scheduler_id)</h3>
<p>Get the current scheduling mode</p>

<p><b>Parameters</b></p>
<p><i>scheduler_id</i> The target scheduler device ID</p>
<p><b>Returns</b></p>
<p>mode</p><ul> <li>non-negative enumerate value: the scheduling mode</li> <li>-ENOTSUP if the operation is not supported.</li>
</ul> <h3>int rte_cryptodev_scheduler_ordering_set (uint8_t scheduler_id, uint32_t enable_reorder)</h3>
<p>Set the crypto ops reordering feature on/off</p>

<p><b>Parameters</b></p>
<p><i>scheduler_id</i> The target scheduler device ID
<br/>
<i>enable_reorder</i> Set the crypto op reordering feature</p><ul> <li>0: disable reordering</li> <li>1: enable reordering</li>
</ul> <p><b>Returns</b></p> <ul> <li>0 if the ordering is set.</li> <li>-ENOTSUP if the operation is not supported.</li> <li>-EBUSY if device is started.</li>
</ul> <h3>int rte_cryptodev_scheduler_ordering_get (uint8_t scheduler_id)</h3>
<p>Get the current crypto ops reordering feature</p>

<p><b>Parameters</b></p>
<p><i>scheduler_id</i> The target scheduler device ID</p>
<p><b>Returns</b></p> <ul> <li>0 if reordering is disabled</li> <li>1 if reordering is enabled</li> <li>-ENOTSUP if the operation is not supported.</li>
</ul> <h3>int rte_cryptodev_scheduler_workers_get (uint8_t scheduler_id, uint8_t * workers)</h3>
<p>Get the attached workers' count and/or ID</p>

<p><b>Parameters</b></p>
<p><i>scheduler_id</i> The target scheduler device ID
<br/>
<i>workers</i> If successful, the function will write back all workers' device IDs to it. This parameter will either be an uint8_t array of RTE_CRYPTODEV_SCHEDULER_MAX_NB_WORKERS elements or NULL.</p>
<p><b>Returns</b></p> <ul> <li>non-negative number: the number of workers attached</li> <li>-ENOTSUP if the operation is not supported.</li>
</ul> <h3>int rte_cryptodev_scheduler_option_set (uint8_t scheduler_id, enum <b>rte_cryptodev_schedule_option_type</b> option_type, void * option)</h3>
<p>Set the mode specific option</p>

<p><b>Parameters</b></p>
<p><i>scheduler_id</i> The target scheduler device ID
<br/>
<i>option_type</i> The option type enumerate
<br/>
<i>option</i> The specific mode's option structure</p>
<p><b>Returns</b></p> <ul> <li>0 if successful</li> <li>negative integer if otherwise.</li>
</ul> <h3>int rte_cryptodev_scheduler_option_get (uint8_t scheduler_id, enum <b>rte_cryptodev_schedule_option_type</b> option_type, void * option)</h3>
<p>Set the mode specific option</p>

<p><b>Parameters</b></p>
<p><i>scheduler_id</i> The target scheduler device ID
<br/>
<i>option_type</i> The option type enumerate
<br/>
<i>option</i> If successful, the function will write back the current</p>
<p><b>Returns</b></p> <ul> <li>0 if successful</li> <li>negative integer if otherwise.</li>
</ul> <h2>Variable Documentation</h2> <h3>struct <b>rte_cryptodev_scheduler</b>* crypto_scheduler_roundrobin [extern]</h3>
<p>Round-robin mode scheduler</p> <h3>struct <b>rte_cryptodev_scheduler</b>* crypto_scheduler_pkt_size_based_distr [extern]</h3>
<p>Packet-size based distribution mode scheduler</p> <h3>struct <b>rte_cryptodev_scheduler</b>* crypto_scheduler_failover [extern]</h3>
<p>Fail-over mode scheduler</p> <h3>struct <b>rte_cryptodev_scheduler</b>* crypto_scheduler_multicore [extern]</h3>
<p>multi-core mode scheduler</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
