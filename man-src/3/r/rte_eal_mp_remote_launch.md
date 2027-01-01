---
title: "rte_eal_mp_remote_launch(3)"
name: "rte_eal_mp_remote_launch"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eal_mp_remote_launch/"
description: "rte_launch.h"
---

<p>rte_launch.h</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef int lcore_function_t(void *)</code></pre><h3>Enumerations</h3><p>enum rte_lcore_state_t { WAIT, RUNNING } enum rte_rmt_call_main_t { SKIP_MAIN = 0, CALL_MAIN }</p><h3>Functions</h3><pre><code>int rte_eal_remote_launch (lcore_function_t *f, void *arg, unsigned worker_id)
int rte_eal_mp_remote_launch (lcore_function_t *f, void *arg, enum rte_rmt_call_main_t call_main)
enum rte_lcore_state_t rte_eal_get_lcore_state (unsigned int worker_id)
int rte_eal_wait_lcore (unsigned worker_id)
void rte_eal_mp_wait_lcore (void)</code></pre><h2>Detailed Description</h2>
<p>Launch tasks on other lcores</p>
<p>Definition in file <b>rte_launch.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int lcore_function_t(void *)</h3>
<p>Definition of a remote launch function.</p>
<p>Definition at line <b>31</b> of file <b>rte_launch.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_lcore_state_t</b></h3>
<p>State of an lcore.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>WAIT </i></b></dt> 
<dd>waiting for new command</dd> 
<dt><b><i>RUNNING </i></b></dt> 
<dd>executing command</dd>
</dl>
<p>Definition at line <b>21</b> of file <b>rte_launch.h</b>.</p> <h3>enum <b>rte_rmt_call_main_t</b></h3>
<p>This enum indicates whether the main core must execute the handler launched on all logical cores.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>SKIP_MAIN </i></b></dt> 
<dd>lcore handler not executed by main core.</dd> 
<dt><b><i>CALL_MAIN </i></b></dt> 
<dd>lcore handler executed by main core.</dd>
</dl>
<p>Definition at line <b>73</b> of file <b>rte_launch.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_eal_remote_launch (<b>lcore_function_t</b> * f, void * arg, unsigned worker_id)</h3>
<p>Launch a function on another lcore.</p>

<p>To be executed on the MAIN lcore only.</p>

<p>Sends a message to a worker lcore (identified by the worker_id) that is in the WAIT state (this is true after the first call to <b>rte_eal_init()</b>). This can be checked by first calling rte_eal_wait_lcore(worker_id).</p>

<p>When the remote lcore receives the message, it switches to the RUNNING state, then calls the function f with argument arg. Once the execution is done, the remote lcore switches to WAIT state and the return value of f is stored in a local variable to be read using <b>rte_eal_wait_lcore()</b>.</p>

<p>The MAIN lcore returns as soon as the message is sent and knows nothing about the completion of f.</p>

<p>Note: This function is not designed to offer optimum performance. It is just a practical way to launch a function on another lcore at initialization time.</p>

<p><b>Parameters</b></p>
<p><i>f</i> The function to be called.
<br/>
<i>arg</i> The argument for the function.
<br/>
<i>worker_id</i> The identifier of the lcore on which the function should be executed.</p>
<p><b>Returns</b></p> <ul> <li>0: Success. Execution of function f started on the remote lcore.</li> <li>(-EBUSY): The remote lcore is not in a WAIT state.</li> <li>(-EPIPE): Error reading or writing pipe to worker thread</li>
</ul> <h3>int rte_eal_mp_remote_launch (<b>lcore_function_t</b> * f, void * arg, enum <b>rte_rmt_call_main_t</b> call_main)</h3>
<p>Launch a function on all lcores.</p>

<p>Check that each WORKER lcore is in a WAIT state, then call <b>rte_eal_remote_launch()</b> for each lcore.</p>

<p><b>Parameters</b></p>
<p><i>f</i> The function to be called.
<br/>
<i>arg</i> The argument for the function.
<br/>
<i>call_main</i> If call_main set to SKIP_MAIN, the MAIN lcore does not call the function. If call_main is set to CALL_MAIN, the function is also called on main before returning. In any case, the main lcore returns as soon as it finished its job and knows nothing about the completion of f on the other lcores.</p>
<p><b>Returns</b></p> <ul> <li>0: Success. Execution of function f started on all remote lcores.</li> <li>(-EBUSY): At least one remote lcore is not in a WAIT state. In this case, no message is sent to any of the lcores.</li>
</ul> <h3>enum <b>rte_lcore_state_t</b> rte_eal_get_lcore_state (unsigned int worker_id)</h3>
<p>Get the state of the lcore identified by worker_id.</p>

<p>To be executed on the MAIN lcore only.</p>

<p><b>Parameters</b></p>
<p><i>worker_id</i> The identifier of the lcore.</p>
<p><b>Returns</b></p>
<p>The state of the lcore.</p> <h3>int rte_eal_wait_lcore (unsigned worker_id)</h3>
<p>Wait until an lcore finishes its job.</p>

<p>To be executed on the MAIN lcore only.</p>

<p>If the lcore identified by the worker_id is in RUNNING state, wait until the lcore finishes its job and moves to the WAIT state.</p>

<p><b>Parameters</b></p>
<p><i>worker_id</i> The identifier of the lcore.</p>
<p><b>Returns</b></p> <ul> <li>0: If the remote launch function was never called on the lcore identified by the worker_id.</li> <li>The value that was returned by the previous remote launch function call.</li>
</ul> <h3>void rte_eal_mp_wait_lcore (void )</h3>
<p>Wait until all lcores finish their jobs.</p>

<p>To be executed on the MAIN lcore only. Issue an <b>rte_eal_wait_lcore()</b> for every lcore. The return values are ignored.</p>

<p>After a call to <b>rte_eal_mp_wait_lcore()</b>, the caller can assume that all worker lcores are in a WAIT state.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
