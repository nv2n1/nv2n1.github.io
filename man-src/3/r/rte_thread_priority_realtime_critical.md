---
title: "RTE_THREAD_PRIORITY_REALTIME_CRITICAL(3)"
name: "rte_thread_priority_realtime_critical"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_thread_priority_realtime_critical/"
description: "rte_thread.h"
---

<p>rte_thread.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_os.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_thread_t struct rte_thread_attr_t</p><h3>Macros</h3><pre><code>#define RTE_THREAD_NAME_SIZE 16
#define RTE_THREAD_INTERNAL_PREFIX 'dpdk-'
#define RTE_THREAD_INTERNAL_NAME_SIZE 11</code></pre><h3>Typedefs</h3><pre><code>typedef uint32_t(* rte_thread_func) (void *arg)
typedef struct eal_tls_key * rte_thread_key</code></pre><h3>Enumerations</h3><p>enum rte_thread_priority { RTE_THREAD_PRIORITY_NORMAL = 0, RTE_THREAD_PRIORITY_REALTIME_CRITICAL = 1 }</p><h3>Functions</h3><pre><code>int rte_thread_create (rte_thread_t *thread_id, const rte_thread_attr_t *thread_attr, rte_thread_func thread_func, void *arg)
int rte_thread_create_control (rte_thread_t *thread, const char *name, rte_thread_func thread_func, void *arg)
__rte_internal int rte_thread_create_internal_control (rte_thread_t *id, const char *name, rte_thread_func func, void *arg)
int rte_thread_join (rte_thread_t thread_id, uint32_t *value_ptr)
int rte_thread_detach (rte_thread_t thread_id)
rte_thread_t rte_thread_self (void)
void rte_thread_set_name (rte_thread_t thread_id, const char *thread_name)
__rte_internal void rte_thread_set_prefixed_name (rte_thread_t id, const char *name)
int rte_thread_equal (rte_thread_t t1, rte_thread_t t2)
int rte_thread_attr_init (rte_thread_attr_t *attr)
int rte_thread_attr_set_priority (rte_thread_attr_t *thread_attr, enum rte_thread_priority priority)
int rte_thread_attr_set_affinity (rte_thread_attr_t *thread_attr, rte_cpuset_t *cpuset)
int rte_thread_attr_get_affinity (rte_thread_attr_t *thread_attr, rte_cpuset_t *cpuset)
int rte_thread_set_affinity_by_id (rte_thread_t thread_id, const rte_cpuset_t *cpuset)
int rte_thread_get_affinity_by_id (rte_thread_t thread_id, rte_cpuset_t *cpuset)
int rte_thread_set_affinity (rte_cpuset_t *cpusetp)
void rte_thread_get_affinity (rte_cpuset_t *cpusetp)
int rte_thread_get_priority (rte_thread_t thread_id, enum rte_thread_priority *priority)
int rte_thread_set_priority (rte_thread_t thread_id, enum rte_thread_priority priority)
int rte_thread_key_create (rte_thread_key *key, void(*destructor)(void *))
int rte_thread_key_delete (rte_thread_key key)
int rte_thread_value_set (rte_thread_key key, const void *value)
void * rte_thread_value_get (rte_thread_key key)
__rte_internal void rte_thread_mutex_init_shared (pthread_mutex_t *mutex)</code></pre><h2>Detailed Description</h2>
<p>Threading functions</p>

<p>Simple threads functionality supplied by EAL.</p>
<p>Definition in file <b>rte_thread.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_THREAD_NAME_SIZE 16</h3>
<p>Maximum thread name length (including '\0').</p>
<p>Definition at line <b>28</b> of file <b>rte_thread.h</b>.</p> <h3>#define RTE_THREAD_INTERNAL_PREFIX 'dpdk-'</h3>
<p>Thread name prefix automatically added to all internal threads.</p>
<p>Definition at line <b>33</b> of file <b>rte_thread.h</b>.</p> <h3>#define RTE_THREAD_INTERNAL_NAME_SIZE 11</h3>
<p>Maximum internal thread name length (including '\0').</p>
<p>Definition at line <b>35</b> of file <b>rte_thread.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint32_t(* rte_thread_func) (void *arg)</h3>
<p>Thread function</p>

<p>Function pointer to thread start routine.</p>

<p><b>Parameters</b></p>
<p><i>arg</i> Argument passed to <b>rte_thread_create()</b>.</p>
<p><b>Returns</b></p>
<p>Thread function exit value.</p>
<p>Definition at line <b>54</b> of file <b>rte_thread.h</b>.</p> <h3><b>typedef</b> struct eal_tls_key* <b>rte_thread_key</b></h3>
<p>TLS key type, an opaque pointer.</p>
<p>Definition at line <b>79</b> of file <b>rte_thread.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_thread_priority</b></h3>
<p>Thread priority values.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_THREAD_PRIORITY_NORMAL </i></b></dt> 
<dd>normal thread priority, the default</dd> 
<dt><b><i>RTE_THREAD_PRIORITY_REALTIME_CRITICAL </i></b></dt> 
<dd>highest thread priority allowed</dd>
</dl>
<p>Definition at line <b>59</b> of file <b>rte_thread.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_thread_create (<b>rte_thread_t</b> * thread_id, const <b>rte_thread_attr_t</b> * thread_attr, <b>rte_thread_func</b> thread_func, void * arg)</h3>
<p>Create a new thread that will invoke the 'thread_func' routine.</p>

<p><b>Parameters</b></p>
<p><i>thread_id</i> A pointer that will store the id of the newly created thread.
<br/>
<i>thread_attr</i> Attributes that are used at the creation of the new thread.
<br/>
<i>thread_func</i> The routine that the new thread will invoke when starting execution.
<br/>
<i>arg</i> Argument to be passed to the 'thread_func' routine.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3>int rte_thread_create_control (<b>rte_thread_t</b> * thread, const char * name, <b>rte_thread_func</b> thread_func, void * arg)</h3>
<p>Create a control thread.</p>

<p>Creates a control thread with the given name and attributes. The affinity of the new thread is based on the CPU affinity retrieved at the time <b>rte_eal_init()</b> was called, the EAL threads are then excluded. If setting the name of the thread fails, the error is ignored and a debug message is logged.</p>

<p><b>Parameters</b></p>
<p><i>thread</i> Filled with the thread id of the new created thread.
<br/>
<i>name</i> The name of the control thread (max RTE_THREAD_NAME_SIZE characters including '\0').
<br/>
<i>thread_func</i> Function to be executed by the new thread.
<br/>
<i>arg</i> Argument passed to thread_func.</p>
<p><b>Returns</b></p>
<p>On success, returns 0; on error, it returns a negative value corresponding to the error number.</p> <h3>__rte_internal int rte_thread_create_internal_control (<b>rte_thread_t</b> * id, const char * name, <b>rte_thread_func</b> func, void * arg)</h3>
<p>Create an internal control thread.</p>

<p>Creates a control thread with the given name prefixed. If setting the name of the thread fails, the error is ignored and logged.</p>

<p>The affinity of the new thread is based on the CPU affinity retrieved at the time <b>rte_eal_init()</b> was called, the EAL threads are then excluded.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Filled with the thread ID of the new created thread.
<br/>
<i>name</i> The name of the control thread. See RTE_THREAD_INTERNAL_NAME_SIZE for maximum length. The name of the driver or library should be first, then followed by a hyphen and more details. It will be prefixed with RTE_THREAD_INTERNAL_PREFIX by this function.
<br/>
<i>func</i> Function to be executed by the new thread.
<br/>
<i>arg</i> Argument passed to func.</p>
<p><b>Returns</b></p>
<p>On success, returns 0; a negative value otherwise.</p> <h3>int rte_thread_join (<b>rte_thread_t</b> thread_id, uint32_t * value_ptr)</h3>
<p>Waits for the thread identified by 'thread_id' to terminate</p>

<p><b>Parameters</b></p>
<p><i>thread_id</i> The identifier of the thread.
<br/>
<i>value_ptr</i> Stores the exit status of the thread.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3>int rte_thread_detach (<b>rte_thread_t</b> thread_id)</h3>
<p>Indicate that the return value of the thread is not needed and all thread resources should be release when the thread terminates.</p>

<p><b>Parameters</b></p>
<p><i>thread_id</i> The id of the thread to be detached.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3><b>rte_thread_t</b> rte_thread_self (void )</h3>
<p>Get the id of the calling thread.</p>

<p><b>Returns</b></p>
<p>Return the thread id of the calling thread.</p> <h3>void rte_thread_set_name (<b>rte_thread_t</b> thread_id, const char * thread_name)</h3>
<p>Set the name of the thread.</p>

<p>This API is a noop if the underlying platform does not support setting the thread name or the platform-specific API used to set the thread name fails.</p>

<p><b>Parameters</b></p>
<p><i>thread_id</i> The id of the thread to set name.
<br/>
<i>thread_name</i> The name to set. Truncated to RTE_THREAD_NAME_SIZE, including terminating NUL if necessary.</p> <h3>__rte_internal void rte_thread_set_prefixed_name (<b>rte_thread_t</b> id, const char * name)</h3>
<p>Set the name of an internal thread with the common prefix.</p>

<p>This API is a noop if the underlying platform does not support setting the thread name, or if it fails.</p>

<p><b>Parameters</b></p>
<p><i>id</i> The ID of the thread to set name.
<br/>
<i>name</i> The name to set after being prefixed. See RTE_THREAD_INTERNAL_NAME_SIZE for maximum length. The name of the driver or library should be first, then followed by a hyphen and more details. It will be prefixed with RTE_THREAD_INTERNAL_PREFIX by this function.</p> <h3>int rte_thread_equal (<b>rte_thread_t</b> t1, <b>rte_thread_t</b> t2)</h3>
<p>Check if 2 thread ids are equal.</p>

<p><b>Parameters</b></p>
<p><i>t1</i> First thread id.
<br/>
<i>t2</i> Second thread id.</p>
<p><b>Returns</b></p>
<p>If the ids are equal, return nonzero. Otherwise, return 0.</p> <h3>int rte_thread_attr_init (<b>rte_thread_attr_t</b> * attr)</h3>
<p>Initialize the attributes of a thread. These attributes can be passed to the <b>rte_thread_create()</b> function that will create a new thread and set its attributes according to attr.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> Thread attributes to initialize.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3>int rte_thread_attr_set_priority (<b>rte_thread_attr_t</b> * thread_attr, enum <b>rte_thread_priority</b> priority)</h3>
<p>Set the thread priority value in the thread attributes pointed to by 'thread_attr'.</p>

<p><b>Parameters</b></p>
<p><i>thread_attr</i> Points to the thread attributes in which priority will be updated.
<br/>
<i>priority</i> Points to the value of the priority to be set.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3>int rte_thread_attr_set_affinity (<b>rte_thread_attr_t</b> * thread_attr, rte_cpuset_t * cpuset)</h3>
<p>Set the CPU affinity value in the thread attributes pointed to by 'thread_attr'.</p>

<p><b>Parameters</b></p>
<p><i>thread_attr</i> Points to the thread attributes in which affinity will be updated.
<br/>
<i>cpuset</i> Points to the value of the affinity to be set.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3>int rte_thread_attr_get_affinity (<b>rte_thread_attr_t</b> * thread_attr, rte_cpuset_t * cpuset)</h3>
<p>Get the value of CPU affinity that is set in the thread attributes pointed to by 'thread_attr'.</p>

<p><b>Parameters</b></p>
<p><i>thread_attr</i> Points to the thread attributes from which affinity will be retrieved.
<br/>
<i>cpuset</i> Pointer to the memory that will store the affinity.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3>int rte_thread_set_affinity_by_id (<b>rte_thread_t</b> thread_id, const rte_cpuset_t * cpuset)</h3>
<p>Set the affinity of thread 'thread_id' to the cpu set specified by 'cpuset'.</p>

<p><b>Parameters</b></p>
<p><i>thread_id</i> Id of the thread for which to set the affinity.
<br/>
<i>cpuset</i> Pointer to CPU affinity to set.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3>int rte_thread_get_affinity_by_id (<b>rte_thread_t</b> thread_id, rte_cpuset_t * cpuset)</h3>
<p>Get the affinity of thread 'thread_id' and store it in 'cpuset'.</p>

<p><b>Parameters</b></p>
<p><i>thread_id</i> Id of the thread for which to get the affinity.
<br/>
<i>cpuset</i> Pointer for storing the affinity value.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3>int rte_thread_set_affinity (rte_cpuset_t * cpusetp)</h3>
<p>Set core affinity of the current thread. Support both EAL and non-EAL thread and update TLS.</p>

<p><b>Parameters</b></p>
<p><i>cpusetp</i> Pointer to CPU affinity to set.</p>
<p><b>Returns</b></p>
<p>On success, return 0; otherwise return -1;</p> <h3>void rte_thread_get_affinity (rte_cpuset_t * cpusetp)</h3>
<p>Get core affinity of the current thread.</p>

<p><b>Parameters</b></p>
<p><i>cpusetp</i> Pointer to CPU affinity of current thread. It presumes input is not NULL, otherwise it causes panic.</p> <h3>int rte_thread_get_priority (<b>rte_thread_t</b> thread_id, enum <b>rte_thread_priority</b> * priority)</h3>
<p>Get the priority of a thread.</p>

<p><b>Parameters</b></p>
<p><i>thread_id</i> Id of the thread for which to get priority.
<br/>
<i>priority</i> Location to store the retrieved priority.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3>int rte_thread_set_priority (<b>rte_thread_t</b> thread_id, enum <b>rte_thread_priority</b> priority)</h3>
<p>Set the priority of a thread.</p>

<p><b>Parameters</b></p>
<p><i>thread_id</i> Id of the thread for which to set priority.
<br/>
<i>priority</i> Priority value to be set.</p>
<p><b>Returns</b></p>
<p>On success, return 0. On failure, return a positive errno-style error number.</p> <h3>int rte_thread_key_create (<b>rte_thread_key</b> * key, void(* destructor )(void *))</h3>
<p>Create a TLS data key visible to all threads in the process. the created key is later used to get/set a value. and optional destructor can be set to be called when a thread exits.</p>

<p><b>Parameters</b></p>
<p><i>key</i> Pointer to store the allocated key.
<br/>
<i>destructor</i> The function to be called when the thread exits. Ignored on Windows OS.</p>
<p><b>Returns</b></p>
<p>On success, zero. On failure, a negative number and an error number is set in rte_errno. rte_errno can be: ENOMEM - Memory allocation error. ENOEXEC - Specific OS error.</p> <h3>int rte_thread_key_delete (<b>rte_thread_key</b> key)</h3>
<p>Delete a TLS data key visible to all threads in the process.</p>

<p><b>Parameters</b></p>
<p><i>key</i> The key allocated by <b>rte_thread_key_create()</b>.</p>
<p><b>Returns</b></p>
<p>On success, zero. On failure, a negative number and an error number is set in rte_errno. rte_errno can be: EINVAL - Invalid parameter passed. ENOEXEC - Specific OS error.</p> <h3>int rte_thread_value_set (<b>rte_thread_key</b> key, const void * value)</h3>
<p>Set value bound to the TLS key on behalf of the calling thread.</p>

<p><b>Parameters</b></p>
<p><i>key</i> The key allocated by <b>rte_thread_key_create()</b>.
<br/>
<i>value</i> The value bound to the <b>rte_thread_key</b> key for the calling thread.</p>
<p><b>Returns</b></p>
<p>On success, zero. On failure, a negative number and an error number is set in rte_errno. rte_errno can be: EINVAL - Invalid parameter passed. ENOEXEC - Specific OS error.</p> <h3>void * rte_thread_value_get (<b>rte_thread_key</b> key)</h3>
<p>Get value bound to the TLS key on behalf of the calling thread.</p>

<p><b>Parameters</b></p>
<p><i>key</i> The key allocated by <b>rte_thread_key_create()</b>.</p>
<p><b>Returns</b></p>
<p>On success, value data pointer (can also be NULL). On failure, NULL and an error number is set in rte_errno. rte_errno can be: EINVAL - Invalid parameter passed. ENOEXEC - Specific OS error.</p> <h3>__rte_internal void rte_thread_mutex_init_shared (pthread_mutex_t * mutex)</h3>
<p>Initialize a pthread mutex for use in shared memory accessible by multiple DPDK processes.</p>

<p>Sets PTHREAD_PROCESS_SHARED so the mutex can synchronize threads across DPDK primary and secondary processes when the mutex resides in shared memory (e.g. hugepage memory).</p>

<p><b>Parameters</b></p>
<p><i>mutex</i> The mutex to initialize.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
