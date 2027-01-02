---
title: "rte_timer_subsystem_finalize(3)"
name: "rte_timer_subsystem_finalize"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_timer_subsystem_finalize/"
description: "rte_timer.h"
---

<p>rte_timer.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_spinlock.h&gt;</code></pre><h3>Data Structures</h3><p>union rte_timer_status struct rte_timer</p><h3>Macros</h3><pre><code>#define RTE_TIMER_STOP 0
#define RTE_TIMER_PENDING 1
#define RTE_TIMER_RUNNING 2
#define RTE_TIMER_CONFIG 3
#define RTE_TIMER_NO_OWNER -2
#define RTE_TIMER_INITIALIZER</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_timer_cb_t) (struct rte_timer *, void *)
typedef void(* rte_timer_alt_manage_cb_t) (struct rte_timer *tim)
typedef void(* rte_timer_stop_all_cb_t) (struct rte_timer *tim, void *arg)</code></pre><h3>Enumerations</h3><p>enum rte_timer_type</p><h3>Functions</h3><pre><code>int rte_timer_data_alloc (uint32_t *id_ptr)
int rte_timer_data_dealloc (uint32_t id)
int rte_timer_subsystem_init (void)
void rte_timer_subsystem_finalize (void)
void rte_timer_init (struct rte_timer *tim)
int rte_timer_reset (struct rte_timer *tim, uint64_t ticks, enum rte_timer_type type, unsigned tim_lcore, rte_timer_cb_t fct, void *arg)
void rte_timer_reset_sync (struct rte_timer *tim, uint64_t ticks, enum rte_timer_type type, unsigned tim_lcore, rte_timer_cb_t fct, void *arg)
int rte_timer_stop (struct rte_timer *tim)
void rte_timer_stop_sync (struct rte_timer *tim)
int rte_timer_pending (struct rte_timer *tim)
int64_t rte_timer_next_ticks (void)
int rte_timer_manage (void)
int rte_timer_dump_stats (FILE *f)
int rte_timer_alt_reset (uint32_t timer_data_id, struct rte_timer *tim, uint64_t ticks, enum rte_timer_type type, unsigned int tim_lcore, rte_timer_cb_t fct, void *arg)
int rte_timer_alt_stop (uint32_t timer_data_id, struct rte_timer *tim)
int rte_timer_alt_manage (uint32_t timer_data_id, unsigned int *poll_lcores, int n_poll_lcores, rte_timer_alt_manage_cb_t f)
int rte_timer_stop_all (uint32_t timer_data_id, unsigned int *walk_lcores, int nb_walk_lcores, rte_timer_stop_all_cb_t f, void *f_arg)
int rte_timer_alt_dump_stats (uint32_t timer_data_id, FILE *f)</code></pre><h2>Detailed Description</h2>
<p>RTE Timer</p>

<p>This library provides a timer service to RTE Data Plane execution units that allows the execution of callback functions asynchronously.</p>

<ul> <li>Timers can be periodic or single (one-shot).</li> <li>The timers can be loaded from one core and executed on another. This has to be specified in the call to <b>rte_timer_reset()</b>.</li> <li>High precision is possible. NOTE: this depends on the call frequency to <b>rte_timer_manage()</b> that check the timer expiration for the local core.</li> <li>If not used in an application, for improved performance, it can be disabled at compilation time by not calling the <b>rte_timer_manage()</b> to improve performance.</li>
</ul>
<p>The timer library uses the rte_get_hpet_cycles() function that uses the HPET, when available, to provide a reliable time reference. [HPET routines are provided by EAL, which falls back to using the chip TSC (time- stamp counter) as fallback when HPET is not available]</p>

<p>This library provides an interface to add, delete and restart a timer. The API is based on the BSD callout(9) API with a few differences.</p>

<p>See the RTE architecture documentation for more information about the design of this library.</p>
<p>Definition in file <b>rte_timer.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_TIMER_STOP 0</h3>
<p>State: timer is stopped.</p>
<p>Definition at line <b>47</b> of file <b>rte_timer.h</b>.</p> <h3>#define RTE_TIMER_PENDING 1</h3>
<p>State: timer is scheduled.</p>
<p>Definition at line <b>48</b> of file <b>rte_timer.h</b>.</p> <h3>#define RTE_TIMER_RUNNING 2</h3>
<p>State: timer function is running.</p>
<p>Definition at line <b>49</b> of file <b>rte_timer.h</b>.</p> <h3>#define RTE_TIMER_CONFIG 3</h3>
<p>State: timer is being configured.</p>
<p>Definition at line <b>50</b> of file <b>rte_timer.h</b>.</p> <h3>#define RTE_TIMER_NO_OWNER -2</h3>
<p>Timer has no owner.</p>
<p>Definition at line <b>52</b> of file <b>rte_timer.h</b>.</p> <h3>#define RTE_TIMER_INITIALIZER</h3>
<p><b>Value:</b></p>
<pre>        {                      \
        .status = {{                         \
            .state = RTE_TIMER_STOP,     \
            .owner = RTE_TIMER_NO_OWNER, \
        }},                                  \
    }</pre>

<p>A static initializer for a timer structure.</p>
<p>Definition at line <b>125</b> of file <b>rte_timer.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_timer_cb_t) (struct <b>rte_timer</b> *, void *)</h3>
<p>Callback function type for timer expiry.</p>
<p>Definition at line <b>91</b> of file <b>rte_timer.h</b>.</p> <h3><b>typedef</b> void(* rte_timer_alt_manage_cb_t) (struct <b>rte_timer</b> *tim)</h3>
<p>Callback function type for <b>rte_timer_alt_manage()</b>.</p>
<p>Definition at line <b>436</b> of file <b>rte_timer.h</b>.</p> <h3><b>typedef</b> void(* rte_timer_stop_all_cb_t) (struct <b>rte_timer</b> *tim, void *arg)</h3>
<p>Callback function type for <b>rte_timer_stop_all()</b>.</p>
<p>Definition at line <b>470</b> of file <b>rte_timer.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_timer_type</b></h3>
<p>Timer type: Periodic or single (one-shot).</p>
<p>Definition at line <b>57</b> of file <b>rte_timer.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_timer_data_alloc (uint32_t * id_ptr)</h3>
<p>Allocate a timer data instance in shared memory to track a set of pending timer lists.</p>

<p><b>Parameters</b></p>
<p><i>id_ptr</i> Pointer to variable into which to write the identifier of the allocated timer data instance.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-ENOSPC: maximum number of timer data instances already allocated</li>
</ul> <h3>int rte_timer_data_dealloc (uint32_t id)</h3>
<p>Deallocate a timer data instance.</p>

<p><b>Parameters</b></p>
<p><i>id</i> Identifier of the timer data instance to deallocate.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-EINVAL: invalid timer data instance identifier</li>
</ul> <h3>int rte_timer_subsystem_init (void )</h3>
<p>Initialize the timer library.</p>

<p>Initializes internal variables (list, locks and so on) for the RTE timer library.</p>

<p><b>Note</b></p>
<p>This function must be called in every process before using the library.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-ENOMEM: Unable to allocate memory needed to initialize timer subsystem</li> <li>-EALREADY: timer subsystem was already initialized. Not an error.</li>
</ul> <h3>void rte_timer_subsystem_finalize (void )</h3>
<p>Free timer subsystem resources.</p> <h3>void rte_timer_init (struct <b>rte_timer</b> * tim)</h3>
<p>Initialize a timer handle.</p>

<p>The <b>rte_timer_init()</b> function initializes the timer handle <i>tim</i> for use. No operations can be performed on a timer before it is initialized.</p>

<p><b>Parameters</b></p>
<p><i>tim</i> The timer to initialize.</p> <h3>int rte_timer_reset (struct <b>rte_timer</b> * tim, uint64_t ticks, enum <b>rte_timer_type</b> type, unsigned tim_lcore, <b>rte_timer_cb_t</b> fct, void * arg)</h3>
<p>Reset and start the timer associated with the timer handle.</p>

<p>The <b>rte_timer_reset()</b> function resets and starts the timer associated with the timer handle <i>tim</i>. When the timer expires after <i>ticks</i> HPET cycles, the function specified by <i>fct</i> will be called with the argument <i>arg</i> on core <i>tim_lcore</i>.</p>

<p>If the timer associated with the timer handle is already running (in the RUNNING state), the function will fail. The user has to check the return value of the function to see if there is a chance that the timer is in the RUNNING state.</p>

<p>If the timer is being configured on another core (the CONFIG state), it will also fail.</p>

<p>If the timer is pending or stopped, it will be rescheduled with the new parameters.</p>

<p><b>Parameters</b></p>
<p><i>tim</i> The timer handle.
<br/>
<i>ticks</i> The number of cycles (see rte_get_hpet_hz()) before the callback function is called.
<br/>
<i>type</i> The type can be either:</p><ul> <li>PERIODICAL: The timer is automatically reloaded after execution (returns to the PENDING state)</li> <li>SINGLE: The timer is one-shot, that is, the timer goes to a STOPPED state after execution.</li>
</ul>
<p><i>tim_lcore</i> The ID of the lcore where the timer callback function has to be executed. If tim_lcore is LCORE_ID_ANY, the timer library will launch it on a different core for each call (round-robin). <br/> <i>fct</i> The callback function of the timer. <br/> <i>arg</i> The user argument of the callback function.</p> <p><b>Returns</b></p> <ul> <li>0: Success; the timer is scheduled.</li> <li>(-1): Timer is in the RUNNING or CONFIG state.</li>
</ul> <h3>void rte_timer_reset_sync (struct <b>rte_timer</b> * tim, uint64_t ticks, enum <b>rte_timer_type</b> type, unsigned tim_lcore, <b>rte_timer_cb_t</b> fct, void * arg)</h3>
<p>Loop until <b>rte_timer_reset()</b> succeeds.</p>

<p>Reset and start the timer associated with the timer handle. Always succeed. See <b>rte_timer_reset()</b> for details.</p>

<p><b>Parameters</b></p>
<p><i>tim</i> The timer handle.
<br/>
<i>ticks</i> The number of cycles (see rte_get_hpet_hz()) before the callback function is called.
<br/>
<i>type</i> The type can be either:</p><ul> <li>PERIODICAL: The timer is automatically reloaded after execution (returns to the PENDING state)</li> <li>SINGLE: The timer is one-shot, that is, the timer goes to a STOPPED state after execution.</li>
</ul>
<p><i>tim_lcore</i> The ID of the lcore where the timer callback function has to be executed. If tim_lcore is LCORE_ID_ANY, the timer library will launch it on a different core for each call (round-robin). <br/> <i>fct</i> The callback function of the timer. <br/> <i>arg</i> The user argument of the callback function.</p> <p><b>Note</b></p>
<p>This API should not be called inside a timer's callback function to reset another timer; doing so could hang in certain scenarios. Instead, the <b>rte_timer_reset()</b> API can be called directly and its return code can be checked for success or failure.</p> <h3>int rte_timer_stop (struct <b>rte_timer</b> * tim)</h3>
<p>Stop a timer.</p>

<p>The <b>rte_timer_stop()</b> function stops the timer associated with the timer handle <i>tim</i>. It may fail if the timer is currently running or being configured.</p>

<p>If the timer is pending or stopped (for instance, already expired), the function will succeed. The timer handle tim must have been initialized using <b>rte_timer_init()</b>, otherwise, undefined behavior will occur.</p>

<p>This function can be called safely from a timer callback. If it succeeds, the timer is not referenced anymore by the timer library and the timer structure can be freed (even in the callback function).</p>

<p><b>Parameters</b></p>
<p><i>tim</i> The timer handle.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; the timer is stopped.</li> <li>(-1): The timer is in the RUNNING or CONFIG state.</li>
</ul> <h3>void rte_timer_stop_sync (struct <b>rte_timer</b> * tim)</h3>
<p>Loop until <b>rte_timer_stop()</b> succeeds.</p>

<p>After a call to this function, the timer identified by <i>tim</i> is stopped. See <b>rte_timer_stop()</b> for details.</p>

<p><b>Parameters</b></p>
<p><i>tim</i> The timer handle.</p>
<p><b>Note</b></p>
<p>This API should not be called inside a timer's callback function to stop another timer; doing so could hang in certain scenarios. Instead, the <b>rte_timer_stop()</b> API can be called directly and its return code can be checked for success or failure.</p> <h3>int rte_timer_pending (struct <b>rte_timer</b> * tim)</h3>
<p>Test if a timer is pending.</p>

<p>The <b>rte_timer_pending()</b> function tests the PENDING status of the timer handle <i>tim</i>. A PENDING timer is one that has been scheduled and whose function has not yet been called.</p>

<p><b>Parameters</b></p>
<p><i>tim</i> The timer handle.</p>
<p><b>Returns</b></p> <ul> <li>0: The timer is not pending.</li> <li>1: The timer is pending.</li>
</ul> <h3>int64_t rte_timer_next_ticks (void )</h3>
<p>Time until the next timer on the current lcore This function gives the ticks until the next timer will be active.</p>

<p><b>Returns</b></p> <ul> <li>-EINVAL: invalid timer data instance identifier</li> <li>-ENOENT: no timer pending</li> <li>0: a timer is pending and will run at next <b>rte_timer_manage()</b></li> <li>&gt;0: ticks until the next timer is ready</li>
</ul> <h3>int rte_timer_manage (void )</h3>
<p>Manage the timer list and execute callback functions.</p>

<p>This function must be called periodically from EAL lcores main_loop(). It browses the list of pending timers and runs all timers that are expired.</p>

<p>The precision of the timer depends on the call frequency of this function. However, the more often the function is called, the more CPU resources it will use.</p>

<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-EINVAL: timer subsystem not yet initialized</li>
</ul> <h3>int rte_timer_dump_stats (FILE * f)</h3>
<p>Dump statistics about timers.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>-EINVAL: timer subsystem not yet initialized</li>
</ul> <h3>int rte_timer_alt_reset (uint32_t timer_data_id, struct <b>rte_timer</b> * tim, uint64_t ticks, enum <b>rte_timer_type</b> type, unsigned int tim_lcore, <b>rte_timer_cb_t</b> fct, void * arg)</h3>
<p>This function is the same as <b>rte_timer_reset()</b>, except that it allows a caller to specify the rte_timer_data instance containing the list to which the timer should be added.</p>

<p><b>See also</b></p>
<p><b>rte_timer_reset()</b></p>
<p><b>Parameters</b></p>
<p><i>timer_data_id</i> An identifier indicating which instance of timer data should be used for this operation.
<br/>
<i>tim</i> The timer handle.
<br/>
<i>ticks</i> The number of cycles (see rte_get_hpet_hz()) before the callback function is called.
<br/>
<i>type</i> The type can be either:</p><ul> <li>PERIODICAL: The timer is automatically reloaded after execution (returns to the PENDING state)</li> <li>SINGLE: The timer is one-shot, that is, the timer goes to a STOPPED state after execution.</li>
</ul>
<p><i>tim_lcore</i> The ID of the lcore where the timer callback function has to be executed. If tim_lcore is LCORE_ID_ANY, the timer library will launch it on a different core for each call (round-robin). <br/> <i>fct</i> The callback function of the timer. This parameter can be NULL if (and only if) <b>rte_timer_alt_manage()</b> will be used to manage this timer. <br/> <i>arg</i> The user argument of the callback function.</p> <p><b>Returns</b></p> <ul> <li>0: Success; the timer is scheduled.</li> <li>(-1): Timer is in the RUNNING or CONFIG state.</li> <li>-EINVAL: invalid timer_data_id</li>
</ul> <h3>int rte_timer_alt_stop (uint32_t timer_data_id, struct <b>rte_timer</b> * tim)</h3>
<p>This function is the same as <b>rte_timer_stop()</b>, except that it allows a caller to specify the rte_timer_data instance containing the list from which this timer should be removed.</p>

<p><b>See also</b></p>
<p><b>rte_timer_stop()</b></p>
<p><b>Parameters</b></p>
<p><i>timer_data_id</i> An identifier indicating which instance of timer data should be used for this operation.
<br/>
<i>tim</i> The timer handle.</p>
<p><b>Returns</b></p> <ul> <li>0: Success; the timer is stopped.</li> <li>(-1): The timer is in the RUNNING or CONFIG state.</li> <li>-EINVAL: invalid timer_data_id</li>
</ul> <h3>int rte_timer_alt_manage (uint32_t timer_data_id, unsigned int * poll_lcores, int n_poll_lcores, <b>rte_timer_alt_manage_cb_t</b> f)</h3>
<p>Manage a set of timer lists and execute the specified callback function for all expired timers. This function is similar to <b>rte_timer_manage()</b>, except that it allows a caller to specify the timer_data instance that should be operated on, as well as a set of lcore IDs identifying which timer lists should be processed. Callback functions of individual timers are ignored.</p>

<p><b>See also</b></p>
<p><b>rte_timer_manage()</b></p>
<p><b>Parameters</b></p>
<p><i>timer_data_id</i> An identifier indicating which instance of timer data should be used for this operation.
<br/>
<i>poll_lcores</i> An array of lcore ids identifying the timer lists that should be processed. NULL is allowed - if NULL, the timer list corresponding to the lcore calling this routine is processed (same as <b>rte_timer_manage()</b>).
<br/>
<i>n_poll_lcores</i> The size of the poll_lcores array. If 'poll_lcores' is NULL, this parameter is ignored.
<br/>
<i>f</i> The callback function which should be called for all expired timers.</p>
<p><b>Returns</b></p> <ul> <li>0: success</li> <li>-EINVAL: invalid timer_data_id</li>
</ul> <h3>int rte_timer_stop_all (uint32_t timer_data_id, unsigned int * walk_lcores, int nb_walk_lcores, <b>rte_timer_stop_all_cb_t</b> f, void * f_arg)</h3>
<p>Walk the pending timer lists for the specified lcore IDs, and for each timer that is encountered, stop it and call the specified callback function to process it further.</p>

<p><b>Parameters</b></p>
<p><i>timer_data_id</i> An identifier indicating which instance of timer data should be used for this operation.
<br/>
<i>walk_lcores</i> An array of lcore ids identifying the timer lists that should be processed.
<br/>
<i>nb_walk_lcores</i> The size of the walk_lcores array.
<br/>
<i>f</i> The callback function which should be called for each timers. Can be NULL.
<br/>
<i>f_arg</i> An arbitrary argument that will be passed to f, if it is called.</p>
<p><b>Returns</b></p> <ul> <li>0: success</li> <li>EINVAL: invalid timer_data_id</li>
</ul> <h3>int rte_timer_alt_dump_stats (uint32_t timer_data_id, FILE * f)</h3>
<p>This function is the same as <b>rte_timer_dump_stats()</b>, except that it allows the caller to specify the rte_timer_data instance that should be used.</p>

<p><b>See also</b></p>
<p><b>rte_timer_dump_stats()</b></p>
<p><b>Parameters</b></p>
<p><i>timer_data_id</i> An identifier indicating which instance of timer data should be used for this operation.
<br/>
<i>f</i> A pointer to a file for output</p>
<p><b>Returns</b></p> <ul> <li>0: success</li> <li>-EINVAL: invalid timer_data_id</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
