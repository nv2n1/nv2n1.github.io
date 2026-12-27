---

title: "globus_condattr_getspace(3)"
name: "globus_condattr_getspace"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_condattr_getspace/"
description: "globus_cond – Condition Variables"
---

<p>globus_cond – Condition Variables</p>
<p> <br/> - Condition Variables.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>union globus_cond_t Condition variable. union globus_condattr_t Condition variable attribute.</p><h3>Functions</h3><p>int globus_cond_init (globus_cond_t *cond, globus_condattr_t *attr) Initialize a condition variable</p><p>The globus_cond_init() function creates a condition variable that can be used for event signalling between threads. " int globus_cond_destroy (globus_cond_t *cond) Destroy a condition variable. int globus_cond_wait (globus_cond_t *cond, globus_mutex_t *mutex) Wait for a condition to be signalled. int globus_cond_timedwait (globus_cond_t *cond, globus_mutex_t *mutex, globus_abstime_t *abstime) Wait for a condition to be signalled. int globus_cond_signal (globus_cond_t *cond) Signal a condition to a thread. int globus_cond_broadcast (globus_cond_t *cond) Signal a condition to multiple threads. int globus_condattr_init (globus_condattr_t *cond_attr) Initialize a condition variable attribute. int globus_condattr_destroy (globus_condattr_t *cond_attr) Destroy a condition attribute. int globus_condattr_setspace (globus_condattr_t *cond_attr, int space) Set callback space associated with a condition variable attribute</p><p>The globus_condattr_setspace() function sets the callback space to use with condition variables created with this attribute. Callback spaces are used to control how callbacks are issued to different threads. See Callback Spaces for more information on callback spaces. " int globus_condattr_getspace (globus_condattr_t *cond_attr, int *space) Get callback space associated with a condition variable attribute</p><p>The globus_condattr_getspace() function copies the value of the callback space associated with a condition variable attribute to the integer pointed to by the space parameter. "</p><h2>Detailed Description</h2>
<p>Condition Variables.</p>
<p>The <b>globus_cond_t</b> provides condition variables for signalling events between threads interested in particular state. One or many threads may wait on a condition variable until it is signalled, at which point they can attempt to lock a mutex related to that condition's state and process the event.</p>

<p>In a non-threaded model, the condition variable wait operations are used to poll the event driver to handle any operations that have been scheduled for execution by the globus_callback system or I/O system. In this way, applications written to use those systems to handle nonblocking operations will work with either a threaded or nonthreaded runtime choice.</p> <h2>Function Documentation</h2> <h3>int globus_cond_broadcast (<b>globus_cond_t</b> * cond)</h3>
<p>Signal a condition to multiple threads. The <b>globus_cond_signal()</b> function signals a condition as occurring. This will unblock all threads waiting for that condition.</p>

<p><b>Parameters</b></p>
<p><i>cond</i> A pointer to the condition variable to signal.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_cond_broadcast()</b> returns GLOBUS_SUCCESS. If an error occurs, <b>globus_cond_broadcast()</b> returns an implementation-specific non-zero error code.</p> <h3>int globus_cond_destroy (<b>globus_cond_t</b> * cond)</h3>
<p>Destroy a condition variable. The <b>globus_cond_destroy()</b> function destroys the condition variable pointed to by its <i>cond</i> parameter. After a condition variable is destroyed it may no longer be used unless it is again initialized by <b>globus_cond_init()</b>.</p>

<p><b>Parameters</b></p>
<p><i>cond</i> The condition variable to destroy.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_cond_destroy()</b> returns GLOBUS_SUCCESS. Otherwise, a non-zero implementation-specific error value is returned.</p> <h3>int globus_cond_init (<b>globus_cond_t</b> * cond, <b>globus_condattr_t</b> * attr)</h3>
<p>Initialize a condition variable</p>

<p>The <b>globus_cond_init()</b> function creates a condition variable that can be used for event signalling between threads.</p>
<p><b>Parameters</b></p>
<p><i>cond</i> Pointer to the condition variable to initialize.
<br/>
<i>attr</i> Condition variable attributes.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_cond_init()</b> initializes the condition variable and returns GLOBUS_SUCCESS. Otherwise, a non-0 value is returned.</p> <h3>int globus_cond_signal (<b>globus_cond_t</b> * cond)</h3>
<p>Signal a condition to a thread. The <b>globus_cond_signal()</b> function signals a condition as occurring. This will unblock at least one thread waiting for that condition.</p>

<p><b>Parameters</b></p>
<p><i>cond</i> A pointer to the condition variable to signal.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_cond_signal()</b> returns GLOBUS_SUCCESS. If an error occurs, <b>globus_cond_signal()</b> returns an implementation-specific non-zero error code.</p> <h3>int globus_cond_timedwait (<b>globus_cond_t</b> * cond, <b>globus_mutex_t</b> * mutex, globus_abstime_t * abstime)</h3>
<p>Wait for a condition to be signalled. The <b>globus_cond_timedwait()</b> function atomically unlocks the mutex pointed to by the <i>mutex</i> parameter and blocks the current thread until either the condition variable pointed to by <i>cond</i> is signalled by another thread or the current time exceeds the value pointed to by the <i>abstime</i> parameter. If the timeout occurs before the condition is signalled, <b>globus_cond_timedwait()</b> returns ETIMEDOUT. Behavior is undefined if <b>globus_cond_timedwait()</b> is called with the mutex pointed to by the <i>mutex</i> variable unlocked.</p>

<p><b>Parameters</b></p>
<p><i>cond</i> The condition variable to wait for.
<br/>
<i>mutex</i> The mutex associated with the condition state.
<br/>
<i>abstime</i> The absolute time to wait until.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_cond_timedwait()</b> unlocks the mutex and blocks the current thread until it has been signalled, returning GLOBUS_SUCCES. If a timeout occurs before signal, <b>globus_cond_timedwait()</b> unlocks the mutex and returns ETIMEDOUT. Otherwise, <b>globus_cond_timedwait()</b> returns an implementation-specific non-zero error value.</p> <h3>int globus_cond_wait (<b>globus_cond_t</b> * cond, <b>globus_mutex_t</b> * mutex)</h3>
<p>Wait for a condition to be signalled. The <b>globus_cond_wait()</b> function atomically unlocks the mutex pointed to by the <i>mutex</i> parameter and blocks the current thread until the condition variable pointed to by <i>cond</i> is signalled by either <b>globus_cond_signal()</b> or <b>globus_cond_broadcast()</b>. Behavior is undefined if <b>globus_cond_wait()</b> is called with the mutex pointed to by the <i>mutex</i> variable unlocked.</p>

<p><b>Parameters</b></p>
<p><i>cond</i> The condition variable to wait for.
<br/>
<i>mutex</i> The mutex associated with the condition state.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_cond_wait()</b> unlocks the mutex and blocks the current thread until it has been signalled, returning GLOBUS_SUCCES. Otherwise, <b>globus_cond_wait()</b> returns an implementation-specific non-zero error value.</p> <h3>int globus_condattr_destroy (<b>globus_condattr_t</b> * cond_attr)</h3>
<p>Destroy a condition attribute. The <b>globus_condattr_destroy()</b> function destroys the condition variable attribute structure pointed to by its <i>cond_attr</i> parameter.</p>

<p><b>Parameters</b></p>
<p><i>cond_attr</i> Attribute structure to destroy.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_condattr_destroy()</b> returns GLOBUS_SUCCESS and modifies the attribute pointed to by <i>cond_attr</i>. If an error occurs, <b>globus_condattr_destroy()</b> returns an implementation-specific non-zero error code.</p> <h3>int globus_condattr_getspace (<b>globus_condattr_t</b> * cond_attr, int * space)</h3>
<p>Get callback space associated with a condition variable attribute</p>

<p>The <b>globus_condattr_getspace()</b> function copies the value of the callback space associated with a condition variable attribute to the integer pointed to by the <i>space</i> parameter.</p>
<p><b>Parameters</b></p>
<p><i>cond_attr</i> Condition variable attribute to modify.
<br/>
<i>space</i> Pointer to an integer to be set to point to the callback space associated with cond_attr.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_condattr_getspace()</b> returns GLOBUS_SUCCESS and modifies the value pointed to by <i>space</i> to refer to the callback space associated with <i>cond_attr</i>. If an error occurs, <b>globus_condattr_getspace()</b> returns an implementation-specific non-zero error code.</p> <h3>int globus_condattr_init (<b>globus_condattr_t</b> * cond_attr)</h3>
<p>Initialize a condition variable attribute. The <b>globus_condattr_init()</b> function initializes the condition variable attribute structure pointed to by its <i>cond_attr</i> parameter to the system default values.</p>

<p><b>Parameters</b></p>
<p><i>cond_attr</i> Attribute structure to initialize.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_condattr_init()</b> returns GLOBUS_SUCCESS and modifies the attribute pointed to by <i>cond_attr</i>. If an error occurs, <b>globus_condattr_init()</b> returns an implementation-specific non-zero error code.</p> <h3>int globus_condattr_setspace (<b>globus_condattr_t</b> * cond_attr, int space)</h3>
<p>Set callback space associated with a condition variable attribute</p>

<p>The <b>globus_condattr_setspace()</b> function sets the callback space to use with condition variables created with this attribute. Callback spaces are used to control how callbacks are issued to different threads. See <b>Callback Spaces </b> for more information on callback spaces.</p>
<p><b>Parameters</b></p>
<p><i>cond_attr</i> Condition variable attribute to modify.
<br/>
<i>space</i> Callback space to associate with the attribute.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_condattr_setspace()</b> returns GLOBUS_SUCCESS and adds a reference to the callback space to the condition variable attribute. If an error occurs, <b>globus_condattr_setspace()</b> returns an implementation-specific non-zero error code.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
