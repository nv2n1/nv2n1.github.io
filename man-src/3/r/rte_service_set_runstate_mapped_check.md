---
title: "rte_service_set_runstate_mapped_check(3)"
name: "rte_service_set_runstate_mapped_check"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_service_set_runstate_mapped_check/"
description: "rte_service.h"
---

<p>rte_service.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_lcore.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_SERVICE_CAP_MT_SAFE (1 &lt;&lt; 0)
#define RTE_SERVICE_ATTR_CYCLES 0
#define RTE_SERVICE_ATTR_CALL_COUNT 1
#define RTE_SERVICE_ATTR_IDLE_CALL_COUNT 2
#define RTE_SERVICE_ATTR_ERROR_CALL_COUNT 3
#define RTE_SERVICE_LCORE_ATTR_LOOPS 0
#define RTE_SERVICE_LCORE_ATTR_CYCLES 1</code></pre><h3>Functions</h3><pre><code>uint32_t rte_service_get_count (void)
int32_t rte_service_get_by_name (const char *name, uint32_t *service_id)
const char * rte_service_get_name (uint32_t id)
int32_t rte_service_probe_capability (uint32_t id, uint32_t capability)
int32_t rte_service_map_lcore_set (uint32_t service_id, uint32_t lcore, uint32_t enable)
int32_t rte_service_map_lcore_get (uint32_t service_id, uint32_t lcore)
int32_t rte_service_runstate_set (uint32_t id, uint32_t runstate)
int32_t rte_service_runstate_get (uint32_t id)
int32_t rte_service_may_be_active (uint32_t id)
int32_t rte_service_set_runstate_mapped_check (uint32_t id, int32_t enable)
int32_t rte_service_run_iter_on_app_lcore (uint32_t id, uint32_t serialize_multithread_unsafe)
int32_t rte_service_lcore_start (uint32_t lcore_id)
int32_t rte_service_lcore_stop (uint32_t lcore_id)
int32_t rte_service_lcore_may_be_active (uint32_t lcore_id)
int32_t rte_service_lcore_add (uint32_t lcore)
int32_t rte_service_lcore_del (uint32_t lcore)
int32_t rte_service_lcore_count (void)
int32_t rte_service_lcore_reset_all (void)
int32_t rte_service_set_stats_enable (uint32_t id, int32_t enable)
int32_t rte_service_lcore_list (uint32_t array[], uint32_t n)
int32_t rte_service_lcore_count_services (uint32_t lcore)
int32_t rte_service_dump (FILE *f, uint32_t id)
int32_t rte_service_attr_get (uint32_t id, uint32_t attr_id, uint64_t *attr_value)
int32_t rte_service_attr_reset_all (uint32_t id)
int32_t rte_service_lcore_attr_get (uint32_t lcore, uint32_t attr_id, uint64_t *attr_value)
int32_t rte_service_lcore_attr_reset_all (uint32_t lcore)</code></pre><h2>Detailed Description</h2>
<p>Service functions</p>

<p>The service functionality provided by this header allows a DPDK component to indicate that it requires a function call in order for it to perform its processing.</p>

<p>An example usage of this functionality would be a component that registers a service to perform a particular packet processing duty: for example the eventdev software PMD. At startup the application requests all services that have been registered, and the cores in the service-coremask run the required services. The EAL removes these number of cores from the available runtime cores, and dedicates them to performing service-core workloads. The application has access to the remaining lcores as normal.</p>
<p>Definition in file <b>rte_service.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SERVICE_CAP_MT_SAFE (1 &lt;&lt; 0)</h3>
<p>When set, the service is capable of having multiple threads run it at the same time.</p>
<p>Definition at line <b>46</b> of file <b>rte_service.h</b>.</p> <h3>#define RTE_SERVICE_ATTR_CYCLES 0</h3>
<p>Returns the number of cycles that this service has consumed. Only cycles spent in non-idle calls (i.e., calls not returning -EAGAIN) count.</p>
<p>Definition at line <b>381</b> of file <b>rte_service.h</b>.</p> <h3>#define RTE_SERVICE_ATTR_CALL_COUNT 1</h3>
<p>Returns the total number of invocations of this service function (regardless of return value).</p>
<p>Definition at line <b>387</b> of file <b>rte_service.h</b>.</p> <h3>#define RTE_SERVICE_ATTR_IDLE_CALL_COUNT 2</h3>
<p>Returns the number of invocations of this service function where the service reported having not performed any useful work (i.e., returned -EAGAIN).</p>
<p>Definition at line <b>394</b> of file <b>rte_service.h</b>.</p> <h3>#define RTE_SERVICE_ATTR_ERROR_CALL_COUNT 3</h3>
<p>Returns the number of invocations of this service function where the service reported an error (i.e., the return value was neither 0 nor -EAGAIN).</p>
<p>Definition at line <b>401</b> of file <b>rte_service.h</b>.</p> <h3>#define RTE_SERVICE_LCORE_ATTR_LOOPS 0</h3>
<p>Returns the number of times the service runner has looped.</p>
<p>Definition at line <b>424</b> of file <b>rte_service.h</b>.</p> <h3>#define RTE_SERVICE_LCORE_ATTR_CYCLES 1</h3>
<p>Returns the total number of cycles that the lcore has spent on running services. Only non-idle calls (i.e., calls not returning -EAGAIN) count toward this total.</p>
<p>Definition at line <b>431</b> of file <b>rte_service.h</b>.</p> <h2>Function Documentation</h2> <h3>uint32_t rte_service_get_count (void )</h3>
<p>Return the number of services registered.</p>

<p><b>Returns</b></p>
<p>The number of services registered.</p> <h3>int32_t rte_service_get_by_name (const char * name, uint32_t * service_id)</h3>
<p>Return the id of a service by name.</p>

<p>This function provides the id of the service using the service name as lookup key. The service id is to be passed to other functions in the rte_service_* API.</p>

<p>Example usage:</p>

<pre>uint32_t service_id;
int32_t ret = rte_service_get_by_name(&quot;service_X&quot;, &amp;service_id);
if (ret) {
        // handle error
}
</pre>
<p><b>Parameters</b></p>
<p><i>name</i> The name of the service to retrieve
<br/>
<i>service_id</i> A pointer to a uint32_t, to be filled in with the id.</p>
<p><b>Return values</b></p>
<p><i>0</i> Success. The service id is provided in <i>service_id</i>.
<br/>
<i>-EINVAL</i> Null <i>service_id</i> pointer provided
<br/>
<i>-ENODEV</i> No such service registered</p> <h3>const char * rte_service_get_name (uint32_t id)</h3>
<p>Return the name of the service.</p>

<p><b>Returns</b></p>
<p>A pointer to the name of the service. The returned pointer remains in ownership of the service, and the application must not free it.</p> <h3>int32_t rte_service_probe_capability (uint32_t id, uint32_t capability)</h3>
<p>Check if a service has a specific capability.</p>

<p>This function returns if <i>service</i> has implements <i>capability</i>. See RTE_SERVICE_CAP_* defines for a list of valid capabilities.</p>
<p><b>Return values</b></p>
<p><i>1</i> Capability supported by this service instance
<br/>
<i>0</i> Capability not supported by this service instance</p> <h3>int32_t rte_service_map_lcore_set (uint32_t service_id, uint32_t lcore, uint32_t enable)</h3>
<p>Map or unmap a lcore to a service.</p>

<p>Each core can be added or removed from running a specific service. This function enables or disables <i>lcore</i> to run <i>service_id</i>.</p>

<p>If multiple cores are enabled on a service, a lock is used to ensure that only one core runs the service at a time. The exception to this is when a service indicates that it is multi-thread safe by setting the capability called RTE_SERVICE_CAP_MT_SAFE. With the multi-thread safe capability set, the service function can be run on multiple threads at the same time.</p>

<p>If the service is known to be mapped to a single lcore, setting the capability of the service to RTE_SERVICE_CAP_MT_SAFE can achieve better performance by avoiding the use of lock.</p>

<p><b>Parameters</b></p>
<p><i>service_id</i> the service to apply the lcore to
<br/>
<i>lcore</i> The lcore that will be mapped to service
<br/>
<i>enable</i> Zero to unmap or disable the core, non-zero to enable</p>
<p><b>Return values</b></p>
<p><i>0</i> lcore map updated successfully
<br/>
<i>-EINVAL</i> An invalid service or lcore was provided.</p> <h3>int32_t rte_service_map_lcore_get (uint32_t service_id, uint32_t lcore)</h3>
<p>Retrieve the mapping of an lcore to a service.</p>

<p><b>Parameters</b></p>
<p><i>service_id</i> the service to apply the lcore to
<br/>
<i>lcore</i> The lcore that will be mapped to service</p>
<p><b>Return values</b></p>
<p><i>1</i> lcore is mapped to service
<br/>
<i>0</i> lcore is not mapped to service
<br/>
<i>-EINVAL</i> An invalid service or lcore was provided.</p> <h3>int32_t rte_service_runstate_set (uint32_t id, uint32_t runstate)</h3>
<p>Set the runstate of the service.</p>

<p>Each service is either running or stopped. Setting a non-zero runstate enables the service to run, while setting runstate zero disables it.</p>

<p><b>Parameters</b></p>
<p><i>id</i> The id of the service
<br/>
<i>runstate</i> The run state to apply to the service</p>
<p><b>Return values</b></p>
<p><i>0</i> The service was successfully started
<br/>
<i>-EINVAL</i> Invalid service id</p> <h3>int32_t rte_service_runstate_get (uint32_t id)</h3>
<p>Get the runstate for the service with <i>id</i>. See <b>rte_service_runstate_set()</b> for details of runstates. A service can call this function to ensure that the application has indicated that it will receive CPU cycles. Either a service-core is mapped (default case), or the application has explicitly disabled the check that a service-cores is mapped to the service and takes responsibility to run the service manually using the available function <b>rte_service_run_iter_on_app_lcore()</b> to do so.</p>

<p><b>Return values</b></p>
<p><i>1</i> Service is running
<br/>
<i>0</i> Service is stopped
<br/>
<i>-EINVAL</i> Invalid service id</p> <h3>int32_t rte_service_may_be_active (uint32_t id)</h3>
<p>This function returns whether the service may be currently executing on at least one lcore, or definitely is not. This function can be used to determine if, after setting the service runstate to stopped, the service is still executing a service lcore.</p>

<p>Care must be taken if calling this function when the service runstate is running, since the result of this function may be incorrect by the time the function returns due to service cores running in parallel.</p>

<p><b>Return values</b></p>
<p><i>1</i> Service may be running on one or more lcores
<br/>
<i>0</i> Service is not running on any lcore
<br/>
<i>-EINVAL</i> Invalid service id</p> <h3>int32_t rte_service_set_runstate_mapped_check (uint32_t id, int32_t enable)</h3>
<p>Enable or disable the check for a service-core being mapped to the service. An application can disable the check when takes the responsibility to run a service itself using <b>rte_service_run_iter_on_app_lcore()</b>.</p>

<p><b>Parameters</b></p>
<p><i>id</i> The id of the service to set the check on
<br/>
<i>enable</i> When zero, the check is disabled. Non-zero enables the check.</p>
<p><b>Return values</b></p>
<p><i>0</i> Success
<br/>
<i>-EINVAL</i> Invalid service ID</p> <h3>int32_t rte_service_run_iter_on_app_lcore (uint32_t id, uint32_t serialize_multithread_unsafe)</h3>
<p>This function runs a service callback from a non-service lcore.</p>

<p>This function is designed to enable gradual porting to service cores, and to enable unit tests to verify a service behaves as expected.</p>

<p>When called, this function ensures that the service identified by <i>id</i> is safe to run on this lcore. Multi-thread safe services are invoked even if other cores are simultaneously running them as they are multi-thread safe.</p>

<p>Multi-thread unsafe services are handled depending on the variable <i>serialize_multithread_unsafe</i>:</p>
<ul> <li>When set, the function will check if a service is already being invoked on another lcore, refusing to run it and returning -EBUSY.</li> <li>When zero, the application takes responsibility to ensure that the service indicated by <i>id</i> is not going to be invoked by another lcore. This setting avoids atomic operations, so is likely to be more performant.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>id</i> The ID of the service to run
<br/>
<i>serialize_multithread_unsafe</i> This parameter indicates to the service cores library if it is required to use atomics to serialize access to mult-thread unsafe services. As there is an overhead in using atomics, applications can choose to enable or disable this feature</p>
<p>Note that any thread calling this function MUST be a DPDK EAL thread, as the <b>rte_lcore_id()</b> function is used to access internal data structures.</p>

<p><b>Return values</b></p>
<p><i>0</i> Service was run on the calling thread successfully
<br/>
<i>-EBUSY</i> Another lcore is executing the service, and it is not a multi-thread safe service, so the service was not run on this lcore
<br/>
<i>-ENOEXEC</i> Service is not in a run-able state
<br/>
<i>-EINVAL</i> Invalid service id</p> <h3>int32_t rte_service_lcore_start (uint32_t lcore_id)</h3>
<p>Start a service core.</p>

<p>Starting a core makes the core begin polling. Any services assigned to it will be run as fast as possible. The application must ensure that the lcore is in a launchable state: e.g. call rte_eal_lcore_wait() on the lcore_id before calling this function.</p>

<p><b>Return values</b></p>
<p><i>0</i> Success
<br/>
<i>-EINVAL</i> Failed to start core. The <i>lcore_id</i> passed in is not currently assigned to be a service core.</p> <h3>int32_t rte_service_lcore_stop (uint32_t lcore_id)</h3>
<p>Stop a service core.</p>

<p>Stopping a core makes the core become idle, but remains assigned as a service core. Note that the service lcore thread may not have returned from the service it is running when this API returns.</p>

<p>The <b>rte_service_lcore_may_be_active()</b> API can be used to check if the service lcore is * still active.</p>

<p><b>Return values</b></p>
<p><i>0</i> Success
<br/>
<i>-EINVAL</i> Invalid <i>lcore_id</i> provided
<br/>
<i>-EALREADY</i> Already stopped core
<br/>
<i>-EBUSY</i> Failed to stop core, as it would cause a service to not be run, as this is the only core currently running the service. The application must stop the service first, and then stop the lcore.</p> <h3>int32_t rte_service_lcore_may_be_active (uint32_t lcore_id)</h3>
<p>Reports if a service lcore is currently running.</p>

<p>This function returns if the core has finished service cores code, and has returned to EAL control. If <b>rte_service_lcore_stop()</b> has been called but the lcore has not returned to EAL yet, it might be required to wait and call this function again. The amount of time to wait before the core returns depends on the duration of the services being run.</p>

<p><b>Return values</b></p>
<p><i>0</i> Service thread is not active, and lcore has been returned to EAL.
<br/>
<i>1</i> Service thread is in the service core polling loop.
<br/>
<i>-EINVAL</i> Invalid <i>lcore_id</i> provided.</p> <h3>int32_t rte_service_lcore_add (uint32_t lcore)</h3>
<p>Adds lcore to the list of service cores.</p>

<p>This functions can be used at runtime in order to modify the service core mask.</p>

<p><b>Return values</b></p>
<p><i>0</i> Success
<br/>
<i>-EBUSY</i> lcore is busy, and not available for service core duty
<br/>
<i>-EALREADY</i> lcore is already added to the service core list
<br/>
<i>-EINVAL</i> Invalid lcore provided</p> <h3>int32_t rte_service_lcore_del (uint32_t lcore)</h3>
<p>Removes lcore from the list of service cores.</p>

<p>This can fail if the core is not stopped, see rte_service_core_stop().</p>

<p><b>Return values</b></p>
<p><i>0</i> Success
<br/>
<i>-EBUSY</i> Lcore is not stopped, stop service core before removing.
<br/>
<i>-EINVAL</i> failed to add lcore to service core mask.</p> <h3>int32_t rte_service_lcore_count (void )</h3>
<p>Retrieve the number of service cores currently available.</p>

<p>This function returns the integer count of service cores available. The service core count can be used in mapping logic when creating mappings from service cores to services.</p>

<p>See <b>rte_service_lcore_list()</b> for details on retrieving the lcore_id of each service core.</p>

<p><b>Returns</b></p>
<p>The number of service cores currently configured.</p> <h3>int32_t rte_service_lcore_reset_all (void )</h3>
<p>Resets all service core mappings. This does not remove the service cores from duty, just unmaps all services / cores, and stops() the service cores. The runstate of services is not modified.</p>

<p>The cores that are stopped with this call, are in WAIT state.</p>

<p><b>Return values</b></p>
<p><i>0</i> Success</p> <h3>int32_t rte_service_set_stats_enable (uint32_t id, int32_t enable)</h3>
<p>Enable or disable statistics collection for <i>service</i>.</p>

<p>This function enables per core, per-service cycle count collection.</p>
<p><b>Parameters</b></p>
<p><i>id</i> The service to enable statistics gathering on.
<br/>
<i>enable</i> Zero to disable statistics, non-zero to enable.</p>
<p><b>Return values</b></p>
<p><i>0</i> Success
<br/>
<i>-EINVAL</i> Invalid service pointer passed</p> <h3>int32_t rte_service_lcore_list (uint32_t array[], uint32_t n)</h3>
<p>Retrieve the list of currently enabled service cores.</p>

<p>This function fills in an application supplied array, with each element indicating the lcore_id of a service core.</p>

<p>Adding and removing service cores can be performed using <b>rte_service_lcore_add()</b> and <b>rte_service_lcore_del()</b>.</p>
<p><b>Parameters</b></p>
<p><i>array</i> An array of at least <b>rte_service_lcore_count()</b> items. If statically allocating the buffer, use RTE_MAX_LCORE.
<br/>
<i>n</i> The size of <i>array</i>.</p>
<p><b>Return values</b></p>
<p><i>&gt;=0</i> Number of service cores that have been populated in the array
<br/>
<i>-ENOMEM</i> The provided array is not large enough to fill in the service core list. No items have been populated, call this function with a size of at least rte_service_core_count() items.</p> <h3>int32_t rte_service_lcore_count_services (uint32_t lcore)</h3>
<p>Get the number of services running on the supplied lcore.</p>

<p><b>Parameters</b></p>
<p><i>lcore</i> Id of the service core.</p>
<p><b>Return values</b></p>
<p><i>&gt;=0</i> Number of services registered to this core.
<br/>
<i>-EINVAL</i> Invalid lcore provided
<br/>
<i>-ENOTSUP</i> The provided lcore is not a service core.</p> <h3>int32_t rte_service_dump (FILE * f, uint32_t id)</h3>
<p>Dumps any information available about the service. When id is UINT32_MAX, this function dumps info for all services.</p>

<p><b>Return values</b></p>
<p><i>0</i> Statistics have been successfully dumped
<br/>
<i>-EINVAL</i> Invalid service id provided</p> <h3>int32_t rte_service_attr_get (uint32_t id, uint32_t attr_id, uint64_t * attr_value)</h3>
<p>Get an attribute from a service.</p>

<p><b>Return values</b></p>
<p><i>0</i> Success, the attribute value has been written to <i>attr_value</i>. -EINVAL Invalid id, attr_id or attr_value was NULL.</p> <h3>int32_t rte_service_attr_reset_all (uint32_t id)</h3>
<p>Reset all attribute values of a service.</p>

<p><b>Parameters</b></p>
<p><i>id</i> The service to reset all statistics of</p>
<p><b>Return values</b></p>
<p><i>0</i> Successfully reset attributes -EINVAL Invalid service id provided</p> <h3>int32_t rte_service_lcore_attr_get (uint32_t lcore, uint32_t attr_id, uint64_t * attr_value)</h3>
<p>Get an attribute from a service core.</p>

<p><b>Parameters</b></p>
<p><i>lcore</i> Id of the service core.
<br/>
<i>attr_id</i> Id of the attribute to be retrieved.
<br/>
<i>attr_value</i> Pointer to storage in which to write retrieved value.</p>
<p><b>Return values</b></p>
<p><i>0</i> Success, the attribute value has been written to <i>attr_value</i>. -EINVAL Invalid lcore, attr_id or attr_value was NULL. -ENOTSUP lcore is not a service core.</p> <h3>int32_t rte_service_lcore_attr_reset_all (uint32_t lcore)</h3>
<p>Reset all attribute values of a service core.</p>

<p><b>Parameters</b></p>
<p><i>lcore</i> The service core to reset all the statistics of</p>
<p><b>Return values</b></p>
<p><i>0</i> Successfully reset attributes -EINVAL Invalid service id provided -ENOTSUP lcore is not a service core.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
