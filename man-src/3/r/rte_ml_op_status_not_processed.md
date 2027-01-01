---
title: "RTE_ML_OP_STATUS_NOT_PROCESSED(3)"
name: "rte_ml_op_status_not_processed"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ml_op_status_not_processed/"
description: "rte_mldev.h"
---

<p>rte_mldev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_log.h&gt;
#include &lt;rte_mempool.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_ml_dev_info struct rte_ml_dev_config struct rte_ml_dev_qp_conf struct rte_ml_buff_seg struct rte_ml_op struct rte_ml_op_error struct rte_ml_dev_stats struct rte_ml_dev_xstats_map struct rte_ml_model_params struct rte_ml_io_info struct rte_ml_model_info</p><h3>Macros</h3><pre><code>#define RTE_ML_STR_MAX 128</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_ml_dev_stop_flush_t) (int16_t dev_id, uint16_t qp_id, struct rte_ml_op *op)</code></pre><h3>Enumerations</h3><p>enum rte_ml_op_status { RTE_ML_OP_STATUS_SUCCESS = 0, RTE_ML_OP_STATUS_NOT_PROCESSED, RTE_ML_OP_STATUS_ERROR } enum rte_ml_dev_xstats_mode { RTE_ML_DEV_XSTATS_DEVICE, RTE_ML_DEV_XSTATS_MODEL } enum rte_ml_io_type { RTE_ML_IO_TYPE_UNKNOWN = 0, RTE_ML_IO_TYPE_INT8, RTE_ML_IO_TYPE_UINT8, RTE_ML_IO_TYPE_INT16, RTE_ML_IO_TYPE_UINT16, RTE_ML_IO_TYPE_INT32, RTE_ML_IO_TYPE_UINT32, RTE_ML_IO_TYPE_INT64, RTE_ML_IO_TYPE_UINT64, RTE_ML_IO_TYPE_FP8, RTE_ML_IO_TYPE_FP16, RTE_ML_IO_TYPE_FP32, RTE_ML_IO_TYPE_BFLOAT16 } enum rte_ml_io_layout { RTE_ML_IO_LAYOUT_PACKED, RTE_ML_IO_LAYOUT_SPLIT }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_ml_dev_init (size_t dev_max)
__rte_experimental uint16_t rte_ml_dev_count (void)
__rte_experimental int rte_ml_dev_is_valid_dev (int16_t dev_id)
__rte_experimental int rte_ml_dev_socket_id (int16_t dev_id)
__rte_experimental int rte_ml_dev_info_get (int16_t dev_id, struct rte_ml_dev_info *dev_info)
__rte_experimental int rte_ml_dev_configure (int16_t dev_id, const struct rte_ml_dev_config *config)
__rte_experimental uint16_t rte_ml_dev_queue_pair_count (int16_t dev_id)
__rte_experimental int rte_ml_dev_queue_pair_setup (int16_t dev_id, uint16_t queue_pair_id, const struct rte_ml_dev_qp_conf *qp_conf, int socket_id)
__rte_experimental int rte_ml_dev_start (int16_t dev_id)
__rte_experimental int rte_ml_dev_stop (int16_t dev_id)
__rte_experimental int rte_ml_dev_close (int16_t dev_id)
__rte_experimental uint16_t rte_ml_enqueue_burst (int16_t dev_id, uint16_t qp_id, struct rte_ml_op **ops, uint16_t nb_ops)
__rte_experimental uint16_t rte_ml_dequeue_burst (int16_t dev_id, uint16_t qp_id, struct rte_ml_op **ops, uint16_t nb_ops)
__rte_experimental int rte_ml_op_error_get (int16_t dev_id, struct rte_ml_op *op, struct rte_ml_op_error *error)
__rte_experimental int rte_ml_dev_stats_get (int16_t dev_id, struct rte_ml_dev_stats *stats)
__rte_experimental void rte_ml_dev_stats_reset (int16_t dev_id)
__rte_experimental int rte_ml_dev_xstats_names_get (int16_t dev_id, enum rte_ml_dev_xstats_mode mode, int32_t model_id, struct rte_ml_dev_xstats_map *xstats_map, uint32_t size)
__rte_experimental int rte_ml_dev_xstats_by_name_get (int16_t dev_id, const char *name, uint16_t *stat_id, uint64_t *value)
__rte_experimental int rte_ml_dev_xstats_get (int16_t dev_id, enum rte_ml_dev_xstats_mode mode, int32_t model_id, const uint16_t stat_ids[], uint64_t values[], uint16_t nb_ids)
__rte_experimental int rte_ml_dev_xstats_reset (int16_t dev_id, enum rte_ml_dev_xstats_mode mode, int32_t model_id, const uint16_t stat_ids[], uint16_t nb_ids)
__rte_experimental int rte_ml_dev_dump (int16_t dev_id, FILE *fd)
__rte_experimental int rte_ml_dev_selftest (int16_t dev_id)
__rte_experimental int rte_ml_model_load (int16_t dev_id, struct rte_ml_model_params *params, uint16_t *model_id)
__rte_experimental int rte_ml_model_unload (int16_t dev_id, uint16_t model_id)
__rte_experimental int rte_ml_model_start (int16_t dev_id, uint16_t model_id)
__rte_experimental int rte_ml_model_stop (int16_t dev_id, uint16_t model_id)
__rte_experimental int rte_ml_model_info_get (int16_t dev_id, uint16_t model_id, struct rte_ml_model_info *model_info)
__rte_experimental int rte_ml_model_params_update (int16_t dev_id, uint16_t model_id, void *buffer)
__rte_experimental int rte_ml_io_float32_to_int8 (const void *fp32, void *i8, uint64_t nb_elements, float scale, int8_t zero_point)
__rte_experimental int rte_ml_io_int8_to_float32 (const void *i8, void *fp32, uint64_t nb_elements, float scale, int8_t zero_point)
__rte_experimental int rte_ml_io_float32_to_uint8 (const void *fp32, void *ui8, uint64_t nb_elements, float scale, uint8_t zero_point)
__rte_experimental int rte_ml_io_uint8_to_float32 (const void *ui8, void *fp32, uint64_t nb_elements, float scale, uint8_t zero_point)
__rte_experimental int rte_ml_io_float32_to_int16 (const void *fp32, void *i16, uint64_t nb_elements, float scale, int16_t zero_point)
__rte_experimental int rte_ml_io_int16_to_float32 (const void *i16, void *fp32, uint64_t nb_elements, float scale, int16_t zero_point)
__rte_experimental int rte_ml_io_float32_to_uint16 (const void *fp32, void *ui16, uint64_t nb_elements, float scale, uint16_t zero_point)
__rte_experimental int rte_ml_io_uint16_to_float32 (const void *ui16, void *fp32, uint64_t nb_elements, float scale, uint16_t zero_point)
__rte_experimental int rte_ml_io_float32_to_int32 (const void *fp32, void *i32, uint64_t nb_elements, float scale, int32_t zero_point)
__rte_experimental int rte_ml_io_int32_to_float32 (const void *i32, void *fp32, uint64_t nb_elements, float scale, int32_t zero_point)
__rte_experimental int rte_ml_io_float32_to_uint32 (const void *fp32, void *ui32, uint64_t nb_elements, float scale, uint32_t zero_point)
__rte_experimental int rte_ml_io_uint32_to_float32 (const void *ui32, void *fp32, uint64_t nb_elements, float scale, uint32_t zero_point)
__rte_experimental int rte_ml_io_float32_to_int64 (const void *fp32, void *i64, uint64_t nb_elements, float scale, int64_t zero_point)
__rte_experimental int rte_ml_io_int64_to_float32 (const void *i64, void *fp32, uint64_t nb_elements, float scale, int64_t zero_point)
__rte_experimental int rte_ml_io_float32_to_uint64 (const void *fp32, void *ui64, uint64_t nb_elements, float scale, uint64_t zero_point)
__rte_experimental int rte_ml_io_uint64_to_float32 (const void *ui64, void *fp32, uint64_t nb_elements, float scale, uint64_t zero_point)
__rte_experimental int rte_ml_io_float32_to_float16 (const void *fp32, void *fp16, uint64_t nb_elements)
__rte_experimental int rte_ml_io_float16_to_float32 (const void *fp16, void *fp32, uint64_t nb_elements)
__rte_experimental int rte_ml_io_float32_to_bfloat16 (const void *fp32, void *bf16, uint64_t nb_elements)
__rte_experimental int rte_ml_io_bfloat16_to_float32 (const void *bf16, void *fp32, uint64_t nb_elements)
__rte_experimental int rte_ml_io_quantize (int16_t dev_id, uint16_t model_id, struct rte_ml_buff_seg **dbuffer, struct rte_ml_buff_seg **qbuffer)
__rte_experimental int rte_ml_io_dequantize (int16_t dev_id, uint16_t model_id, struct rte_ml_buff_seg **qbuffer, struct rte_ml_buff_seg **dbuffer)
__rte_experimental struct rte_mempool * rte_ml_op_pool_create (const char *name, unsigned int nb_elts, unsigned int cache_size, uint16_t user_size, int socket_id)
__rte_experimental void rte_ml_op_pool_free (struct rte_mempool *mempool)</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> All functions in this file may be changed or removed without prior notice.</p>
<p>ML (Machine Learning) device API.</p>

<p>The ML framework is built on the following model:</p>

<pre>+-----------------+               rte_ml_[en|de]queue_burst()
|                 |                          |
|     Machine     o------+     +--------+    |
|     Learning    |      |     | queue  |    |    +------+
|     Inference   o------+-----o        |&lt;===o===&gt;|Core 0|
|     Engine      |      |     | pair 0 |         +------+
|                 o----+ |     +--------+
|                 |    | |
+-----------------+    | |     +--------+
         ^             | |     | queue  |         +------+
         |             | +-----o        |&lt;=======&gt;|Core 1|
         |             |       | pair 1 |         +------+
         |             |       +--------+
+--------+--------+    |
| +-------------+ |    |       +--------+
| |   Model 0   | |    |       | queue  |         +------+
| +-------------+ |    +-------o        |&lt;=======&gt;|Core N|
| +-------------+ |            | pair N |         +------+
| |   Model 1   | |            +--------+
| +-------------+ |
| +-------------+ |&lt;------&gt; rte_ml_model_load()
| |   Model ..  | |-------&gt; rte_ml_model_info_get()
| +-------------+ |&lt;------- rte_ml_model_start()
| +-------------+ |&lt;------- rte_ml_model_stop()
| |   Model N   | |&lt;------- rte_ml_model_params_update()
| +-------------+ |&lt;------- rte_ml_model_unload()
+-----------------+</pre>
<p>ML Device: A hardware or software-based implementation of ML device API for running inferences using a pre-trained ML model.</p>

<p>ML Model: An ML model is an algorithm trained over a dataset. A model consists of procedure/algorithm and data/pattern required to make predictions on live data. Once the model is created and trained outside of the DPDK scope, the model can be loaded via <b>rte_ml_model_load()</b> and then start it using <b>rte_ml_model_start()</b> API. The <b>rte_ml_model_params_update()</b> can be used to update the model parameters such as weight and bias without unloading the model using <b>rte_ml_model_unload()</b>.</p>

<p>ML Inference: ML inference is the process of feeding data to the model via <b>rte_ml_enqueue_burst()</b> API and use <b>rte_ml_dequeue_burst()</b> API to get the calculated outputs/predictions from the started model.</p>

<p>In all functions of the ML device API, the ML device is designated by an integer &gt;= 0 named as device identifier <i>dev_id</i>.</p>

<p>The functions exported by the ML device API to setup a device designated by its device identifier must be invoked in the following order:</p>

<pre> - rte_ml_dev_configure()
 - rte_ml_dev_queue_pair_setup()
 - rte_ml_dev_start()
</pre>
<p>A model is required to run the inference operations with the user specified inputs. Application needs to invoke the ML model API in the following order before queueing inference jobs.</p>

<pre> - rte_ml_model_load()
 - rte_ml_model_start()
</pre>
<p>A model can be loaded on a device only after the device has been configured and can be started or stopped only after a device has been started.</p>

<p>The <b>rte_ml_model_info_get()</b> API is provided to retrieve the information related to the model. The information would include the shape and type of input and output required for the inference.</p>

<p>Data quantization and dequantization is one of the main aspects in ML domain. This involves conversion of input data from a higher precision to a lower precision data type and vice-versa for the output. APIs are provided to enable quantization through <b>rte_ml_io_quantize()</b> and dequantization through <b>rte_ml_io_dequantize()</b>. These APIs have the capability to handle input and output buffers holding data for multiple batches.</p>

<p>Two utility APIs rte_ml_io_input_size_get() and rte_ml_io_output_size_get() can used to get the size of quantized and de-quantized multi-batch input and output buffers.</p>

<p>User can optionally update the model parameters with <b>rte_ml_model_params_update()</b> after invoking <b>rte_ml_model_stop()</b> API on a given model ID.</p>

<p>The application can invoke, in any order, the functions exported by the ML API to enqueue inference jobs and dequeue inference response.</p>

<p>If the application wants to change the device configuration (i.e., call <b>rte_ml_dev_configure()</b> or <b>rte_ml_dev_queue_pair_setup()</b>), then application must stop the device using <b>rte_ml_dev_stop()</b> API. Likewise, if model parameters need to be updated then the application must call <b>rte_ml_model_stop()</b> followed by <b>rte_ml_model_params_update()</b> API for the given model. The application does not need to call <b>rte_ml_dev_stop()</b> API for any model re-configuration such as <b>rte_ml_model_params_update()</b>, <b>rte_ml_model_unload()</b> etc.</p>

<p>Once the device is in the start state after invoking <b>rte_ml_dev_start()</b> API and the model is in start state after invoking <b>rte_ml_model_start()</b> API, then the application can call <b>rte_ml_enqueue_burst()</b> and <b>rte_ml_dequeue_burst()</b> API on the destined device and model ID.</p>

<p>Finally, an application can close an ML device by invoking the <b>rte_ml_dev_close()</b> function.</p>

<p>Typical application utilisation of the ML API will follow the following programming flow.</p>

<ul> <li><b>rte_ml_dev_configure()</b></li> <li><b>rte_ml_dev_queue_pair_setup()</b></li> <li><b>rte_ml_model_load()</b></li> <li><b>rte_ml_dev_start()</b></li> <li><b>rte_ml_model_start()</b></li> <li><b>rte_ml_model_info_get()</b></li> <li><b>rte_ml_enqueue_burst()</b></li> <li><b>rte_ml_dequeue_burst()</b></li> <li><b>rte_ml_model_stop()</b></li> <li><b>rte_ml_model_unload()</b></li> <li><b>rte_ml_dev_stop()</b></li> <li><b>rte_ml_dev_close()</b></li>
</ul>
<p>Regarding multi-threading, by default, all the functions of the ML Device API exported by a PMD are lock-free functions which assume to not be invoked in parallel on different logical cores on the same target object. For instance, the dequeue function of a poll mode driver cannot be invoked in parallel on two logical cores to operate on same queue pair. Of course, this function can be invoked in parallel by different logical core on different queue pair. It is the responsibility of the user application to enforce this rule.</p>
<p>Definition in file <b>rte_mldev.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_ML_STR_MAX 128</h3>
<p>Maximum length of name string</p>
<p>Definition at line <b>152</b> of file <b>rte_mldev.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_ml_dev_stop_flush_t) (int16_t dev_id, uint16_t qp_id, struct <b>rte_ml_op</b> *op)</h3>
<p>Callback function called during <b>rte_ml_dev_stop()</b>, invoked once per flushed ML op</p>
<p>Definition at line <b>302</b> of file <b>rte_mldev.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_ml_op_status</b></h3>
<p>Status of ML operation</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ML_OP_STATUS_SUCCESS </i></b></dt> 
<dd>Operation completed successfully</dd> 
<dt><b><i>RTE_ML_OP_STATUS_NOT_PROCESSED </i></b></dt> 
<dd>Operation has not yet been processed by the device.</dd> 
<dt><b><i>RTE_ML_OP_STATUS_ERROR </i></b></dt> 
<dd>Operation completed with error. Application can invoke <b>rte_ml_op_error_get()</b> to get PMD specific error code if needed.</dd>
</dl>
<p>Definition at line <b>404</b> of file <b>rte_mldev.h</b>.</p> <h3>enum <b>rte_ml_dev_xstats_mode</b></h3>
<p>Selects the component of the mldev to retrieve statistics from.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ML_DEV_XSTATS_DEVICE </i></b></dt> 
<dd>Device xstats</dd> 
<dt><b><i>RTE_ML_DEV_XSTATS_MODEL </i></b></dt> 
<dd>Model xstats</dd>
</dl>
<p>Definition at line <b>632</b> of file <b>rte_mldev.h</b>.</p> <h3>enum <b>rte_ml_io_type</b></h3>
<p>Input and output data types. ML models can operate on reduced precision datatypes to achieve better power efficiency, lower network latency and lower memory footprint. This enum is used to represent the lower precision integer and floating point types used by ML models.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ML_IO_TYPE_UNKNOWN </i></b></dt> 
<dd>Invalid or unknown type</dd> 
<dt><b><i>RTE_ML_IO_TYPE_INT8 </i></b></dt> 
<dd>8-bit integer</dd> 
<dt><b><i>RTE_ML_IO_TYPE_UINT8 </i></b></dt> 
<dd>8-bit unsigned integer</dd> 
<dt><b><i>RTE_ML_IO_TYPE_INT16 </i></b></dt> 
<dd>16-bit integer</dd> 
<dt><b><i>RTE_ML_IO_TYPE_UINT16 </i></b></dt> 
<dd>16-bit unsigned integer</dd> 
<dt><b><i>RTE_ML_IO_TYPE_INT32 </i></b></dt> 
<dd>32-bit integer</dd> 
<dt><b><i>RTE_ML_IO_TYPE_UINT32 </i></b></dt> 
<dd>32-bit unsigned integer</dd> 
<dt><b><i>RTE_ML_IO_TYPE_INT64 </i></b></dt> 
<dd>32-bit integer</dd> 
<dt><b><i>RTE_ML_IO_TYPE_UINT64 </i></b></dt> 
<dd>32-bit unsigned integer</dd> 
<dt><b><i>RTE_ML_IO_TYPE_FP8 </i></b></dt> 
<dd>8-bit floating point number</dd> 
<dt><b><i>RTE_ML_IO_TYPE_FP16 </i></b></dt> 
<dd>IEEE 754 16-bit floating point number</dd> 
<dt><b><i>RTE_ML_IO_TYPE_FP32 </i></b></dt> 
<dd>IEEE 754 32-bit floating point number</dd> 
<dt><b><i>RTE_ML_IO_TYPE_BFLOAT16 </i></b></dt> 
<dd>16-bit brain floating point number.</dd>
</dl>
<p>Definition at line <b>875</b> of file <b>rte_mldev.h</b>.</p> <h3>enum <b>rte_ml_io_layout</b></h3>
<p>ML I/O buffer layout</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_ML_IO_LAYOUT_PACKED </i></b></dt> 
<dd>All inputs for the model should packed in a single buffer with no padding between individual inputs. The buffer is expected to be aligned to <b>rte_ml_dev_info::align_size</b>.  </dd>
</dl>
<p>When I/O segmentation is supported by the device, the packed data can be split into multiple segments. In this case, each segment is expected to be aligned to <b>rte_ml_dev_info::align_size</b></p>

<p>Same applies to output.</p>

<p><b>See also</b></p>
<p>struct <b>rte_ml_dev_info::max_segments</b></p>
<dl> 
<dt><b><i>RTE_ML_IO_LAYOUT_SPLIT </i></b></dt> 
<dd>Each input for the model should be stored as separate buffers and each input should be aligned to <b>rte_ml_dev_info::align_size</b>.  </dd>
</dl>
<p>When I/O segmentation is supported, each input can be split into multiple segments. In this case, each segment is expected to be aligned to <b>rte_ml_dev_info::align_size</b></p>

<p>Same applies to output.</p>

<p><b>See also</b></p>
<p>struct <b>rte_ml_dev_info::max_segments</b></p>
<p>Definition at line <b>905</b> of file <b>rte_mldev.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_ml_dev_init (size_t dev_max)</h3>
<p>Maximum number of devices if <b>rte_ml_dev_init()</b> is not called. Initialize the device array before probing devices. If not called, the first device probed would initialize the array to a size of RTE_MLDEV_DEFAULT_MAX.</p>

<p><b>Parameters</b></p>
<p><i>dev_max</i> Maximum number of devices.</p>
<p><b>Returns</b></p>
<p>0 on success, -rte_errno otherwise:</p><ul> <li>ENOMEM if out of memory</li> <li>EINVAL if 0 size</li> <li>EBUSY if already initialized</li>
</ul> <h3>__rte_experimental uint16_t rte_ml_dev_count (void )</h3>
<p>Get the total number of ML devices that have been successfully initialised.</p>

<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The total number of usable ML devices.</dd>
</dl> <h3>__rte_experimental int rte_ml_dev_is_valid_dev (int16_t dev_id)</h3>
<p>Check if the device is in ready state.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>0 if device state is not in ready state.</li> <li>1 if device state is ready state.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_socket_id (int16_t dev_id)</h3>
<p>Return the NUMA socket to which a device is connected.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>The NUMA socket id to which the device is connected</li> <li>0 If the socket could not be determined.</li> <li>-EINVAL: if the dev_id value is not valid.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_info_get (int16_t dev_id, struct <b>rte_ml_dev_info</b> * dev_info)</h3>
<p>Retrieve the information of the device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>dev_info</i> A pointer to a structure of type <i></i><b>rte_ml_dev_info</b><i></i><b> to be filled with the info of the device.</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver updates the information of the ML device</li> <li>&lt; 0: Error code returned by the driver info get function.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_configure (int16_t dev_id, const struct <b>rte_ml_dev_config</b> * config)</h3>
<p>Configure an ML device.</p>

<p>This function must be invoked first before any other function in the API.</p>

<p>ML Device can be re-configured, when in a stopped state. Device cannot be re-configured after <b>rte_ml_dev_close()</b> is called.</p>

<p>The caller may use <b>rte_ml_dev_info_get()</b> to get the capability of each resources available for this ML device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device to configure.
<br/>
<i>config</i> The ML device configuration structure.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, device configured.</li> <li>&lt; 0: Error code returned by the driver configuration function.</li>
</ul> <h3>__rte_experimental uint16_t rte_ml_dev_queue_pair_count (int16_t dev_id)</h3>
<p>Get the number of queue pairs on a specific ML device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of configured queue pairs.</dd>
</dl> <h3>__rte_experimental int rte_ml_dev_queue_pair_setup (int16_t dev_id, uint16_t queue_pair_id, const struct <b>rte_ml_dev_qp_conf</b> * qp_conf, int socket_id)</h3>
<p>Set up a queue pair for a device. This should only be called when the device is stopped.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_pair_id</i> The index of the queue pairs to set up. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <b>rte_ml_dev_configure()</b>.
<br/>
<i>qp_conf</i> The pointer to the configuration data to be used for the queue pair.
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the memory allocated for the queue pair.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, queue pair correctly set up.</li> <li>&lt; 0: Queue pair configuration failed.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_start (int16_t dev_id)</h3>
<p>Start an ML device.</p>

<p>The device start step consists of setting the configured features and enabling the ML device to accept inference jobs.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, device started.</li> <li>&lt;0: Error code of the driver device start function.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_stop (int16_t dev_id)</h3>
<p>Stop an ML device. A stopped device cannot accept inference jobs. The device can be restarted with a call to <b>rte_ml_dev_start()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, device stopped.</li> <li>&lt;0: Error code of the driver device stop function.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_close (int16_t dev_id)</h3>
<p>Close an ML device. The device cannot be restarted!</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>0 on successfully closing device.</li> <li>&lt;0 on failure to close device.</li>
</ul> <h3>__rte_experimental uint16_t rte_ml_enqueue_burst (int16_t dev_id, uint16_t qp_id, struct <b>rte_ml_op</b> ** ops, uint16_t nb_ops)</h3>
<p>Enqueue a burst of ML inferences for processing on an ML device.</p>

<p>The <b>rte_ml_enqueue_burst()</b> function is invoked to place ML inference operations on the queue <i>qp_id</i> of the device designated by its <i>dev_id</i>.</p>

<p>The <i>nb_ops</i> parameter is the number of inferences to process which are supplied in the <i>ops</i> array of <i></i><b>rte_ml_op</b><i></i><b> structures.</b></p>

<p>The <b>rte_ml_enqueue_burst()</b> function returns the number of inferences it actually enqueued for processing. A return value equal to <i>nb_ops</i> means that all inferences have been enqueued.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>qp_id</i> The index of the queue pair which inferences are to be enqueued for processing. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <i>rte_ml_dev_configure</i>.
<br/>
<i>ops</i> The address of an array of <i>nb_ops</i> pointers to <i></i><b>rte_ml_op</b><i></i><b> structures which contain the ML inferences to be processed.</b>
<br/>
<i>nb_ops</i> The number of operations to process.</p>
<p><b>Returns</b></p>
<p>The number of inference operations actually enqueued to the ML device. The return value can be less than the value of the <i>nb_ops</i> parameter when the ML device queue is full or if invalid parameters are specified in a <i></i><b>rte_ml_op</b><i></i><b>.</b></p> <h3>__rte_experimental uint16_t rte_ml_dequeue_burst (int16_t dev_id, uint16_t qp_id, struct <b>rte_ml_op</b> ** ops, uint16_t nb_ops)</h3>
<p>Dequeue a burst of processed ML inferences operations from a queue on the ML device. The dequeued operations are stored in <i></i><b>rte_ml_op</b><i></i><b> structures whose pointers are supplied in the </b><i>ops</i><b> array.</b></p>

<p>The <b>rte_ml_dequeue_burst()</b> function returns the number of inferences actually dequeued, which is the number of <i></i><b>rte_ml_op</b><i></i><b> data structures effectively supplied into the </b><i>ops</i><b> array.</b></p>

<p>A return value equal to <i>nb_ops</i> indicates that the queue contained at least nb_ops* operations, and this is likely to signify that other processed operations remain in the devices output queue. Application implementing a &quot;retrieve as many processed operations as possible&quot; policy can check this specific case and keep invoking the <b>rte_ml_dequeue_burst()</b> function until a value less than <i>nb_ops</i> is returned.</p>

<p>The <b>rte_ml_dequeue_burst()</b> function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>qp_id</i> The index of the queue pair from which to retrieve processed inferences. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <b>rte_ml_dev_configure()</b>.
<br/>
<i>ops</i> The address of an array of pointers to <i></i><b>rte_ml_op</b><i></i><b> structures that must be large enough to store </b><i>nb_ops</i><b> pointers in it.</b>
<br/>
<i>nb_ops</i> The maximum number of inferences to dequeue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually dequeued, which is the number of pointers to <i></i><b>rte_ml_op</b><i></i><b> structures effectively supplied to the </b><i>ops</i><b> array.</b></p> <h3>__rte_experimental int rte_ml_op_error_get (int16_t dev_id, struct <b>rte_ml_op</b> * op, struct <b>rte_ml_op_error</b> * error)</h3>
<p>Get PMD specific error information for an ML op.</p>

<p>When an ML operation completed with RTE_ML_OP_STATUS_ERROR as status, This API allows to get PMD specific error details.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Device identifier
<br/>
<i>op</i> Handle of ML operation
<br/>
<i>error</i> Address of structure <b>rte_ml_op_error</b> to be filled</p>
<p><b>Returns</b></p> <ul> <li>Returns 0 on success</li> <li>Returns negative value on failure</li>
</ul> <h3>__rte_experimental int rte_ml_dev_stats_get (int16_t dev_id, struct <b>rte_ml_dev_stats</b> * stats)</h3>
<p>Retrieve the general I/O statistics of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>stats</i> Pointer to structure to where statistics will be copied. On error, this location may or may not have been modified.</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>-EINVAL: If invalid parameter pointer is provided.</li>
</ul> <h3>__rte_experimental void rte_ml_dev_stats_reset (int16_t dev_id)</h3>
<p>Reset the statistics of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p> <h3>__rte_experimental int rte_ml_dev_xstats_names_get (int16_t dev_id, enum <b>rte_ml_dev_xstats_mode</b> mode, int32_t model_id, struct <b>rte_ml_dev_xstats_map</b> * xstats_map, uint32_t size)</h3>
<p>Retrieve names of extended statistics of an ML device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>mode</i> Mode of statistics to retrieve. Choices include the device statistics and model statistics.
<br/>
<i>model_id</i> Used to specify the model number in model mode, and is ignored in device mode.
<br/>
<i>xstats_map</i> Block of memory to insert names and ids into. Must be at least size in capacity. If set to NULL, function returns required capacity. The id values returned can be passed to <i>rte_ml_dev_xstats_get</i> to select statistics.
<br/>
<i>size</i> Capacity of xstats_names (number of xstats_map).</p>
<p><b>Returns</b></p> <ul> <li>Positive value lower or equal to size: success. The return value is the number of entries filled in the stats table.</li> <li>Positive value higher than size: error, the given statistics table is too small. The return value corresponds to the size that should be given to succeed. The entries in the table are not valid and shall not be used by the caller.</li> <li>Negative value on error: -ENODEV for invalid <i>dev_id</i>. -EINVAL for invalid mode, model parameters. -ENOTSUP if the device doesn't support this function.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_xstats_by_name_get (int16_t dev_id, const char * name, uint16_t * stat_id, uint64_t * value)</h3>
<p>Retrieve the value of a single stat by requesting it by name.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>name</i> Name of stat name to retrieve.
<br/>
<i>stat_id</i> If non-NULL, the numerical id of the stat will be returned, so that further requests for the stat can be got using rte_ml_dev_xstats_get, which will be faster as it doesn't need to scan a list of names for the stat. If the stat cannot be found, the id returned will be (unsigned)-1.
<br/>
<i>value</i> Value of the stat to be returned.</p>
<p><b>Returns</b></p> <ul> <li>Zero: No error.</li> <li>Negative value: -EINVAL if stat not found, -ENOTSUP if not supported.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_xstats_get (int16_t dev_id, enum <b>rte_ml_dev_xstats_mode</b> mode, int32_t model_id, const uint16_t stat_ids[], uint64_t values[], uint16_t nb_ids)</h3>
<p>Retrieve extended statistics of an ML device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>mode</i> Mode of statistics to retrieve. Choices include the device statistics and model statistics.
<br/>
<i>model_id</i> Used to specify the model id in model mode, and is ignored in device mode.
<br/>
<i>stat_ids</i> ID numbers of the stats to get. The ids can be got from the stat position in the stat list from <b>rte_ml_dev_xstats_names_get()</b>, or by using <b>rte_ml_dev_xstats_by_name_get()</b>.
<br/>
<i>values</i> Values for each stats request by ID.
<br/>
<i>nb_ids</i> Number of stats requested.</p>
<p><b>Returns</b></p> <ul> <li>Positive value: number of stat entries filled into the values array</li> <li>Negative value on error: -ENODEV for invalid <i>dev_id</i>. -EINVAL for invalid mode, model id or stat id parameters. -ENOTSUP if the device doesn't support this function.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_xstats_reset (int16_t dev_id, enum <b>rte_ml_dev_xstats_mode</b> mode, int32_t model_id, const uint16_t stat_ids[], uint16_t nb_ids)</h3>
<p>Reset the values of the xstats of the selected component in the device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>mode</i> Mode of the statistics to reset. Choose from device or model.
<br/>
<i>model_id</i> Model stats to reset. 0 and positive values select models, while -1 indicates all models.
<br/>
<i>stat_ids</i> Selects specific statistics to be reset. When NULL, all statistics selected by <i>mode</i> will be reset. If non-NULL, must point to array of at least <i>nb_ids</i> size.
<br/>
<i>nb_ids</i> The number of ids available from the <i>ids</i> array. Ignored when ids is NULL.</p>
<p><b>Returns</b></p> <ul> <li>Zero: successfully reset the statistics.</li> <li>Negative value: -EINVAL invalid parameters, -ENOTSUP if not supported.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_dump (int16_t dev_id, FILE * fd)</h3>
<p>Dump internal information about <i>dev_id</i> to the FILE* provided in <i>fd</i>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>fd</i> A pointer to a file for output.</p>
<p><b>Returns</b></p> <ul> <li>0: on success.</li> <li>&lt;0: on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_dev_selftest (int16_t dev_id)</h3>
<p>Trigger the ML device self test.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>0: Selftest successful.</li> <li>-ENOTSUP: if the device doesn't support selftest.</li> <li>other values &lt; 0 on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_model_load (int16_t dev_id, struct <b>rte_ml_model_params</b> * params, uint16_t * model_id)</h3>
<p>Load an ML model to the device.</p>

<p>Load an ML model to the device with parameters requested in the structure <b>rte_ml_model_params</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>params</i> Parameters for the model to be loaded.
<br/>
<i>model_id</i> Identifier of the model loaded.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Model loaded.</li> <li>&lt; 0: Failure, Error code of the model load driver function.</li>
</ul> <h3>__rte_experimental int rte_ml_model_unload (int16_t dev_id, uint16_t model_id)</h3>
<p>Unload an ML model from the device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>model_id</i> Identifier of the model to be unloaded.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Model unloaded.</li> <li>&lt; 0: Failure, Error code of the model unload driver function.</li>
</ul> <h3>__rte_experimental int rte_ml_model_start (int16_t dev_id, uint16_t model_id)</h3>
<p>Start an ML model for the given device ID.</p>

<p>Start an ML model to accept inference requests.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>model_id</i> Identifier of the model to be started.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Model started.</li> <li>&lt; 0: Failure, Error code of the model start driver function.</li>
</ul> <h3>__rte_experimental int rte_ml_model_stop (int16_t dev_id, uint16_t model_id)</h3>
<p>Stop an ML model for the given device ID.</p>

<p>Model stop would disable the ML model to be used for inference jobs. All inference jobs must have been completed before model stop is attempted.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>model_id</i> Identifier of the model to be stopped.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, Model stopped.</li> <li>&lt; 0: Failure, Error code of the model stop driver function.</li>
</ul> <h3>__rte_experimental int rte_ml_model_info_get (int16_t dev_id, uint16_t model_id, struct <b>rte_ml_model_info</b> * model_info)</h3>
<p>Get ML model information.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>model_id</i> Identifier for the model created
<br/>
<i>model_info</i> Pointer to a model info structure</p>
<p><b>Returns</b></p> <ul> <li>Returns 0 on success</li> <li>Returns negative value on failure</li>
</ul> <h3>__rte_experimental int rte_ml_model_params_update (int16_t dev_id, uint16_t model_id, void * buffer)</h3>
<p>Update the model parameters without unloading model.</p>

<p>Update model parameters such as weights and bias without unloading the model. <b>rte_ml_model_stop()</b> must be called before invoking this API.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>model_id</i> Identifier for the model created
<br/>
<i>buffer</i> Pointer to the model weights and bias buffer. Size of the buffer is equal to wb_size returned in <i></i><b>rte_ml_model_info</b><i></i><b>.</b></p>
<p><b>Returns</b></p> <ul> <li>Returns 0 on success</li> <li>Returns negative value on failure</li>
</ul> <h3>__rte_experimental int rte_ml_io_float32_to_int8 (const void * fp32, void * i8, uint64_t nb_elements, float scale, int8_t zero_point)</h3>
<p>Convert a buffer containing numbers in single precision floating format (float32) to signed 8-bit integer format (INT8).</p>

<p><b>Parameters</b></p>
<p><i>fp32</i> Input buffer containing float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>i8</i> Output buffer to store INT8 numbers. Size of buffer is equal to (nb_elements * 1) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_int8_to_float32 (const void * i8, void * fp32, uint64_t nb_elements, float scale, int8_t zero_point)</h3>
<p>Convert a buffer containing numbers in signed 8-bit integer format (INT8) to single precision floating format (float32).</p>

<p><b>Parameters</b></p>
<p><i>i8</i> Input buffer containing INT8 numbers. Size of buffer is equal to (nb_elements * 1) bytes.
<br/>
<i>fp32</i> Output buffer to store float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_float32_to_uint8 (const void * fp32, void * ui8, uint64_t nb_elements, float scale, uint8_t zero_point)</h3>
<p>Convert a buffer containing numbers in single precision floating format (float32) to unsigned 8-bit integer format (UINT8).</p>

<p><b>Parameters</b></p>
<p><i>fp32</i> Input buffer containing float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>ui8</i> Output buffer to store UINT8 numbers. Size of buffer is equal to (nb_elements * 1) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_uint8_to_float32 (const void * ui8, void * fp32, uint64_t nb_elements, float scale, uint8_t zero_point)</h3>
<p>Convert a buffer containing numbers in unsigned 8-bit integer format (UINT8) to single precision floating format (float32).</p>

<p><b>Parameters</b></p>
<p><i>ui8</i> Input buffer containing UINT8 numbers. Size of buffer is equal to (nb_elements * 1) bytes.
<br/>
<i>fp32</i> Output buffer to store float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_float32_to_int16 (const void * fp32, void * i16, uint64_t nb_elements, float scale, int16_t zero_point)</h3>
<p>Convert a buffer containing numbers in single precision floating format (float32) to signed 16-bit integer format (INT16).</p>

<p><b>Parameters</b></p>
<p><i>fp32</i> Input buffer containing float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>i16</i> Output buffer to store INT16 numbers. Size of buffer is equal to (nb_elements * 2) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_int16_to_float32 (const void * i16, void * fp32, uint64_t nb_elements, float scale, int16_t zero_point)</h3>
<p>Convert a buffer containing numbers in signed 16-bit integer format (INT16) to single precision floating format (float32).</p>

<p><b>Parameters</b></p>
<p><i>i16</i> Input buffer containing INT16 numbers. Size of buffer is equal to (nb_elements * 2) bytes.
<br/>
<i>fp32</i> Output buffer to store float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_float32_to_uint16 (const void * fp32, void * ui16, uint64_t nb_elements, float scale, uint16_t zero_point)</h3>
<p>Convert a buffer containing numbers in single precision floating format (float32) to unsigned 16-bit integer format (UINT16).</p>

<p><b>Parameters</b></p>
<p><i>fp32</i> Input buffer containing float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>ui16</i> Output buffer to store UINT16 numbers. Size of buffer is equal to (nb_elements * 2) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_uint16_to_float32 (const void * ui16, void * fp32, uint64_t nb_elements, float scale, uint16_t zero_point)</h3>
<p>Convert a buffer containing numbers in unsigned 16-bit integer format (UINT16) to single precision floating format (float32).</p>

<p><b>Parameters</b></p>
<p><i>ui16</i> Input buffer containing UINT16 numbers. Size of buffer is equal to (nb_elements * 2) bytes.
<br/>
<i>fp32</i> Output buffer to store float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_float32_to_int32 (const void * fp32, void * i32, uint64_t nb_elements, float scale, int32_t zero_point)</h3>
<p>Convert a buffer containing numbers in single precision floating format (float32) to signed 32-bit integer format (INT32).</p>

<p><b>Parameters</b></p>
<p><i>fp32</i> Input buffer containing float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>i32</i> Output buffer to store INT32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_int32_to_float32 (const void * i32, void * fp32, uint64_t nb_elements, float scale, int32_t zero_point)</h3>
<p>Convert a buffer containing numbers in signed 32-bit integer format (INT32) to single precision floating format (float32).</p>

<p><b>Parameters</b></p>
<p><i>i32</i> Input buffer containing INT32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>fp32</i> Output buffer to store float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_float32_to_uint32 (const void * fp32, void * ui32, uint64_t nb_elements, float scale, uint32_t zero_point)</h3>
<p>Convert a buffer containing numbers in single precision floating format (float32) to unsigned 32-bit integer format (UINT32).</p>

<p><b>Parameters</b></p>
<p><i>fp32</i> Input buffer containing float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>ui32</i> Output buffer to store UINT32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_uint32_to_float32 (const void * ui32, void * fp32, uint64_t nb_elements, float scale, uint32_t zero_point)</h3>
<p>Convert a buffer containing numbers in unsigned 32-bit integer format (UINT32) to single precision floating format (float32).</p>

<p><b>Parameters</b></p>
<p><i>ui32</i> Input buffer containing UINT32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>fp32</i> Output buffer to store float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_float32_to_int64 (const void * fp32, void * i64, uint64_t nb_elements, float scale, int64_t zero_point)</h3>
<p>Convert a buffer containing numbers in single precision floating format (float32) to signed 64-bit integer format (INT64).</p>

<p><b>Parameters</b></p>
<p><i>fp32</i> Input buffer containing float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>i64</i> Output buffer to store INT64 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_int64_to_float32 (const void * i64, void * fp32, uint64_t nb_elements, float scale, int64_t zero_point)</h3>
<p>Convert a buffer containing numbers in signed 64-bit integer format (INT64) to single precision floating format (float32).</p>

<p><b>Parameters</b></p>
<p><i>i64</i> Input buffer containing INT64 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>fp32</i> Output buffer to store float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_float32_to_uint64 (const void * fp32, void * ui64, uint64_t nb_elements, float scale, uint64_t zero_point)</h3>
<p>Convert a buffer containing numbers in single precision floating format (float32) to unsigned 64-bit integer format (UINT64).</p>

<p><b>Parameters</b></p>
<p><i>fp32</i> Input buffer containing float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>ui64</i> Output buffer to store UINT64 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_uint64_to_float32 (const void * ui64, void * fp32, uint64_t nb_elements, float scale, uint64_t zero_point)</h3>
<p>Convert a buffer containing numbers in unsigned 64-bit integer format (UINT64) to single precision floating format (float32).</p>

<p><b>Parameters</b></p>
<p><i>ui64</i> Input buffer containing UINT64 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>fp32</i> Output buffer to store float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.
<br/>
<i>scale</i> Scale factor for conversion.
<br/>
<i>zero_point</i> Zero point for conversion.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_float32_to_float16 (const void * fp32, void * fp16, uint64_t nb_elements)</h3>
<p>Convert a buffer containing numbers in single precision floating format (float32) to half precision floating point format (FP16).</p>

<p><b>Parameters</b></p>
<p><i>fp32</i> Input buffer containing float32 numbers. Size of buffer is equal to (nb_elements *4) bytes.
<br/>
<i>fp16</i> Output buffer to store float16 numbers. Size of buffer is equal to (nb_elements * 2) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_float16_to_float32 (const void * fp16, void * fp32, uint64_t nb_elements)</h3>
<p>Convert a buffer containing numbers in half precision floating format (FP16) to single precision floating point format (float32).</p>

<p><b>Parameters</b></p>
<p><i>fp16</i> Input buffer containing float16 numbers. Size of buffer is equal to (nb_elements * 2) bytes.
<br/>
<i>fp32</i> Output buffer to store float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_float32_to_bfloat16 (const void * fp32, void * bf16, uint64_t nb_elements)</h3>
<p>Convert a buffer containing numbers in single precision floating format (float32) to brain floating point format (bfloat16).</p>

<p><b>Parameters</b></p>
<p><i>fp32</i> Input buffer containing float32 numbers. Size of buffer is equal to (nb_elements *4) bytes.
<br/>
<i>bf16</i> Output buffer to store bfloat16 numbers. Size of buffer is equal to (nb_elements * 2) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_bfloat16_to_float32 (const void * bf16, void * fp32, uint64_t nb_elements)</h3>
<p>Convert a buffer containing numbers in brain floating point format (bfloat16) to single precision floating point format (float32).</p>

<p><b>Parameters</b></p>
<p><i>bf16</i> Input buffer containing bfloat16 numbers. Size of buffer is equal to (nb_elements * 2) bytes.
<br/>
<i>fp32</i> Output buffer to store float32 numbers. Size of buffer is equal to (nb_elements * 4) bytes.
<br/>
<i>nb_elements</i> Number of elements in the buffer.</p>
<p><b>Returns</b></p> <ul> <li>0, Success.</li> <li>&lt; 0, Error code on failure.</li>
</ul> <h3>__rte_experimental int rte_ml_io_quantize (int16_t dev_id, uint16_t model_id, struct <b>rte_ml_buff_seg</b> ** dbuffer, struct <b>rte_ml_buff_seg</b> ** qbuffer)</h3>
<p>Quantize input data.</p>

<p>Quantization converts data from a higher precision types to a lower precision types to improve the throughput and efficiency of the model execution with minimal loss of accuracy. Types of dequantized data and quantized data are specified by the model.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>model_id</i> Identifier for the model
<br/>
<i>dbuffer</i> Address of dequantized input data
<br/>
<i>qbuffer</i> Address of quantized input data</p>
<p><b>Returns</b></p> <ul> <li>Returns 0 on success</li> <li>Returns negative value on failure</li>
</ul> <h3>__rte_experimental int rte_ml_io_dequantize (int16_t dev_id, uint16_t model_id, struct <b>rte_ml_buff_seg</b> ** qbuffer, struct <b>rte_ml_buff_seg</b> ** dbuffer)</h3>
<p>Dequantize output data.</p>

<p>Dequantization converts data from a lower precision type to a higher precision type. Types of quantized data and dequantized are specified by the model.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>model_id</i> Identifier for the model
<br/>
<i>qbuffer</i> Address of quantized output data
<br/>
<i>dbuffer</i> Address of dequantized output data</p>
<p><b>Returns</b></p> <ul> <li>Returns 0 on success</li> <li>Returns negative value on failure</li>
</ul> <h3>__rte_experimental struct <b>rte_mempool</b> * rte_ml_op_pool_create (const char * name, unsigned int nb_elts, unsigned int cache_size, uint16_t user_size, int socket_id)</h3>
<p>Create an ML operation pool</p>

<p><b>Parameters</b></p>
<p><i>name</i> ML operations pool name
<br/>
<i>nb_elts</i> Number of elements in pool
<br/>
<i>cache_size</i> Number of elements to cache on lcore, see <i>rte_mempool_create</i> for further details about cache size
<br/>
<i>user_size</i> Size of private data to allocate for user with each operation
<br/>
<i>socket_id</i> Socket to identifier allocate memory on</p>
<p><b>Returns</b></p> <ul> <li>On success pointer to mempool</li> <li>On failure NULL</li>
</ul> <h3>__rte_experimental void rte_ml_op_pool_free (struct <b>rte_mempool</b> * mempool)</h3>
<p>Free an ML operation pool</p>

<p><b>Parameters</b></p>
<p><i>mempool</i> A pointer to the mempool structure. If NULL then, the function does nothing.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
