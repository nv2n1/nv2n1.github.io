---
title: "rte_rawdev_firmware_version_get(3)"
name: "rte_rawdev_firmware_version_get"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_rawdev_firmware_version_get/"
description: "rte_rawdev.h"
---

<p>rte_rawdev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_memory.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_rawdev_xstats_name</p><h3>Macros</h3><pre><code>#define RTE_RAW_DEV_XSTATS_NAME_SIZE 64</code></pre><h3>Functions</h3><pre><code>uint8_t rte_rawdev_count (void)
int rte_rawdev_get_dev_id (const char *name)
int rte_rawdev_socket_id (uint16_t dev_id)
int rte_rawdev_info_get (uint16_t dev_id, struct rte_rawdev_info *dev_info, size_t dev_private_size)
int rte_rawdev_configure (uint16_t dev_id, struct rte_rawdev_info *dev_conf, size_t dev_private_size)
int rte_rawdev_queue_conf_get (uint16_t dev_id, uint16_t queue_id, rte_rawdev_obj_t queue_conf, size_t queue_conf_size)
int rte_rawdev_queue_setup (uint16_t dev_id, uint16_t queue_id, rte_rawdev_obj_t queue_conf, size_t queue_conf_size)
int rte_rawdev_queue_release (uint16_t dev_id, uint16_t queue_id)
uint16_t rte_rawdev_queue_count (uint16_t dev_id)
int rte_rawdev_start (uint16_t dev_id)
void rte_rawdev_stop (uint16_t dev_id)
int rte_rawdev_close (uint16_t dev_id)
int rte_rawdev_reset (uint16_t dev_id)
int rte_rawdev_dump (uint16_t dev_id, FILE *f)
int rte_rawdev_get_attr (uint16_t dev_id, const char *attr_name, uint64_t *attr_value)
int rte_rawdev_set_attr (uint16_t dev_id, const char *attr_name, const uint64_t attr_value)
int rte_rawdev_enqueue_buffers (uint16_t dev_id, struct rte_rawdev_buf **buffers, unsigned int count, rte_rawdev_obj_t context)
int rte_rawdev_dequeue_buffers (uint16_t dev_id, struct rte_rawdev_buf **buffers, unsigned int count, rte_rawdev_obj_t context)
int rte_rawdev_xstats_names_get (uint16_t dev_id, struct rte_rawdev_xstats_name *xstats_names, unsigned int size)
int rte_rawdev_xstats_get (uint16_t dev_id, const unsigned int ids[], uint64_t values[], unsigned int n)
uint64_t rte_rawdev_xstats_by_name_get (uint16_t dev_id, const char *name, unsigned int *id)
int rte_rawdev_xstats_reset (uint16_t dev_id, const uint32_t ids[], uint32_t nb_ids)
int rte_rawdev_firmware_status_get (uint16_t dev_id, rte_rawdev_obj_t status_info)
int rte_rawdev_firmware_version_get (uint16_t dev_id, rte_rawdev_obj_t version_info)
int rte_rawdev_firmware_load (uint16_t dev_id, rte_rawdev_obj_t firmware_image)
int rte_rawdev_firmware_unload (uint16_t dev_id)
int rte_rawdev_selftest (uint16_t dev_id)</code></pre><h2>Detailed Description</h2>
<p>Generic device abstraction APIs.</p>

<p>This API allow applications to configure and use generic devices having no specific type already available in DPDK.</p>
<p>Definition in file <b>rte_rawdev.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_RAW_DEV_XSTATS_NAME_SIZE 64</h3>
<p>Maximum name length for extended statistics counters</p>
<p>Definition at line <b>443</b> of file <b>rte_rawdev.h</b>.</p> <h2>Function Documentation</h2> <h3>uint8_t rte_rawdev_count (void )</h3>
<p>Get the total number of raw devices that have been successfully initialised.</p>

<p><b>Returns</b></p>
<p>The total number of usable raw devices.</p> <h3>int rte_rawdev_get_dev_id (const char * name)</h3>
<p>Get the device identifier for the named raw device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Raw device name to select the raw device identifier.</p>
<p><b>Returns</b></p>
<p>Returns raw device identifier on success.</p><dl> 
<dt>•</dt> 
<dd>&lt;0: Failure to find named raw device.</dd>
</dl> <h3>int rte_rawdev_socket_id (uint16_t dev_id)</h3>
<p>Return the NUMA socket to which a device is connected.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p>
<p>The NUMA socket id to which the device is connected or a default of zero if the socket could not be determined. -(-EINVAL) dev_id value is out of range.</p> <h3>int rte_rawdev_info_get (uint16_t dev_id, struct rte_rawdev_info * dev_info, size_t dev_private_size)</h3>
<p>Retrieve the contextual information of a raw device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>dev_info</i> A pointer to a structure of type <i>rte_rawdev_info</i> to be filled with the contextual information of the device. The dev_info-&gt;dev_private field should point to an appropriate buffer space for holding the device- specific info for that hardware. If the dev_private field is set to NULL, then the device-specific info function will not be called and only basic information about the device will be returned. This can be used to safely query the type of a rawdev instance without needing to know the size of the private data to return.
<br/>
<i>dev_private_size</i> The length of the memory space pointed to by dev_private in dev_info. This should be set to the size of the expected private structure to be returned, and may be checked by drivers to ensure the expected struct type is provided.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver updates the contextual information of the raw device</li> <li>&lt;0: Error code returned by the driver info get function.</li>
</ul> <h3>int rte_rawdev_configure (uint16_t dev_id, struct rte_rawdev_info * dev_conf, size_t dev_private_size)</h3>
<p>Configure a raw device.</p>

<p>This function must be invoked first before any other function in the API. This function can also be re-invoked when a device is in the stopped state.</p>

<p>The caller may use <b>rte_rawdev_info_get()</b> to get the capability of each resources available for this raw device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device to configure.
<br/>
<i>dev_conf</i> The raw device configuration structure encapsulated into rte_rawdev_info object. It is assumed that the opaque object has enough information which the driver/implementation can use to configure the device. It is also assumed that once the configuration is done, a queue_id type field can be used to refer to some arbitrary internal representation of a queue.
<br/>
<i>dev_private_size</i> The length of the memory space pointed to by dev_private in dev_info. This should be set to the size of the expected private structure to be used by the driver, and may be checked by drivers to ensure the expected struct type is provided.</p>
<p><b>Returns</b></p> <ul> <li>0: Success, device configured.</li> <li>&lt;0: Error code returned by the driver configuration function.</li>
</ul> <h3>int rte_rawdev_queue_conf_get (uint16_t dev_id, uint16_t queue_id, rte_rawdev_obj_t queue_conf, size_t queue_conf_size)</h3>
<p>Retrieve the current configuration information of a raw queue designated by its <i>queue_id</i> from the raw driver for a raw device.</p>

<p>This function intended to be used in conjunction with rte_raw_queue_setup() where caller needs to set up the queue by overriding few default values.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the raw queue to get the configuration information. The value must be in the range [0, nb_raw_queues - 1] previously supplied to <b>rte_rawdev_configure()</b>.
<br/>
<i>queue_conf</i> The pointer to the default raw queue configuration data.
<br/>
<i>queue_conf_size</i> The size of the structure pointed to by queue_conf</p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver updates the default raw queue configuration data.</li> <li>&lt;0: Error code returned by the driver info get function.</li>
</ul> <p><b>See also</b></p>
<p>rte_raw_queue_setup()</p> <h3>int rte_rawdev_queue_setup (uint16_t dev_id, uint16_t queue_id, rte_rawdev_obj_t queue_conf, size_t queue_conf_size)</h3>
<p>Allocate and set up a raw queue for a raw device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the raw queue to setup. The value must be in the range [0, nb_raw_queues - 1] previously supplied to <b>rte_rawdev_configure()</b>.
<br/>
<i>queue_conf</i> The pointer to the configuration data to be used for the raw queue. NULL value is allowed, in which case default configuration used.
<br/>
<i>queue_conf_size</i> The size of the structure pointed to by queue_conf</p>
<p><b>See also</b></p>
<p><b>rte_rawdev_queue_conf_get()</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, raw queue correctly set up.</li> <li>&lt;0: raw queue configuration failed</li>
</ul> <h3>int rte_rawdev_queue_release (uint16_t dev_id, uint16_t queue_id)</h3>
<p>Release and deallocate a raw queue from a raw device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_id</i> The index of the raw queue to release. The value must be in the range [0, nb_raw_queues - 1] previously supplied to <b>rte_rawdev_configure()</b>.</p>
<p><b>See also</b></p>
<p><b>rte_rawdev_queue_conf_get()</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, raw queue released.</li> <li>&lt;0: raw queue configuration failed</li>
</ul> <h3>uint16_t rte_rawdev_queue_count (uint16_t dev_id)</h3>
<p>Get the number of raw queues on a specific raw device</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Raw device identifier.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The number of configured raw queues</dd>
</dl> <h3>int rte_rawdev_start (uint16_t dev_id)</h3>
<p>Start a raw device.</p>

<p>The device start step is the last one and consists of setting the raw queues to start accepting the raws and schedules to raw ports.</p>

<p>On success, all basic functions exported by the API (raw enqueue, raw dequeue and so on) can be invoked.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Raw device identifier</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0: Success, device started. &lt; 0: Failure</dd>
</dl> <h3>void rte_rawdev_stop (uint16_t dev_id)</h3>
<p>Stop a raw device. The device can be restarted with a call to <b>rte_rawdev_start()</b></p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Raw device identifier.</p> <h3>int rte_rawdev_close (uint16_t dev_id)</h3>
<p>Close a raw device. The device cannot be restarted after this call.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Raw device identifier</p>
<p><b>Returns</b></p> <ul> <li>0 on successfully closing device</li> <li>&lt;0 on failure to close device</li> <li>(-EAGAIN) if device is busy</li>
</ul> <h3>int rte_rawdev_reset (uint16_t dev_id)</h3>
<p>Reset a raw device. This is different from cycle of rte_rawdev_start-&gt;rte_rawdev_stop in the sense similar to hard or soft reset.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Raw device identifiers</p>
<p><b>Returns</b></p>
<p>0 for successful reset, !0 for failure in resetting</p> <h3>int rte_rawdev_dump (uint16_t dev_id, FILE * f)</h3>
<p>Dump internal information about <i>dev_id</i> to the FILE* provided in <i>f</i>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>f</i> A pointer to a file for output</p>
<p><b>Returns</b></p> <ul> <li>0: on success</li> <li>&lt;0: on failure.</li>
</ul> <h3>int rte_rawdev_get_attr (uint16_t dev_id, const char * attr_name, uint64_t * attr_value)</h3>
<p>Get an attribute value from implementation. Attribute is an opaque handle agreed upon between application and PMD.</p>

<p>Implementations are expected to maintain an array of attribute-value pairs based on application calls. Memory management for this structure is shared responsibility of implementation and application.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device to configure.
<br/>
<i>attr_name</i> Opaque object representing an attribute in implementation.
<br/>
<i>attr_value</i> [out] Opaque response to the attribute value. In case of error, this remains untouched. This is double pointer of void type.</p>
<p><b>Returns</b></p>
<p>0 for success !0 Error; attr_value remains untouched in case of error.</p> <h3>int rte_rawdev_set_attr (uint16_t dev_id, const char * attr_name, const uint64_t attr_value)</h3>
<p>Set an attribute value. Attribute is an opaque handle agreed upon between application and PMD.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device to configure.
<br/>
<i>attr_name</i> Opaque object representing an attribute in implementation.
<br/>
<i>attr_value</i> Value of the attribute represented by attr_name</p>
<p><b>Returns</b></p>
<p>0 for success !0 Error</p> <h3>int rte_rawdev_enqueue_buffers (uint16_t dev_id, struct rte_rawdev_buf ** buffers, unsigned int count, rte_rawdev_obj_t context)</h3>
<p>Enqueue a stream of buffers to the device.</p>

<p>Rather than specifying a queue, this API passes along an opaque object to the driver implementation. That object can be a queue or any other contextual information necessary for the device to enqueue buffers.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device to configure.
<br/>
<i>buffers</i> Collection of buffers for enqueuing
<br/>
<i>count</i> Count of buffers to enqueue
<br/>
<i>context</i> Opaque context information.</p>
<p><b>Returns</b></p>
<p>&gt;=0 for buffers enqueued !0 for failure. Whether partial enqueue is failure or success is defined between app and driver implementation.</p> <h3>int rte_rawdev_dequeue_buffers (uint16_t dev_id, struct rte_rawdev_buf ** buffers, unsigned int count, rte_rawdev_obj_t context)</h3>
<p>Dequeue a stream of buffers from the device.</p>

<p>Rather than specifying a queue, this API passes along an opaque object to the driver implementation. That object can be a queue or any other contextual information necessary for the device to dequeue buffers.</p>

<p>Application should have allocated enough space to store count response buffers. Releasing buffers dequeued is responsibility of the application.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device to configure.
<br/>
<i>buffers</i> Collection of buffers dequeued
<br/>
<i>count</i> Max buffers expected to be dequeued
<br/>
<i>context</i> Opaque context information.</p>
<p><b>Returns</b></p>
<p>&gt;=0 for buffers dequeued !0 for failure. Whether partial enqueue is failure or success is defined between app and driver implementation.</p> <h3>int rte_rawdev_xstats_names_get (uint16_t dev_id, struct <b>rte_rawdev_xstats_name</b> * xstats_names, unsigned int size)</h3>
<p>Retrieve names of extended statistics of a raw device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the raw device.
<br/>
<i>xstats_names</i> Block of memory to insert names into. Must be at least size in capacity. If set to NULL, function returns required capacity.
<br/>
<i>size</i> Capacity of xstats_names (number of names).</p>
<p><b>Returns</b></p> <ul> <li>positive value lower or equal to size: success. The return value is the number of entries filled in the stats table.</li> <li>positive value higher than size: error, the given statistics table is too small. The return value corresponds to the size that should be given to succeed. The entries in the table are not valid and shall not be used by the caller.</li> <li>negative value on error: -ENODEV for invalid <i>dev_id</i> -ENOTSUP if the device doesn't support this function.</li>
</ul> <h3>int rte_rawdev_xstats_get (uint16_t dev_id, const unsigned int ids[], uint64_t values[], unsigned int n)</h3>
<p>Retrieve extended statistics of a raw device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>ids</i> The id numbers of the stats to get. The ids can be got from the stat position in the stat list from rte_rawdev_get_xstats_names(), or by using rte_rawdev_get_xstats_by_name()
<br/>
<i>values</i> The values for each stats request by ID.
<br/>
<i>n</i> The number of stats requested</p>
<p><b>Returns</b></p> <ul> <li>positive value: number of stat entries filled into the values array</li> <li>negative value on error: -ENODEV for invalid <i>dev_id</i> -ENOTSUP if the device doesn't support this function.</li>
</ul> <h3>uint64_t rte_rawdev_xstats_by_name_get (uint16_t dev_id, const char * name, unsigned int * id)</h3>
<p>Retrieve the value of a single stat by requesting it by name.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device
<br/>
<i>name</i> The stat name to retrieve
<br/>
<i>id</i> If non-NULL, the numerical id of the stat will be returned, so that further requests for the stat can be got using rte_rawdev_xstats_get, which will be faster as it doesn't need to scan a list of names for the stat. If the stat cannot be found, the id returned will be (unsigned)-1.</p>
<p><b>Returns</b></p> <ul> <li>positive value or zero: the stat value</li> <li>negative value: -EINVAL if stat not found, -ENOTSUP if not supported.</li>
</ul> <h3>int rte_rawdev_xstats_reset (uint16_t dev_id, const uint32_t ids[], uint32_t nb_ids)</h3>
<p>Reset the values of the xstats of the selected component in the device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device
<br/>
<i>ids</i> Selects specific statistics to be reset. When NULL, all statistics will be reset. If non-NULL, must point to array of at least <i>nb_ids</i> size.
<br/>
<i>nb_ids</i> The number of ids available from the <i>ids</i> array. Ignored when ids is NULL.</p>
<p><b>Returns</b></p> <ul> <li>zero: successfully reset the statistics to zero</li> <li>negative value: -EINVAL invalid parameters, -ENOTSUP if not supported.</li>
</ul> <h3>int rte_rawdev_firmware_status_get (uint16_t dev_id, rte_rawdev_obj_t status_info)</h3>
<p>Get Firmware status of the device.. Returns a memory allocated by driver/implementation containing status information block. It is responsibility of caller to release the buffer.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Raw device identifier
<br/>
<i>status_info</i> Pointer to status information area. Caller is responsible for releasing the memory associated.</p>
<p><b>Returns</b></p>
<p>0 for success, !0 for failure, status_info argument state is undefined</p> <h3>int rte_rawdev_firmware_version_get (uint16_t dev_id, rte_rawdev_obj_t version_info)</h3>
<p>Get Firmware version of the device. Returns a memory allocated by driver/implementation containing version information block. It is responsibility of caller to release the buffer.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Raw device identifier
<br/>
<i>version_info</i> Pointer to version information area. Caller is responsible for releasing the memory associated.</p>
<p><b>Returns</b></p>
<p>0 for success, !0 for failure, version_info argument state is undefined</p> <h3>int rte_rawdev_firmware_load (uint16_t dev_id, rte_rawdev_obj_t firmware_image)</h3>
<p>Load firmware on the device. TODO: In future, methods like directly flashing from file too can be supported.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Raw device identifier
<br/>
<i>firmware_image</i> Pointer to buffer containing image binary data</p>
<p><b>Returns</b></p>
<p>0 for successful load !0 for failure to load the provided image, or image incorrect.</p> <h3>int rte_rawdev_firmware_unload (uint16_t dev_id)</h3>
<p>Unload firmware from the device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Raw device identifiers</p>
<p><b>Returns</b></p>
<p>0 for successful Unload !0 for failure in unloading</p> <h3>int rte_rawdev_selftest (uint16_t dev_id)</h3>
<p>Trigger the rawdev self test.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device</p>
<p><b>Returns</b></p> <ul> <li>0: Selftest successful</li> <li>-ENOTSUP if the device doesn't support selftest</li> <li>other values &lt; 0 on failure.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
