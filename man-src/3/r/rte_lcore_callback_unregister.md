---
title: "rte_lcore_callback_unregister(3)"
name: "rte_lcore_callback_unregister"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_lcore_callback_unregister/"
description: "rte_lcore.h"
---

<p>rte_lcore.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_per_lcore.h&gt;
#include &lt;rte_eal.h&gt;
#include &lt;rte_launch.h&gt;
#include &lt;rte_thread.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_lcore_usage</p><h3>Macros</h3><pre><code>#define LCORE_ID_ANY UINT32_MAX
#define RTE_LCORE_FOREACH(i)
#define RTE_LCORE_FOREACH_WORKER(i)</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_lcore_init_cb) (unsigned int lcore_id, void *arg)
typedef void(* rte_lcore_uninit_cb) (unsigned int lcore_id, void *arg)
typedef int(* rte_lcore_iterate_cb) (unsigned int lcore_id, void *arg)
typedef int(* rte_lcore_usage_cb) (unsigned int lcore_id, struct rte_lcore_usage *usage)</code></pre><h3>Enumerations</h3><p>enum rte_lcore_role_t</p><h3>Functions</h3><pre><code>RTE_DECLARE_PER_LCORE (unsigned, _lcore_id)
enum rte_lcore_role_t rte_eal_lcore_role (unsigned int lcore_id)
int rte_lcore_has_role (unsigned int lcore_id, enum rte_lcore_role_t role)
static unsigned rte_lcore_id (void)
unsigned int rte_get_main_lcore (void)
unsigned int rte_lcore_count (void)
int rte_lcore_index (int lcore_id)
unsigned int rte_socket_id (void)
unsigned int rte_socket_count (void)
int rte_socket_id_by_idx (unsigned int idx)
unsigned int rte_lcore_to_socket_id (unsigned int lcore_id)
int rte_lcore_to_cpu_id (int lcore_id)
rte_cpuset_t rte_lcore_cpuset (unsigned int lcore_id)
int rte_lcore_is_enabled (unsigned int lcore_id)
unsigned int rte_get_next_lcore (unsigned int i, int skip_main, int wrap)
void * rte_lcore_callback_register (const char *name, rte_lcore_init_cb init, rte_lcore_uninit_cb uninit, void *arg)
void rte_lcore_callback_unregister (void *handle)
int rte_lcore_iterate (rte_lcore_iterate_cb cb, void *arg)
void rte_lcore_register_usage_cb (rte_lcore_usage_cb cb)
void rte_lcore_dump (FILE *f)
int rte_thread_register (void)
void rte_thread_unregister (void)</code></pre><h2>Detailed Description</h2>
<p>API for lcore and socket manipulation</p>
<p>Definition in file <b>rte_lcore.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define LCORE_ID_ANY UINT32_MAX</h3>
<p>Any lcore.</p>
<p>Definition at line <b>26</b> of file <b>rte_lcore.h</b>.</p> <h3>#define RTE_LCORE_FOREACH( i)</h3>
<p><b>Value:</b></p>
<pre>    for (i = rte_get_next_lcore(-1, 0, 0);              \
         i &lt; RTE_MAX_LCORE;                     \
         i = rte_get_next_lcore(i, 0, 0))</pre>

<p>Macro to browse all running lcores.</p>
<p>Definition at line <b>216</b> of file <b>rte_lcore.h</b>.</p> <h3>#define RTE_LCORE_FOREACH_WORKER( i)</h3>
<p><b>Value:</b></p>
<pre>    for (i = rte_get_next_lcore(-1, 1, 0);              \
         i &lt; RTE_MAX_LCORE;                     \
         i = rte_get_next_lcore(i, 1, 0))</pre>

<p>Macro to browse all running lcores except the main lcore.</p>
<p>Definition at line <b>224</b> of file <b>rte_lcore.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_lcore_init_cb) (unsigned int lcore_id, void *arg)</h3>
<p>Callback prototype for initializing lcores.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The lcore to consider.
<br/>
<i>arg</i> An opaque pointer passed at callback registration.</p>
<p><b>Returns</b></p> <ul> <li>-1 when refusing this operation,</li> <li>0 otherwise.</li>
</ul> <p>Definition at line <b>240</b> of file <b>rte_lcore.h</b>.</p> <h3><b>typedef</b> void(* rte_lcore_uninit_cb) (unsigned int lcore_id, void *arg)</h3>
<p>Callback prototype for uninitializing lcores.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The lcore to consider.
<br/>
<i>arg</i> An opaque pointer passed at callback registration.</p>
<p>Definition at line <b>250</b> of file <b>rte_lcore.h</b>.</p> <h3><b>typedef</b> int(* rte_lcore_iterate_cb) (unsigned int lcore_id, void *arg)</h3>
<p>Callback prototype for iterating over lcores.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The lcore to consider.
<br/>
<i>arg</i> An opaque pointer coming from the caller.</p>
<p><b>Returns</b></p> <ul> <li>0 lets the iteration continue.</li> <li>!0 makes the iteration stop.</li>
</ul> <p>Definition at line <b>308</b> of file <b>rte_lcore.h</b>.</p> <h3><b>typedef</b> int(* rte_lcore_usage_cb) (unsigned int lcore_id, struct <b>rte_lcore_usage</b> *usage)</h3>
<p>Callback to allow applications to report lcore usage.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The lcore to consider.
<br/>
<i>usage</i> Counters representing this lcore usage. This can never be NULL.</p>
<p><b>Returns</b></p> <ul> <li>0 if fields in usage were updated successfully. The fields that the application does not support must not be modified.</li> <li>a negative value if the information is not available or if any error occurred.</li>
</ul> <p>Definition at line <b>358</b> of file <b>rte_lcore.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_lcore_role_t</b></h3>
<p>The lcore role (used in RTE or not).</p>
<p>Definition at line <b>33</b> of file <b>rte_lcore.h</b>.</p> <h2>Function Documentation</h2> <h3>RTE_DECLARE_PER_LCORE (unsigned , _lcore_id )</h3>
<p>Per thread &quot;lcore id&quot;.</p> <h3>enum <b>rte_lcore_role_t</b> rte_eal_lcore_role (unsigned int lcore_id)</h3>
<p>Get a lcore's role.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The identifier of the lcore, which MUST be between 0 and RTE_MAX_LCORE-1.</p>
<p><b>Returns</b></p>
<p>The role of the lcore.</p> <h3>int rte_lcore_has_role (unsigned int lcore_id, enum <b>rte_lcore_role_t</b> role)</h3>
<p>Test if the core supplied has a specific role</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The identifier of the lcore, which MUST be between 0 and RTE_MAX_LCORE-1.
<br/>
<i>role</i> The role to be checked against.</p>
<p><b>Returns</b></p>
<p>Boolean value: positive if test is true; otherwise returns 0.</p> <h3>unsigned rte_lcore_id (void ) [inline], [static]</h3>
<p>Return the Application thread ID of the execution unit.</p>

<p>Note: in most cases the lcore id returned here will also correspond to the processor id of the CPU on which the thread is pinned, this will not be the case if the user has explicitly changed the thread to core affinities using --lcores EAL argument e.g. --lcores '(0-3)@10' to run threads with lcore IDs 0, 1, 2 and 3 on physical core 10..</p>

<p><b>Returns</b></p>
<p>Logical core ID (in EAL thread or registered non-EAL thread) or LCORE_ID_ANY (in unregistered non-EAL thread)</p>
<p>Definition at line <b>78</b> of file <b>rte_lcore.h</b>.</p> <h3>unsigned int rte_get_main_lcore (void )</h3>
<p>Get the id of the main lcore</p>

<p><b>Returns</b></p>
<p>the id of the main lcore</p> <h3>unsigned int rte_lcore_count (void )</h3>
<p>Return the number of execution units (lcores) on the system.</p>

<p><b>Returns</b></p>
<p>the number of execution units (lcores) on the system.</p> <h3>int rte_lcore_index (int lcore_id)</h3>
<p>Return the index of the lcore starting from zero.</p>

<p>When option -c or -l is given, the index corresponds to the order in the list. For example: -l 22,18 lcore 22 has index 0, and 18 has index 1.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The targeted lcore, or -1 for the current one.</p>
<p><b>Returns</b></p>
<p>The relative index, or -1 if not enabled.</p> <h3>unsigned int rte_socket_id (void )</h3>
<p>Return the ID of NUMA node of the logical core we are running on.</p>
<p><b>Returns</b></p>
<p>the ID of current lcoreid's NUMA node</p> <h3>unsigned int rte_socket_count (void )</h3>
<p>Return number of NUMA nodes detected on the system.</p>

<p>Note that number of nodes may not be correspondent to their NUMA ID's: for example, a system may report two NUMA ID's, but the actual NUMA ID's may be 0 and 8.</p>

<p><b>Returns</b></p>
<p>the number of NUMA ID's as recognized by EAL</p> <h3>int rte_socket_id_by_idx (unsigned int idx)</h3>
<p>Return socket id with a particular index.</p>

<p>This will return socket id at a particular position in list of all detected NUMA node ID's. For example, on a machine with NUMA nodes [0, 8], passing 1 as a parameter will return 8.</p>

<p><b>Parameters</b></p>
<p><i>idx</i> index of NUMA node ID to return</p>
<p><b>Returns</b></p> <ul> <li>NUMA node ID as recognized by EAL</li> <li>-1 on error, with errno set to EINVAL</li>
</ul> <h3>unsigned int rte_lcore_to_socket_id (unsigned int lcore_id)</h3>
<p>Get the ID of the NUMA node of the specified lcore</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> the targeted lcore, which MUST be between 0 and RTE_MAX_LCORE-1.</p>
<p><b>Returns</b></p>
<p>the ID of lcoreid's NUMA node</p> <h3>int rte_lcore_to_cpu_id (int lcore_id)</h3>
<p>Return the id of the lcore on a socket starting from zero.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The targeted lcore, or -1 for the current one.</p>
<p><b>Returns</b></p>
<p>The relative index, or -1 if not enabled.</p> <h3>rte_cpuset_t rte_lcore_cpuset (unsigned int lcore_id)</h3>
<p>Return the cpuset for a given lcore.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> the targeted lcore, which MUST be between 0 and RTE_MAX_LCORE-1.</p>
<p><b>Returns</b></p>
<p>The cpuset of that lcore</p> <h3>int rte_lcore_is_enabled (unsigned int lcore_id)</h3>
<p>Test if an lcore is enabled.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The identifier of the lcore, which MUST be between 0 and RTE_MAX_LCORE-1.</p>
<p><b>Returns</b></p>
<p>True if the given lcore is enabled; false otherwise.</p> <h3>unsigned int rte_get_next_lcore (unsigned int i, int skip_main, int wrap)</h3>
<p>Get the next enabled lcore ID.</p>

<p><b>Parameters</b></p>
<p><i>i</i> The current lcore (reference).
<br/>
<i>skip_main</i> If true, do not return the ID of the main lcore.
<br/>
<i>wrap</i> If true, go back to 0 when RTE_MAX_LCORE is reached; otherwise, return RTE_MAX_LCORE.</p>
<p><b>Returns</b></p>
<p>The next lcore_id or RTE_MAX_LCORE if not found.</p> <h3>void * rte_lcore_callback_register (const char * name, <b>rte_lcore_init_cb</b> init, <b>rte_lcore_uninit_cb</b> uninit, void * arg)</h3>
<p>Register callbacks invoked when initializing and uninitializing a lcore.</p>

<p>This function calls the init callback with all initialized lcores. Any error reported by the init callback triggers a rollback calling the uninit callback for each lcore. If this step succeeds, the callbacks are put in the lcore callbacks list that will get called for each lcore allocation/release.</p>

<p>Note: callbacks execution is serialised under a write lock protecting the lcores and callbacks list.</p>

<p><b>Parameters</b></p>
<p><i>name</i> A name serving as a small description for this callback.
<br/>
<i>init</i> The callback invoked when a lcore_id is initialized. init can be NULL.
<br/>
<i>uninit</i> The callback invoked when a lcore_id is uninitialized. uninit can be NULL.
<br/>
<i>arg</i> An optional argument that gets passed to the callback when it gets invoked.</p>
<p><b>Returns</b></p>
<p>On success, returns an opaque pointer for the registered object. On failure (either memory allocation issue in the function itself or an error is returned by the init callback itself), returns NULL.</p> <h3>void rte_lcore_callback_unregister (void * handle)</h3>
<p>Unregister callbacks previously registered with rte_lcore_callback_register.</p>

<p>This function calls the uninit callback with all initialized lcores. The callbacks are then removed from the lcore callbacks list.</p>

<p><b>Parameters</b></p>
<p><i>handle</i> The handle pointer returned by a former successful call to rte_lcore_callback_register.</p> <h3>int rte_lcore_iterate (<b>rte_lcore_iterate_cb</b> cb, void * arg)</h3>
<p>Iterate on all active lcores (ROLE_RTE, ROLE_SERVICE and ROLE_NON_EAL). No modification on the lcore states is allowed in the callback.</p>

<p>Note: as opposed to init/uninit callbacks, iteration callbacks can be invoked in parallel as they are run under a read lock protecting the lcores and callbacks list.</p>

<p><b>Parameters</b></p>
<p><i>cb</i> The callback that gets passed each lcore.
<br/>
<i>arg</i> An opaque pointer passed to cb.</p>
<p><b>Returns</b></p>
<p>Same return code as the callback last invocation (see <b>rte_lcore_iterate_cb</b> description).</p> <h3>void rte_lcore_register_usage_cb (<b>rte_lcore_usage_cb</b> cb)</h3>
<p>Register a callback from an application to be called in <b>rte_lcore_dump()</b> and the /eal/lcore/info telemetry endpoint handler. Applications are expected to report lcore usage statistics via this callback.</p>

<p>If a callback was already registered, it can be replaced with another callback or unregistered with NULL. The previously registered callback may remain in use for an undetermined period of time.</p>

<p><b>Parameters</b></p>
<p><i>cb</i> The callback function.</p> <h3>void rte_lcore_dump (FILE * f)</h3>
<p>List all lcores.</p>

<p><b>Parameters</b></p>
<p><i>f</i> The output stream where the dump should be sent.</p> <h3>int rte_thread_register (void )</h3>
<p>Register current non-EAL thread as a lcore.</p>

<p><b>Note</b></p>
<p>This API is not compatible with the multi-process feature:</p><ul> <li>if a primary process registers a non-EAL thread, then no secondary process will initialise.</li> <li>if a secondary process initialises successfully, trying to register a non-EAL thread from either primary or secondary processes will always end up with the thread getting LCORE_ID_ANY as lcore.</li>
</ul> <p><b>Returns</b></p>
<p>On success, return 0; otherwise return -1 with rte_errno set.</p> <h3>void rte_thread_unregister (void )</h3>
<p>Unregister current thread and release lcore if one was associated.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
