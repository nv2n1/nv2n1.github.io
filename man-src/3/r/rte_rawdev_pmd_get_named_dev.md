---
title: "rte_rawdev_pmd_get_named_dev(3)"
name: "rte_rawdev_pmd_get_named_dev"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_rawdev_pmd_get_named_dev/"
description: "rte_rawdev_pmd.h"
---

<p>rte_rawdev_pmd.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
#include &lt;dev_driver.h&gt;
#include &lt;rte_malloc.h&gt;
#include &lt;rte_log.h&gt;
#include &lt;rte_common.h&gt;
#include 'rte_rawdev.h'</code></pre><h3>Data Structures</h3><p>struct rte_rawdev_ops</p><h3>Typedefs</h3><pre><code>typedef int(* rawdev_info_get_t) (struct rte_rawdev *dev, rte_rawdev_obj_t dev_info, size_t dev_private_size)
typedef int(* rawdev_configure_t) (const struct rte_rawdev *dev, rte_rawdev_obj_t config, size_t config_size)
typedef int(* rawdev_start_t) (struct rte_rawdev *dev)
typedef void(* rawdev_stop_t) (struct rte_rawdev *dev)
typedef int(* rawdev_close_t) (struct rte_rawdev *dev)
typedef int(* rawdev_reset_t) (struct rte_rawdev *dev)
typedef int(* rawdev_queue_conf_get_t) (struct rte_rawdev *dev, uint16_t queue_id, rte_rawdev_obj_t queue_conf, size_t queue_conf_size)
typedef int(* rawdev_queue_setup_t) (struct rte_rawdev *dev, uint16_t queue_id, rte_rawdev_obj_t queue_conf, size_t queue_conf_size)
typedef int(* rawdev_queue_release_t) (struct rte_rawdev *dev, uint16_t queue_id)
typedef uint16_t(* rawdev_queue_count_t) (struct rte_rawdev *dev)
typedef int(* rawdev_enqueue_bufs_t) (struct rte_rawdev *dev, struct rte_rawdev_buf **buffers, unsigned int count, rte_rawdev_obj_t context)
typedef int(* rawdev_dequeue_bufs_t) (struct rte_rawdev *dev, struct rte_rawdev_buf **buffers, unsigned int count, rte_rawdev_obj_t context)
typedef int(* rawdev_dump_t) (struct rte_rawdev *dev, FILE *f)
typedef int(* rawdev_get_attr_t) (struct rte_rawdev *dev, const char *attr_name, uint64_t *attr_value)
typedef int(* rawdev_set_attr_t) (struct rte_rawdev *dev, const char *attr_name, const uint64_t attr_value)
typedef int(* rawdev_xstats_get_t) (const struct rte_rawdev *dev, const unsigned int ids[], uint64_t values[], unsigned int n)
typedef int(* rawdev_xstats_reset_t) (struct rte_rawdev *dev, const uint32_t ids[], uint32_t nb_ids)
typedef int(* rawdev_xstats_get_names_t) (const struct rte_rawdev *dev, struct rte_rawdev_xstats_name *xstats_names, unsigned int size)
typedef uint64_t(* rawdev_xstats_get_by_name_t) (const struct rte_rawdev *dev, const char *name, unsigned int *id)
typedef int(* rawdev_firmware_status_get_t) (struct rte_rawdev *dev, rte_rawdev_obj_t status_info)
typedef int(* rawdev_firmware_version_get_t) (struct rte_rawdev *dev, rte_rawdev_obj_t version_info)
typedef int(* rawdev_firmware_load_t) (struct rte_rawdev *dev, rte_rawdev_obj_t firmware_buf)
typedef int(* rawdev_firmware_unload_t) (struct rte_rawdev *dev)
typedef int(* rawdev_selftest_t) (uint16_t dev_id)</code></pre><h3>Functions</h3><pre><code>static struct rte_rawdev * rte_rawdev_pmd_get_named_dev (const char *name)
static struct rte_rawdev * rte_rawdev_pmd_get_dev (uint8_t dev_id)
static unsigned rte_rawdev_pmd_is_valid_dev (uint8_t dev_id)
struct rte_rawdev * rte_rawdev_pmd_allocate (const char *name, size_t dev_private_size, int socket_id)
int rte_rawdev_pmd_release (struct rte_rawdev *rawdev)
struct rte_rawdev * rte_rawdev_pmd_init (const char *name, size_t dev_private_size, int socket_id)
int rte_rawdev_pmd_uninit (const char *name)</code></pre><h2>Detailed Description</h2>
<p>RTE RAW PMD APIs</p>

<p><b>Note</b></p>
<p>Driver facing APIs for a raw device. These are not to be called directly by any application.</p>
<p>Definition in file <b>rte_rawdev_pmd.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rawdev_info_get_t) (struct rte_rawdev *dev, rte_rawdev_obj_t dev_info, size_t dev_private_size)</h3>
<p>Definitions of all functions exported by a driver through the generic structure of type <i>rawdev_ops</i> supplied in the <i>rte_rawdev</i> structure associated with a device. Get device information of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>dev_info</i> Raw device information structure
<br/>
<i>dev_private_size</i> The size of the structure pointed to by dev_info-&gt;dev_private</p>
<p><b>Returns</b></p>
<p>Returns 0 on success, negative error code on failure</p>
<p>Definition at line <b>172</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_configure_t) (const struct rte_rawdev *dev, rte_rawdev_obj_t config, size_t config_size)</h3>
<p>Configure a device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>config</i> Void object containing device specific configuration
<br/>
<i>config_size</i> Size of the memory allocated for the configuration</p>
<p><b>Returns</b></p>
<p>Returns 0 on success</p>
<p>Definition at line <b>189</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_start_t) (struct rte_rawdev *dev)</h3>
<p>Start a configured device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer</p>
<p><b>Returns</b></p>
<p>Returns 0 on success</p>
<p>Definition at line <b>202</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> void(* rawdev_stop_t) (struct rte_rawdev *dev)</h3>
<p>Stop a configured device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer</p>
<p>Definition at line <b>210</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_close_t) (struct rte_rawdev *dev)</h3>
<p>Close a configured device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer</p>
<p><b>Returns</b></p> <ul> <li>0 on success</li> <li>(-EAGAIN) if can't close as device is busy</li>
</ul> <p>Definition at line <b>222</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_reset_t) (struct rte_rawdev *dev)</h3>
<p>Reset a configured device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer</p>
<p><b>Returns</b></p>
<p>0 for success !0 for failure</p>
<p>Definition at line <b>233</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_queue_conf_get_t) (struct rte_rawdev *dev, uint16_t queue_id, rte_rawdev_obj_t queue_conf, size_t queue_conf_size)</h3>
<p>Retrieve the current raw queue configuration.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>queue_id</i> Raw device queue index
<br/>
<i>queue_conf</i> Raw device queue configuration structure
<br/>
<i>queue_conf_size</i> Size of the memory allocated for the configuration</p>
<p><b>Returns</b></p>
<p>Returns 0 on success, negative errno on failure</p>
<p>Definition at line <b>250</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_queue_setup_t) (struct rte_rawdev *dev, uint16_t queue_id, rte_rawdev_obj_t queue_conf, size_t queue_conf_size)</h3>
<p>Setup an raw queue.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>queue_id</i> Rawqueue index
<br/>
<i>queue_conf</i> Rawqueue configuration structure
<br/>
<i>queue_conf_size</i> Size of the memory allocated for the configuration</p>
<p><b>Returns</b></p>
<p>Returns 0 on success.</p>
<p>Definition at line <b>270</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_queue_release_t) (struct rte_rawdev *dev, uint16_t queue_id)</h3>
<p>Release resources allocated by given raw queue.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>queue_id</i> Raw queue index</p>
<p>Definition at line <b>283</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> uint16_t(* rawdev_queue_count_t) (struct rte_rawdev *dev)</h3>
<p>Get the count of number of queues configured on this device.</p>

<p>Another way to fetch this information is to fetch the device configuration. But, that assumes that the device configuration managed by the driver has that kind of information.</p>

<p>This function helps in getting queue count supported, independently. It can help in cases where iterator needs to be implemented.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer</p>
<p><b>Returns</b></p>
<p>Number of queues; 0 is assumed to be a valid response.</p>
<p>Definition at line <b>301</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_enqueue_bufs_t) (struct rte_rawdev *dev, struct rte_rawdev_buf **buffers, unsigned int count, rte_rawdev_obj_t context)</h3>
<p>Enqueue an array of raw buffers to the device.</p>

<p>Buffer being used is opaque - it can be obtained from mempool or from any other source. Interpretation of buffer is responsibility of driver.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>buffers</i> array of buffers
<br/>
<i>count</i> number of buffers passed
<br/>
<i>context</i> an opaque object representing context of the call; for example, an application can pass information about the queues on which enqueue needs to be done. Or, the enqueue operation might be passed reference to an object containing a callback (agreed upon between application and driver).</p>
<p><b>Returns</b></p>
<p>&gt;=0 Count of buffers successfully enqueued (0: no buffers enqueued) &lt;0 Error count in case of error</p>
<p>Definition at line <b>325</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_dequeue_bufs_t) (struct rte_rawdev *dev, struct rte_rawdev_buf **buffers, unsigned int count, rte_rawdev_obj_t context)</h3>
<p>Dequeue an array of raw buffers from the device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>buffers</i> array of buffers
<br/>
<i>count</i> Max buffers expected to be dequeued
<br/>
<i>context</i> an opaque object representing context of the call. Based on this object, the application and driver can coordinate for dequeue operation involving agreed upon semantics. For example, queue information/id on which Dequeue needs to be performed.</p>
<p><b>Returns</b></p>
<p>&gt;0, ~0: Count of buffers returned &lt;0: Error Whether short dequeue is success or failure is decided between app and driver.</p>
<p>Definition at line <b>350</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_dump_t) (struct rte_rawdev *dev, FILE *f)</h3>
<p>Dump internal information</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>f</i> A pointer to a file for output</p>
<p><b>Returns</b></p>
<p>0 for success, !0 Error</p>
<p>Definition at line <b>366</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_get_attr_t) (struct rte_rawdev *dev, const char *attr_name, uint64_t *attr_value)</h3>
<p>Get an attribute value from implementation. Attribute is an opaque handle agreed upon between application and PMD.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>attr_name</i> Opaque object representing an attribute in implementation.
<br/>
<i>attr_value</i> [out] Opaque response to the attribute value. In case of error, this remains untouched. This is double pointer of void type.</p>
<p><b>Returns</b></p>
<p>0 for success !0 Error; attr_value remains untouched in case of error.</p>
<p>Definition at line <b>383</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_set_attr_t) (struct rte_rawdev *dev, const char *attr_name, const uint64_t attr_value)</h3>
<p>Set an attribute value. Attribute is an opaque handle agreed upon between application and PMD.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>attr_name</i> Opaque object representing an attribute in implementation.
<br/>
<i>attr_value</i> Value of the attribute represented by attr_name</p>
<p><b>Returns</b></p>
<p>0 for success !0 Error</p>
<p>Definition at line <b>401</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_xstats_get_t) (const struct rte_rawdev *dev, const unsigned int ids[], uint64_t values[], unsigned int n)</h3>
<p>Retrieve a set of statistics from device. Note: Being a raw device, the stats are specific to the device being implemented thus represented as xstats.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>ids</i> The stat ids to retrieve
<br/>
<i>values</i> The returned stat values
<br/>
<i>n</i> The number of id values and entries in the values array</p>
<p><b>Returns</b></p>
<p>The number of stat values successfully filled into the values array</p>
<p>Definition at line <b>421</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_xstats_reset_t) (struct rte_rawdev *dev, const uint32_t ids[], uint32_t nb_ids)</h3>
<p>Resets the statistic values in xstats for the device.</p>
<p>Definition at line <b>427</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_xstats_get_names_t) (const struct rte_rawdev *dev, struct <b>rte_rawdev_xstats_name</b> *xstats_names, unsigned int size)</h3>
<p>Get names of extended stats of an raw device</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>xstats_names</i> Array of name values to be filled in
<br/>
<i>size</i> Number of values in the xstats_names array</p>
<p><b>Returns</b></p>
<p>When size &gt;= the number of stats, return the number of stat values filled into the array. When size &lt; the number of available stats, return the number of stats values, and do not fill in any data into xstats_names.</p>
<p>Definition at line <b>446</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> uint64_t(* rawdev_xstats_get_by_name_t) (const struct rte_rawdev *dev, const char *name, unsigned int *id)</h3>
<p>Get value of one stats and optionally return its id</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>name</i> The name of the stat to retrieve
<br/>
<i>id</i> Pointer to an unsigned int where we store the stat-id. This pointer may be null if the id is not required.</p>
<p><b>Returns</b></p>
<p>The value of the stat, or (uint64_t)-1 if the stat is not found. If the stat is not found, the id value will be returned as (unsigned)-1, if id pointer is non-NULL</p>
<p>Definition at line <b>465</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_firmware_status_get_t) (struct rte_rawdev *dev, rte_rawdev_obj_t status_info)</h3>
<p>Get firmware/device-stack status. Implementation to allocate buffer for returning information.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>status_info</i> void block containing device specific status information</p>
<p><b>Returns</b></p>
<p>0 for success, !0 for failure, with undefined value in status_info</p>
<p>Definition at line <b>481</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_firmware_version_get_t) (struct rte_rawdev *dev, rte_rawdev_obj_t version_info)</h3>
<p>Get firmware version information</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>version_info</i> void pointer to version information returned by device</p>
<p><b>Returns</b></p>
<p>0 for success, !0 for failure, with undefined value in version_info</p>
<p>Definition at line <b>495</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_firmware_load_t) (struct rte_rawdev *dev, rte_rawdev_obj_t firmware_buf)</h3>
<p>Load firmware from a buffer (DMA'able)</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer
<br/>
<i>firmware_buf</i> Pointer to firmware image</p>
<p><b>Returns</b></p>
<p>&gt;0, ~0: for successful load &lt;0: for failure</p>
<p><b>See also</b></p>
<p>Application may use firmware_version_get for ascertaining successful load</p>
<p>Definition at line <b>512</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_firmware_unload_t) (struct rte_rawdev *dev)</h3>
<p>Unload firmware</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Raw device pointer</p>
<p><b>Returns</b></p>
<p>&gt;0, ~0 for successful unloading &lt;0 for failure in unloading</p>
<p>Note: Application can use the firmware_status_get or firmware_version_get to get result of unload.</p>
<p>Definition at line <b>527</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* rawdev_selftest_t) (uint16_t dev_id)</h3>
<p>Start rawdev selftest</p>

<p><b>Returns</b></p>
<p>Return 0 on success</p>
<p>Definition at line <b>535</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_rawdev * rte_rawdev_pmd_get_named_dev (const char * name) [inline], [static]</h3>
<p>The pool of rte_rawdev structures. Get the rte_rawdev structure device pointer for the named device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> device name to select the device structure.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The rte_rawdev structure pointer for the given device ID.</dd>
</dl> <p>Definition at line <b>87</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3>struct rte_rawdev * rte_rawdev_pmd_get_dev (uint8_t dev_id) [inline], [static]</h3>
<p>Get the rte_rawdev structure device pointer for given device ID.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> raw device index.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The rte_rawdev structure pointer for the given device ID.</dd>
</dl> <p>Definition at line <b>115</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3>unsigned rte_rawdev_pmd_is_valid_dev (uint8_t dev_id) [inline], [static]</h3>
<p>Validate if the raw device index is a valid attached raw device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> raw device index.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>If the device index is valid (1) or not (0).</dd>
</dl> <p>Definition at line <b>139</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3>struct rte_rawdev * rte_rawdev_pmd_allocate (const char * name, size_t dev_private_size, int socket_id)</h3>
<p>Allocates a new rawdev slot for an raw device and returns the pointer to that slot for the driver to use.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Unique identifier name for each device
<br/>
<i>dev_private_size</i> Size of private data memory allocated within rte_rawdev object. Set to 0 to disable internal memory allocation and allow for self-allocation.
<br/>
<i>socket_id</i> Socket to allocate resources on.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Slot in the rte_dev_devices array for a new device;</dd>
</dl> <h3>int rte_rawdev_pmd_release (struct rte_rawdev * rawdev)</h3>
<p>Release the specified rawdev device.</p>

<p><b>Parameters</b></p>
<p><i>rawdev</i> The <i>rawdev</i> pointer is the address of the <i>rte_rawdev</i> structure.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0 on success, negative on error</dd>
</dl> <h3>struct rte_rawdev * rte_rawdev_pmd_init (const char * name, size_t dev_private_size, int socket_id)</h3>
<p>Creates a new raw device and returns the pointer to that device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Pointer to a character array containing name of the device
<br/>
<i>dev_private_size</i> Size of raw PMDs private data
<br/>
<i>socket_id</i> Socket to allocate resources on.</p>
<p><b>Returns</b></p> <ul> <li>Raw device pointer if device is successfully created.</li> <li>NULL if device cannot be created.</li>
</ul> <h3>int rte_rawdev_pmd_uninit (const char * name)</h3>
<p>Destroy a raw device</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the device</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0 on success, negative on error</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
