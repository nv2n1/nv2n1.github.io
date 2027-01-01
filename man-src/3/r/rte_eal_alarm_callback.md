---
title: "rte_eal_alarm_callback(3)"
name: "rte_eal_alarm_callback"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eal_alarm_callback/"
description: "rte_alarm.h"
---

<p>rte_alarm.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_eal_alarm_callback) (void *arg)</code></pre><h3>Functions</h3><pre><code>int rte_eal_alarm_set (uint64_t us, rte_eal_alarm_callback cb, void *cb_arg)
int rte_eal_alarm_cancel (rte_eal_alarm_callback cb_fn, void *cb_arg)</code></pre><h2>Detailed Description</h2>
<p>Alarm functions</p>

<p>Simple alarm-clock functionality supplied by eal. Does not require hpet support.</p>
<p>Definition in file <b>rte_alarm.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_eal_alarm_callback) (void *arg)</h3>
<p>Signature of callback back function called when an alarm goes off.</p>
<p>Definition at line <b>26</b> of file <b>rte_alarm.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_eal_alarm_set (uint64_t us, <b>rte_eal_alarm_callback</b> cb, void * cb_arg)</h3>
<p>Function to set a callback to be triggered when us microseconds have expired. Accuracy of timing to the microsecond is not guaranteed. The alarm function will not be called <i>before</i> the requested time, but may be called a short period of time afterwards. The alarm handler will be called only once. There is no need to call &quot;rte_eal_alarm_cancel&quot; from within the callback function.</p>

<p><b>Parameters</b></p>
<p><i>us</i> The time in microseconds before the callback is called
<br/>
<i>cb</i> The function to be called when the alarm expires
<br/>
<i>cb_arg</i> Pointer parameter to be passed to the callback function</p>
<p><b>Returns</b></p>
<p>On success, zero. On failure, a negative error number</p> <h3>int rte_eal_alarm_cancel (<b>rte_eal_alarm_callback</b> cb_fn, void * cb_arg)</h3>
<p>Function to cancel an alarm callback which has been registered before. If used outside alarm callback it wait for all callbacks to finish execution.</p>

<p><b>Parameters</b></p>
<p><i>cb_fn</i> alarm callback
<br/>
<i>cb_arg</i> Pointer parameter to be passed to the callback function. To remove all copies of a given callback function, irrespective of parameter, (void *)-1 can be used here.</p>
<p><b>Returns</b></p> <ul> <li>value greater than 0 and rte_errno not changed - returned value is the number of canceled alarm callback functions</li> <li>value greater or equal 0 and rte_errno set to EINPROGRESS, at least one alarm could not be canceled because cancellation was requested from alarm callback context. Returned value is the number of successfully canceled alarm callbacks</li> <li>0 and rte_errno set to ENOENT - no alarm found</li> <li>-1 and rte_errno set to EINVAL - invalid parameter (NULL callback)</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
