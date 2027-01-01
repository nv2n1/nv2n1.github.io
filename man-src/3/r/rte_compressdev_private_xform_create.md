---
title: "rte_compressdev_private_xform_create(3)"
name: "rte_compressdev_private_xform_create"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_compressdev_private_xform_create/"
description: "rte_compressdev.h"
---

<p>rte_compressdev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include 'rte_comp.h'</code></pre><h3>Data Structures</h3><p>struct rte_param_log2_range struct rte_compressdev_capabilities struct rte_compressdev_info struct rte_compressdev_stats struct rte_compressdev_config</p><h3>Macros</h3><pre><code>#define RTE_COMP_END_OF_CAPABILITIES_LIST()
#define RTE_COMPDEV_FF_HW_ACCELERATED (1ULL &lt;&lt; 0)
#define RTE_COMPDEV_FF_CPU_SSE (1ULL &lt;&lt; 1)
#define RTE_COMPDEV_FF_CPU_AVX (1ULL &lt;&lt; 2)
#define RTE_COMPDEV_FF_CPU_AVX2 (1ULL &lt;&lt; 3)
#define RTE_COMPDEV_FF_CPU_AVX512 (1ULL &lt;&lt; 4)
#define RTE_COMPDEV_FF_CPU_NEON (1ULL &lt;&lt; 5)
#define RTE_COMPDEV_FF_OP_DONE_IN_DEQUEUE (1ULL &lt;&lt; 6)</code></pre><h3>Functions</h3><pre><code>const char * rte_compressdev_get_feature_name (uint64_t flag)
int rte_compressdev_get_dev_id (const char *name)
const char * rte_compressdev_name_get (uint8_t dev_id)
uint8_t rte_compressdev_count (void)
uint8_t rte_compressdev_devices_get (const char *driver_name, uint8_t *devices, uint8_t nb_devices)
int rte_compressdev_configure (uint8_t dev_id, struct rte_compressdev_config *config)
int rte_compressdev_start (uint8_t dev_id)
void rte_compressdev_stop (uint8_t dev_id)
int rte_compressdev_close (uint8_t dev_id)
int rte_compressdev_queue_pair_setup (uint8_t dev_id, uint16_t queue_pair_id, uint32_t max_inflight_ops, int socket_id)
uint16_t rte_compressdev_queue_pair_count (uint8_t dev_id)
int rte_compressdev_stats_get (uint8_t dev_id, struct rte_compressdev_stats *stats)
void rte_compressdev_stats_reset (uint8_t dev_id)
void rte_compressdev_info_get (uint8_t dev_id, struct rte_compressdev_info *dev_info)
uint16_t rte_compressdev_dequeue_burst (uint8_t dev_id, uint16_t qp_id, struct rte_comp_op **ops, uint16_t nb_ops)
uint16_t rte_compressdev_enqueue_burst (uint8_t dev_id, uint16_t qp_id, struct rte_comp_op **ops, uint16_t nb_ops)
int rte_compressdev_stream_create (uint8_t dev_id, const struct rte_comp_xform *xform, void **stream)
int rte_compressdev_stream_free (uint8_t dev_id, void *stream)
int rte_compressdev_private_xform_create (uint8_t dev_id, const struct rte_comp_xform *xform, void **private_xform)
int rte_compressdev_private_xform_free (uint8_t dev_id, void *private_xform)</code></pre><h2>Detailed Description</h2>
<p>RTE Compression Device APIs.</p>

<p>Defines comp device APIs for the provisioning of compression operations.</p>
<p>Definition in file <b>rte_compressdev.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_COMP_END_OF_CAPABILITIES_LIST()</h3>
<p><b>Value:</b></p>
<pre>    { RTE_COMP_ALGO_UNSPECIFIED }</pre>

<p>Macro used at end of comp PMD list</p>
<p>Definition at line <b>48</b> of file <b>rte_compressdev.h</b>.</p> <h3>#define RTE_COMPDEV_FF_HW_ACCELERATED (1ULL &lt;&lt; 0)</h3>
<p>compression device supported feature flags</p>

<p><b>Note</b></p>
<p>New features flags should be added to the end of the list</p>
<p>Keep these flags synchronised with <b>rte_compressdev_get_feature_name()</b> Operations are off-loaded to an external hardware accelerator</p>
<p>Definition at line <b>62</b> of file <b>rte_compressdev.h</b>.</p> <h3>#define RTE_COMPDEV_FF_CPU_SSE (1ULL &lt;&lt; 1)</h3>
<p>Utilises CPU SIMD SSE instructions</p>
<p>Definition at line <b>64</b> of file <b>rte_compressdev.h</b>.</p> <h3>#define RTE_COMPDEV_FF_CPU_AVX (1ULL &lt;&lt; 2)</h3>
<p>Utilises CPU SIMD AVX instructions</p>
<p>Definition at line <b>66</b> of file <b>rte_compressdev.h</b>.</p> <h3>#define RTE_COMPDEV_FF_CPU_AVX2 (1ULL &lt;&lt; 3)</h3>
<p>Utilises CPU SIMD AVX2 instructions</p>
<p>Definition at line <b>68</b> of file <b>rte_compressdev.h</b>.</p> <h3>#define RTE_COMPDEV_FF_CPU_AVX512 (1ULL &lt;&lt; 4)</h3>
<p>Utilises CPU SIMD AVX512 instructions</p>
<p>Definition at line <b>70</b> of file <b>rte_compressdev.h</b>.</p> <h3>#define RTE_COMPDEV_FF_CPU_NEON (1ULL &lt;&lt; 5)</h3>
<p>Utilises CPU NEON instructions</p>
<p>Definition at line <b>72</b> of file <b>rte_compressdev.h</b>.</p> <h3>#define RTE_COMPDEV_FF_OP_DONE_IN_DEQUEUE (1ULL &lt;&lt; 6)</h3>
<p>A PMD should set this if the bulk of the processing is done during the dequeue. It should leave it cleared if the processing is done during the enqueue (default). Applications can use this as a hint for tuning.</p>
<p>Definition at line <b>74</b> of file <b>rte_compressdev.h</b>.</p> <h2>Function Documentation</h2> <h3>const char * rte_compressdev_get_feature_name (uint64_t flag)</h3>
<p>Get the name of a compress device feature flag.</p>

<p><b>Parameters</b></p>
<p><i>flag</i> The mask describing the flag</p>
<p><b>Returns</b></p>
<p>The name of this flag, or NULL if it's not a valid feature flag.</p> <h3>int rte_compressdev_get_dev_id (const char * name)</h3>
<p>Get the device identifier for the named compress device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Device name to select the device structure</p>
<p><b>Returns</b></p> <ul> <li>Returns compress device identifier on success.</li> <li>Return -1 on failure to find named compress device.</li>
</ul> <h3>const char * rte_compressdev_name_get (uint8_t dev_id)</h3>
<p>Get the compress device name given a device identifier.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier</p>
<p><b>Returns</b></p> <ul> <li>Returns compress device name.</li> <li>Returns NULL if compress device is not present.</li>
</ul> <h3>uint8_t rte_compressdev_count (void )</h3>
<p>Get the total number of compress devices that have been successfully initialised.</p>

<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The total number of usable compress devices.</dd>
</dl> <h3>uint8_t rte_compressdev_devices_get (const char * driver_name, uint8_t * devices, uint8_t nb_devices)</h3>
<p>Get number and identifiers of attached comp devices that use the same compress driver.</p>

<p><b>Parameters</b></p>
<p><i>driver_name</i> Driver name
<br/>
<i>devices</i> Output devices identifiers
<br/>
<i>nb_devices</i> Maximal number of devices</p>
<p><b>Returns</b></p>
<p>Returns number of attached compress devices.</p> <h3>int rte_compressdev_configure (uint8_t dev_id, struct <b>rte_compressdev_config</b> * config)</h3>
<p>Configure a device.</p>

<p>This function must be invoked first before any other function in the API. This function can also be re-invoked when a device is in the stopped state.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier
<br/>
<i>config</i> The compress device configuration</p>
<p><b>Returns</b></p> <ul> <li>0: Success, device configured.</li> <li>&lt;0: Error code returned by the driver configuration function.</li>
</ul> <h3>int rte_compressdev_start (uint8_t dev_id)</h3>
<p>Start a device.</p>

<p>The device start step is called after configuring the device and setting up its queue pairs. On success, data-path functions exported by the API (enqueue/dequeue, etc) can be invoked.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier</p>
<p><b>Returns</b></p> <ul> <li>0: Success, device started.</li> <li>&lt;0: Error code of the driver device start function.</li>
</ul> <h3>void rte_compressdev_stop (uint8_t dev_id)</h3>
<p>Stop a device. The device can be restarted with a call to <b>rte_compressdev_start()</b></p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier</p> <h3>int rte_compressdev_close (uint8_t dev_id)</h3>
<p>Close an device. The memory allocated in the device gets freed. After calling this function, in order to use the device again, it is required to configure the device again.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier</p>
<p><b>Returns</b></p> <ul> <li>0 on successfully closing device</li> <li>&lt;0 on failure to close device</li>
</ul> <h3>int rte_compressdev_queue_pair_setup (uint8_t dev_id, uint16_t queue_pair_id, uint32_t max_inflight_ops, int socket_id)</h3>
<p>Allocate and set up a receive queue pair for a device. This should only be called when the device is stopped.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier
<br/>
<i>queue_pair_id</i> The index of the queue pairs to set up. The value must be in the range [0, nb_queue_pair - 1] previously supplied to <b>rte_compressdev_configure()</b>
<br/>
<i>max_inflight_ops</i> Max number of ops which the qp will have to accommodate simultaneously
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the DMA memory allocated for the receive queue pair</p>
<p><b>Returns</b></p> <ul> <li>0: Success, queue pair correctly set up.</li> <li>&lt;0: Queue pair configuration failed</li>
</ul> <h3>uint16_t rte_compressdev_queue_pair_count (uint8_t dev_id)</h3>
<p>Get the number of queue pairs on a specific comp device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of configured queue pairs.</dd>
</dl> <h3>int rte_compressdev_stats_get (uint8_t dev_id, struct <b>rte_compressdev_stats</b> * stats)</h3>
<p>Retrieve the general I/O statistics of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device
<br/>
<i>stats</i> A pointer to a structure of type <i></i><b>rte_compressdev_stats</b><i></i><b> to be filled with the values of device counters</b></p>
<p><b>Returns</b></p> <ul> <li>Zero if successful.</li> <li>Non-zero otherwise.</li>
</ul> <h3>void rte_compressdev_stats_reset (uint8_t dev_id)</h3>
<p>Reset the general I/O statistics of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p> <h3>void rte_compressdev_info_get (uint8_t dev_id, struct <b>rte_compressdev_info</b> * dev_info)</h3>
<p>Retrieve the contextual information of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier
<br/>
<i>dev_info</i> A pointer to a structure of type <i></i><b>rte_compressdev_info</b><i></i><b> to be filled with the contextual information of the device</b></p>
<p><b>Note</b></p>
<p>The capabilities field of dev_info is set to point to the first element of an array of struct <b>rte_compressdev_capabilities</b>. The element after the last valid element has it's op field set to RTE_COMP_ALGO_UNSPECIFIED.</p> <h3>uint16_t rte_compressdev_dequeue_burst (uint8_t dev_id, uint16_t qp_id, struct <b>rte_comp_op</b> ** ops, uint16_t nb_ops)</h3>
<p>Dequeue a burst of processed compression operations from a queue on the comp device. The dequeued operation are stored in <i></i><b>rte_comp_op</b><i></i><b> structures whose pointers are supplied in the </b><i>ops</i><b> array.</b></p>

<p>The <b>rte_compressdev_dequeue_burst()</b> function returns the number of ops actually dequeued, which is the number of <i></i><b>rte_comp_op</b><i></i><b> data structures effectively supplied into the </b><i>ops</i><b> array.</b></p>

<p>A return value equal to <i>nb_ops</i> indicates that the queue contained at least <i>nb_ops</i> operations, and this is likely to signify that other processed operations remain in the devices output queue. Applications implementing a &quot;retrieve as many processed operations as possible&quot; policy can check this specific case and keep invoking the <b>rte_compressdev_dequeue_burst()</b> function until a value less than <i>nb_ops</i> is returned.</p>

<p>The <b>rte_compressdev_dequeue_burst()</b> function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Note</b></p>
<p>: operation ordering is not maintained within the queue pair.</p>
<p>: In case op status = OUT_OF_SPACE_TERMINATED, op.consumed=0 and the op must be resubmitted with the same input data and a larger output buffer. op.produced is usually 0, but in decompression cases a PMD may return &gt; 0 and the application may find it useful to inspect that data. This status is only returned on STATELESS ops.</p>

<p>: In case op status = OUT_OF_SPACE_RECOVERABLE, op.produced can be used and next op in stream should continue on from op.consumed+1 with a fresh output buffer. Consumed=0, produced=0 is an unusual but allowed case. There may be useful state/history stored in the PMD, even though no output was produced yet.</p> <p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier
<br/>
<i>qp_id</i> The index of the queue pair from which to retrieve processed operations. The value must be in the range [0, nb_queue_pair - 1] previously supplied to <b>rte_compressdev_configure()</b>
<br/>
<i>ops</i> The address of an array of pointers to <i></i><b>rte_comp_op</b><i></i><b> structures that must be large enough to store </b><i>nb_ops</i><b> pointers in it</b>
<br/>
<i>nb_ops</i> The maximum number of operations to dequeue</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of operations actually dequeued, which is the number of pointers to <i></i><b>rte_comp_op</b><i></i><b> structures effectively supplied to the </b><i>ops</i><b> array.</b></dd>
</dl> <h3>uint16_t rte_compressdev_enqueue_burst (uint8_t dev_id, uint16_t qp_id, struct <b>rte_comp_op</b> ** ops, uint16_t nb_ops)</h3>
<p>Enqueue a burst of operations for processing on a compression device.</p>

<p>The <b>rte_compressdev_enqueue_burst()</b> function is invoked to place comp operations on the queue <i>qp_id</i> of the device designated by its <i>dev_id</i>.</p>

<p>The <i>nb_ops</i> parameter is the number of operations to process which are supplied in the <i>ops</i> array of <i></i><b>rte_comp_op</b><i></i><b> structures.</b></p>

<p>The <b>rte_compressdev_enqueue_burst()</b> function returns the number of operations it actually enqueued for processing. A return value equal to <i>nb_ops</i> means that all packets have been enqueued.</p>

<p><b>Note</b></p>
<p>All compression operations are Out-of-place (OOP) operations, as the size of the output data is different to the size of the input data.</p>
<p>The <b>rte_comp_op</b> contains both input and output parameters and is the vehicle for the application to pass data into and out of the PMD. While an op is inflight, i.e. once it has been enqueued, the private_xform or stream attached to it and any mbufs or memory referenced by it should not be altered or freed by the application. The PMD may use or change some of this data at any time until it has been returned in a dequeue operation.</p>

<p>The flush flag only applies to operations which return SUCCESS. In OUT_OF_SPACE cases whether STATEFUL or STATELESS, data in dest buffer is as if flush flag was FLUSH_NONE.</p>

<p>flush flag only applies in compression direction. It has no meaning for decompression.</p>

<p>: operation ordering is not maintained within the queue pair.</p> <p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier
<br/>
<i>qp_id</i> The index of the queue pair on which operations are to be enqueued for processing. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <i>rte_compressdev_configure</i>
<br/>
<i>ops</i> The address of an array of <i>nb_ops</i> pointers to <i></i><b>rte_comp_op</b><i></i><b> structures which contain the operations to be processed</b>
<br/>
<i>nb_ops</i> The number of operations to process</p>
<p><b>Returns</b></p>
<p>The number of operations actually enqueued on the device. The return value can be less than the value of the <i>nb_ops</i> parameter when the comp devices queue is full or if invalid parameters are specified in a <i></i><b>rte_comp_op</b><i></i><b>.</b></p> <h3>int rte_compressdev_stream_create (uint8_t dev_id, const struct <b>rte_comp_xform</b> * xform, void ** stream)</h3>
<p>This should alloc a stream from the device's mempool and initialise it. The application should call this API when setting up for the stateful processing of a set of data on a device. The API can be called multiple times to set up a stream for each data set. The handle returned is only for use with ops of op_type STATEFUL and must be passed to the PMD with every op in the data stream</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier
<br/>
<i>xform</i> xform data
<br/>
<i>stream</i> Pointer to where PMD's private stream handle should be stored</p>
<p><b>Returns</b></p> <ul> <li>0 if successful and valid stream handle</li> <li>&lt;0 in error cases</li> <li>Returns -EINVAL if input parameters are invalid.</li> <li>Returns -ENOTSUP if comp device does not support STATEFUL operations.</li> <li>Returns -ENOTSUP if comp device does not support the comp transform.</li> <li>Returns -ENOMEM if the private stream could not be allocated.</li>
</ul> <h3>int rte_compressdev_stream_free (uint8_t dev_id, void * stream)</h3>
<p>This should clear the stream and return it to the device's mempool.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier
<br/>
<i>stream</i> PMD's private stream data</p>
<p><b>Returns</b></p> <ul> <li>0 if successful</li> <li>&lt;0 in error cases</li> <li>Returns -EINVAL if input parameters are invalid.</li> <li>Returns -ENOTSUP if comp device does not support STATEFUL operations.</li> <li>Returns -EBUSY if can't free stream as there are inflight operations</li>
</ul> <h3>int rte_compressdev_private_xform_create (uint8_t dev_id, const struct <b>rte_comp_xform</b> * xform, void ** private_xform)</h3>
<p>This should alloc a private_xform from the device's mempool and initialise it. The application should call this API when setting up for stateless processing on a device. If it returns non-shareable, then the appl cannot share this handle with multiple in-flight ops and should call this API again to get a separate handle for every in-flight op. The handle returned is only valid for use with ops of op_type STATELESS.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier
<br/>
<i>xform</i> xform data
<br/>
<i>private_xform</i> Pointer to where PMD's private_xform handle should be stored</p>
<p><b>Returns</b></p> <ul> <li>if successful returns 0 and valid private_xform handle</li> <li>&lt;0 in error cases</li> <li>Returns -EINVAL if input parameters are invalid.</li> <li>Returns -ENOTSUP if comp device does not support the comp transform.</li> <li>Returns -ENOMEM if the private_xform could not be allocated.</li>
</ul> <h3>int rte_compressdev_private_xform_free (uint8_t dev_id, void * private_xform)</h3>
<p>This should clear the private_xform and return it to the device's mempool. It is the application's responsibility to ensure that private_xform data is not cleared while there are still in-flight operations using it.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Compress device identifier
<br/>
<i>private_xform</i> PMD's private_xform data</p>
<p><b>Returns</b></p> <ul> <li>0 if successful</li> <li>&lt;0 in error cases</li> <li>Returns -EINVAL if input parameters are invalid.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
