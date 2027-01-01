---
title: "rte_dev_event_callback_unregister(3)"
name: "rte_dev_event_callback_unregister"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dev_event_callback_unregister/"
description: "rte_dev.h"
---

<p>rte_dev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_log.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_mem_resource struct rte_dev_iterator</p><h3>Typedefs</h3><pre><code>typedef int(* rte_dev_cmp_t) (const struct rte_device *dev, const void *data)
typedef void *(* rte_dev_iterate_t) (const void *start, const char *devstr, const struct rte_dev_iterator *it)</code></pre><h3>Enumerations</h3><p>enum rte_dev_event_type { RTE_DEV_EVENT_ADD, RTE_DEV_EVENT_REMOVE, RTE_DEV_EVENT_MAX } enum rte_dev_policy</p><h3>Functions</h3><pre><code>const char * rte_driver_name (const struct rte_driver *driver)
const struct rte_bus * rte_dev_bus (const struct rte_device *dev)
const char * rte_dev_bus_info (const struct rte_device *dev)
const struct rte_devargs * rte_dev_devargs (const struct rte_device *dev)
const struct rte_driver * rte_dev_driver (const struct rte_device *dev)
const char * rte_dev_name (const struct rte_device *dev)
int rte_dev_numa_node (const struct rte_device *dev)
int rte_dev_is_probed (const struct rte_device *dev)
int rte_eal_hotplug_add (const char *busname, const char *devname, const char *drvargs)
int rte_dev_probe (const char *devargs)
int rte_eal_hotplug_remove (const char *busname, const char *devname)
int rte_dev_remove (struct rte_device *dev)
int rte_dev_iterator_init (struct rte_dev_iterator *it, const char *str)
struct rte_device * rte_dev_iterator_next (struct rte_dev_iterator *it)
int rte_dev_event_callback_register (const char *device_name, rte_dev_event_cb_fn cb_fn, void *cb_arg)
int rte_dev_event_callback_unregister (const char *device_name, rte_dev_event_cb_fn cb_fn, void *cb_arg)
void rte_dev_event_callback_process (const char *device_name, enum rte_dev_event_type event)
int rte_dev_event_monitor_start (void)
int rte_dev_event_monitor_stop (void)
int rte_dev_hotplug_handle_enable (void)
int rte_dev_hotplug_handle_disable (void)
int rte_dev_dma_map (struct rte_device *dev, void *addr, uint64_t iova, size_t len)
int rte_dev_dma_unmap (struct rte_device *dev, void *addr, uint64_t iova, size_t len)</code></pre><h2>Detailed Description</h2>
<p>RTE PMD Registration Interface</p>

<p>This file manages the list of device drivers.</p>
<p>Definition in file <b>rte_dev.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_dev_cmp_t) (const struct rte_device *dev, const void *data)</h3>
<p>Device comparison function.</p>

<p>This type of function is used to compare an rte_device with arbitrary data.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Device handle.
<br/>
<i>data</i> Data to compare against. The type of this parameter is determined by the kind of comparison performed by the function.</p>
<p><b>Returns</b></p>
<p>0 if the device matches the data. !0 if the device does not match. &lt;0 if ordering is possible and the device is lower than the data. &gt;0 if ordering is possible and the device is greater than the data.</p>
<p>Definition at line <b>233</b> of file <b>rte_dev.h</b>.</p> <h3><b>typedef</b> void *(* rte_dev_iterate_t) (const void *start, const char *devstr, const struct <b>rte_dev_iterator</b> *it)</h3>
<p>Device iteration function.</p>

<p>Find the next device matching properties passed in parameters. The function takes an additional start parameter, that is used as starting context when relevant.</p>

<p>The function returns the current element in the iteration. This return value will potentially be used as a start parameter in subsequent calls to the function.</p>

<p>The additional iterator parameter is only there if a specific implementation needs additional context. It must not be modified by the iteration function itself.</p>

<p><b>Parameters</b></p>
<p><i>start</i> Starting iteration context.
<br/>
<i>devstr</i> Device description string.
<br/>
<i>it</i> Device iterator.</p>
<p><b>Returns</b></p>
<p>The address of the current element matching the device description string.</p>
<p>Definition at line <b>278</b> of file <b>rte_dev.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_dev_event_type</b></h3>
<p>The device event type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_DEV_EVENT_ADD </i></b></dt> 
<dd>device being added</dd> 
<dt><b><i>RTE_DEV_EVENT_REMOVE </i></b></dt> 
<dd>device being removed</dd> 
<dt><b><i>RTE_DEV_EVENT_MAX </i></b></dt> 
<dd>max value of this enum</dd>
</dl>
<p>Definition at line <b>34</b> of file <b>rte_dev.h</b>.</p> <h3>enum <b>rte_dev_policy</b></h3>
<p>Device policies.</p>
<p>Definition at line <b>47</b> of file <b>rte_dev.h</b>.</p> <h2>Function Documentation</h2> <h3>const char * rte_driver_name (const struct rte_driver * driver)</h3>
<p>Retrieve a driver name.</p>

<p><b>Parameters</b></p>
<p><i>driver</i> A pointer to a driver structure.</p>
<p><b>Returns</b></p>
<p>A pointer to the driver name string.</p> <h3>const struct rte_bus * rte_dev_bus (const struct rte_device * dev)</h3>
<p>Retrieve a device bus.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> A pointer to a device structure.</p>
<p><b>Returns</b></p>
<p>A pointer to this device bus.</p> <h3>const char * rte_dev_bus_info (const struct rte_device * dev)</h3>
<p>Retrieve bus specific information for a device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> A pointer to a device structure.</p>
<p><b>Returns</b></p>
<p>A string describing this device or NULL if none is available.</p> <h3>const struct <b>rte_devargs</b> * rte_dev_devargs (const struct rte_device * dev)</h3>
<p>Retrieve a device arguments.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> A pointer to a device structure.</p>
<p><b>Returns</b></p>
<p>A pointer to this device devargs.</p> <h3>const struct rte_driver * rte_dev_driver (const struct rte_device * dev)</h3>
<p>Retrieve a device driver.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> A pointer to a device structure.</p>
<p><b>Returns</b></p>
<p>A pointer to this device driver.</p> <h3>const char * rte_dev_name (const struct rte_device * dev)</h3>
<p>Retrieve a device name.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> A pointer to a device structure.</p>
<p><b>Returns</b></p>
<p>A pointer to this device name.</p> <h3>int rte_dev_numa_node (const struct rte_device * dev)</h3>
<p>Retrieve a device numa node.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> A pointer to a device structure.</p>
<p><b>Returns</b></p>
<p>A pointer to this device numa node.</p> <h3>int rte_dev_is_probed (const struct rte_device * dev)</h3>
<p>Query status of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Generic device pointer.</p>
<p><b>Returns</b></p>
<p>(int)true if already probed successfully, 0 otherwise.</p> <h3>int rte_eal_hotplug_add (const char * busname, const char * devname, const char * drvargs)</h3>
<p>Hotplug add a given device to a specific bus.</p>

<p>In multi-process, it will request other processes to add the same device. A failure, in any process, will rollback the action</p>

<p><b>Parameters</b></p>
<p><i>busname</i> The bus name the device is added to.
<br/>
<i>devname</i> The device name. Based on this device name, eal will identify a driver capable of handling it and pass it to the driver probing function.
<br/>
<i>drvargs</i> Device arguments to be passed to the driver.</p>
<p><b>Returns</b></p>
<p>0 on success, negative on error.</p> <h3>int rte_dev_probe (const char * devargs)</h3>
<p>Add matching devices.</p>

<p>In multi-process, it will request other processes to add the same device. A failure, in any process, will rollback the action</p>

<p><b>Parameters</b></p>
<p><i>devargs</i> Device arguments including bus, class and driver properties.</p>
<p><b>Returns</b></p>
<p>0 on success, negative on error.</p> <h3>int rte_eal_hotplug_remove (const char * busname, const char * devname)</h3>
<p>Hotplug remove a given device from a specific bus.</p>

<p>In multi-process, it will request other processes to remove the same device. A failure, in any process, will rollback the action</p>

<p><b>Parameters</b></p>
<p><i>busname</i> The bus name the device is removed from.
<br/>
<i>devname</i> The device name being removed.</p>
<p><b>Returns</b></p>
<p>0 on success, negative on error.</p> <h3>int rte_dev_remove (struct rte_device * dev)</h3>
<p>Remove one device.</p>

<p>In multi-process, it will request other processes to remove the same device. A failure, in any process, will rollback the action</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Data structure of the device to remove.</p>
<p><b>Returns</b></p>
<p>0 on success, negative on error.</p> <h3>int rte_dev_iterator_init (struct <b>rte_dev_iterator</b> * it, const char * str)</h3>
<p>Initializes a device iterator.</p>

<p>This iterator allows accessing a list of devices matching a criteria. The device matching is made among all buses and classes currently registered, filtered by the device description given as parameter.</p>

<p>This function will not allocate any memory. It is safe to stop the iteration at any moment and let the iterator go out of context.</p>

<p><b>Parameters</b></p>
<p><i>it</i> Device iterator handle.
<br/>
<i>str</i> Device description string.</p>
<p><b>Returns</b></p>
<p>0 on successful initialization. &lt;0 on error.</p> <h3>struct rte_device * rte_dev_iterator_next (struct <b>rte_dev_iterator</b> * it)</h3>
<p>Iterates on a device iterator.</p>

<p>Generates a new rte_device handle corresponding to the next element in the list described in comprehension by the iterator.</p>

<p>The next object is returned, and the iterator is updated.</p>

<p><b>Parameters</b></p>
<p><i>it</i> Device iterator handle.</p>
<p><b>Returns</b></p>
<p>An rte_device handle if found. NULL if an error occurred (rte_errno is set). NULL if no device could be found (rte_errno is not set).</p> <h3>int rte_dev_event_callback_register (const char * device_name, rte_dev_event_cb_fn cb_fn, void * cb_arg)</h3>
<p>It registers the callback for the specific device. Multiple callbacks can be registered at the same time.</p>

<p><b>Parameters</b></p>
<p><i>device_name</i> The device name, that is the param name of the struct rte_device, null value means for all devices.
<br/>
<i>cb_fn</i> callback address.
<br/>
<i>cb_arg</i> address of parameter for callback.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_dev_event_callback_unregister (const char * device_name, rte_dev_event_cb_fn cb_fn, void * cb_arg)</h3>
<p>It unregisters the callback according to the specified device.</p>

<p><b>Parameters</b></p>
<p><i>device_name</i> The device name, that is the param name of the struct rte_device, null value means for all devices and their callbacks.
<br/>
<i>cb_fn</i> callback address.
<br/>
<i>cb_arg</i> address of parameter for callback, (void *)-1 means to remove all registered which has the same callback address.</p>
<p><b>Returns</b></p> <ul> <li>On success, return the number of callback entities removed.</li> <li>On failure, a negative value.</li>
</ul> <h3>void rte_dev_event_callback_process (const char * device_name, enum <b>rte_dev_event_type</b> event)</h3>
<p>Executes all the user application registered callbacks for the specific device.</p>

<p><b>Parameters</b></p>
<p><i>device_name</i> The device name.
<br/>
<i>event</i> the device event type.</p> <h3>int rte_dev_event_monitor_start (void )</h3>
<p>Start the device event monitoring.</p>

<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_dev_event_monitor_stop (void )</h3>
<p>Stop the device event monitoring.</p>

<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_dev_hotplug_handle_enable (void )</h3>
<p>Enable hotplug handling for devices.</p>

<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_dev_hotplug_handle_disable (void )</h3>
<p>Disable hotplug handling for devices.</p>

<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_dev_dma_map (struct rte_device * dev, void * addr, uint64_t iova, size_t len)</h3>
<p>Device level DMA map function. After a successful call, the memory segment will be mapped to the given device.</p>

<p><b>Note</b></p>
<p>: Memory must be registered in advance using rte_extmem_* APIs.</p>
<p><b>Parameters</b></p>
<p><i>dev</i> Device pointer.
<br/>
<i>addr</i> Virtual address to map.
<br/>
<i>iova</i> IOVA address to map.
<br/>
<i>len</i> Length of the memory segment being mapped.</p>
<p><b>Returns</b></p>
<p>0 if mapping was successful. Negative value and rte_errno is set otherwise.</p> <h3>int rte_dev_dma_unmap (struct rte_device * dev, void * addr, uint64_t iova, size_t len)</h3>
<p>Device level DMA unmap function. After a successful call, the memory segment will no longer be accessible by the given device.</p>

<p><b>Note</b></p>
<p>: Memory must be registered in advance using rte_extmem_* APIs.</p>
<p><b>Parameters</b></p>
<p><i>dev</i> Device pointer.
<br/>
<i>addr</i> Virtual address to unmap.
<br/>
<i>iova</i> IOVA address to unmap.
<br/>
<i>len</i> Length of the memory segment being mapped.</p>
<p><b>Returns</b></p>
<p>0 if un-mapping was successful. Negative value and rte_errno is set otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
