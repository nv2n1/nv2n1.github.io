---
title: "rte_bbdev_driver_info(3)"
name: "rte_bbdev_driver_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_driver_info/"
description: "rte_bbdev_driver_info"
---

<p>rte_bbdev_driver_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev.h&gt;</code></pre><h3>Data Fields</h3><p>const char * driver_name unsigned int max_num_queues unsigned int num_queues [RTE_BBDEV_OP_TYPE_SIZE_MAX] unsigned int queue_priority [RTE_BBDEV_OP_TYPE_SIZE_MAX] uint32_t queue_size_lim bool hardware_accelerated uint8_t max_dl_queue_priority uint8_t max_ul_queue_priority bool queue_intr_supported enum rte_bbdev_device_status device_status uint32_t harq_buffer_size uint16_t min_alignment uint8_t data_endianness struct rte_bbdev_queue_conf default_queue_conf const struct rte_bbdev_op_cap * capabilities enum rte_cpu_flag_t * cpu_flag_reqs uint16_t * fft_window_width</p><h2>Detailed Description</h2>
<p>Device information supplied by the device's driver</p>
<p>Definition at line <b>322</b> of file <b>rte_bbdev.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* driver_name</h3>
<p>Driver name</p>
<p>Definition at line <b>324</b> of file <b>rte_bbdev.h</b>.</p> <h3>unsigned int max_num_queues</h3>
<p>Maximum number of queues supported by the device</p>
<p>Definition at line <b>327</b> of file <b>rte_bbdev.h</b>.</p> <h3>unsigned int num_queues[RTE_BBDEV_OP_TYPE_SIZE_MAX]</h3>
<p>Maximum number of queues supported per operation type</p>
<p>Definition at line <b>329</b> of file <b>rte_bbdev.h</b>.</p> <h3>unsigned int queue_priority[RTE_BBDEV_OP_TYPE_SIZE_MAX]</h3>
<p>Priority level supported per operation type</p>
<p>Definition at line <b>331</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint32_t queue_size_lim</h3>
<p>Queue size limit (queue size must also be power of 2)</p>
<p>Definition at line <b>333</b> of file <b>rte_bbdev.h</b>.</p> <h3>bool hardware_accelerated</h3>
<p>Set if device off-loads operation to hardware</p>
<p>Definition at line <b>335</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint8_t max_dl_queue_priority</h3>
<p>Max value supported by queue priority for DL</p>
<p>Definition at line <b>337</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint8_t max_ul_queue_priority</h3>
<p>Max value supported by queue priority for UL</p>
<p>Definition at line <b>339</b> of file <b>rte_bbdev.h</b>.</p> <h3>bool queue_intr_supported</h3>
<p>Set if device supports per-queue interrupts</p>
<p>Definition at line <b>341</b> of file <b>rte_bbdev.h</b>.</p> <h3>enum <b>rte_bbdev_device_status</b> device_status</h3>
<p>Device Status</p>
<p>Definition at line <b>343</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint32_t harq_buffer_size</h3>
<p>HARQ memory available in kB</p>
<p>Definition at line <b>345</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t min_alignment</h3>
<p>Minimum alignment of buffers, in bytes</p>
<p>Definition at line <b>347</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint8_t data_endianness</h3>
<p>Byte endianness (RTE_BIG_ENDIAN/RTE_LITTLE_ENDIAN) supported for input/output data</p>
<p>Definition at line <b>351</b> of file <b>rte_bbdev.h</b>.</p> <h3>struct <b>rte_bbdev_queue_conf</b> default_queue_conf</h3>
<p>Default queue configuration used if none is supplied</p>
<p>Definition at line <b>353</b> of file <b>rte_bbdev.h</b>.</p> <h3>const struct <b>rte_bbdev_op_cap</b>* capabilities</h3>
<p>Device operation capabilities</p>
<p>Definition at line <b>355</b> of file <b>rte_bbdev.h</b>.</p> <h3>enum rte_cpu_flag_t* cpu_flag_reqs</h3>
<p>Device cpu_flag requirements</p>
<p>Definition at line <b>357</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint16_t* fft_window_width</h3>
<p>FFT windowing width for 2048 FFT - size defined in capability.</p>
<p>Definition at line <b>359</b> of file <b>rte_bbdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
