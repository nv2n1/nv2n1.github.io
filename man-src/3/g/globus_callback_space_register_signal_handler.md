---

title: "globus_callback_space_register_signal_handler(3)"
name: "globus_callback_space_register_signal_handler"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_callback_space_register_signal_handler/"
description: "globus_callback_spaces – Globus Callback Spaces"
---

<p>globus_callback_spaces – Globus Callback Spaces</p>
<p> <br/> - Globus Callback Spaces.</p>
 <h2>SYNOPSIS</h2>
<h3>Miscellaneous</h3><pre><code>enum globus_callback_space_behavior_t { GLOBUS_CALLBACK_SPACE_BEHAVIOR_SINGLE, GLOBUS_CALLBACK_SPACE_BEHAVIOR_SERIALIZED, GLOBUS_CALLBACK_SPACE_BEHAVIOR_THREADED }
Callback space behaviors describe how a space behaves. globus_result_t globus_callback_space_init (globus_callback_space_t *space, globus_callback_space_attr_t attr)
Initialize a user space. globus_result_t globus_callback_space_reference (globus_callback_space_t space)
Take a reference to a space. globus_result_t globus_callback_space_destroy (globus_callback_space_t space)
Destroy a reference to a user space. globus_result_t globus_callback_space_attr_init (globus_callback_space_attr_t *attr)
Initialize a space attr. globus_result_t globus_callback_space_attr_destroy (globus_callback_space_attr_t attr)
Destroy a space attr. globus_result_t globus_callback_space_attr_set_behavior (globus_callback_space_attr_t attr, globus_callback_space_behavior_t behavior)
Set the behavior of a space. globus_result_t globus_callback_space_attr_get_behavior (globus_callback_space_attr_t attr, globus_callback_space_behavior_t *behavior)
Get the behavior associated with an attr. globus_result_t globus_callback_space_get (globus_callback_space_t *space)
Retrieve the space of a currently running callback. int globus_callback_space_get_depth (globus_callback_space_t space)
Retrieve the current nesting level of a space. globus_bool_t globus_callback_space_is_single (globus_callback_space_t space)
See if the specified space is a single threaded behavior space. globus_bool_t globus_callback_get_timeout (globus_reltime_t *time_left)
Get the amount of time left in a callback. globus_bool_t globus_callback_has_time_expired ()
See if there is remaining time in a callback. globus_bool_t globus_callback_was_restarted ()
See if a callback has been restarted. globus_result_t globus_callback_space_register_signal_handler (int signum, globus_bool_t persist, globus_callback_func_t callback_func, void *callback_user_arg, globus_callback_space_t space)
Fire a callback when the specified signal is received. globus_result_t globus_callback_unregister_signal_handler (int signum, globus_callback_func_t unregister_callback, void *unreg_arg)
Unregister a signal handling callback. void globus_callback_add_wakeup_handler (void(*wakeup)(void *), void *user_arg)
Register a wakeup handler with callback library. #define GLOBUS_CALLBACK_GLOBAL_SPACE
Global callback space. #define GLOBUS_SIGNAL_INTERRUPT</code></pre><h2>Detailed Description</h2>
<p>Globus Callback Spaces.</p>

 <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_CALLBACK_GLOBAL_SPACE</h3>
<p>Global callback space. The 'global' space handle.</p>

<p>This is the default space handle implied if no spaces are explicitly created.</p> <h3>#define GLOBUS_SIGNAL_INTERRUPT</h3>
<p>Use this to trap interrupts (SIGINT on unix). In the future, this will also map to handle ctrl-C on win32.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_callback_space_behavior_t</b></h3>
<p>Callback space behaviors describe how a space behaves. In a non-threaded build all spaces exhibit a behavior == _BEHAVIOR_SINGLE. Setting a specific behavior in this case is ignored.</p>

<p>In a threaded build, _BEHAVIOR_SINGLE retains all the rules and behaviors of a non-threaded build while _BEHAVIOR_THREADED makes the space act as the global space.</p>

<p>Setting a space's behavior to _BEHAVIOR_SINGLE guarantees that the poll protection will always be there and all callbacks are serialized and only kicked out when polled for. In a threaded build, it is still necessary to poll for callbacks in a _BEHAVIOR_SINGLE space. (<b>globus_cond_wait()</b> will take care of this for you also)</p>

<p>Setting a space's behavior to _BEHAVIOR_SERIALIZED guarantees that the poll protection will always be there and all callbacks are serialized. In a threaded build, it is NOT necessary to poll for callbacks in a _BEHAVIOR_SERIALIZED space. Callbacks in this space will be delivered as soon as possible, but only one outstanding (and unblocked) callback will be allowed at any time.</p>

<p>Setting a space's behavior to _BEHAVIOR_THREADED allows the user to have the poll protection provided by spaces when built non-threaded, yet, be fully threaded when built threaded (where poll protection is not needed)</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_CALLBACK_SPACE_BEHAVIOR_SINGLE </i></b></dt> 
<dd>The default behavior. Indicates that you always want poll protection and single threaded behavior (callbacks need to be explicitly polled for</dd> 
<dt><b><i>GLOBUS_CALLBACK_SPACE_BEHAVIOR_SERIALIZED </i></b></dt> 
<dd>Indicates that you want poll protection and all callbacks to be serialized (but they do not need to be polled for in a threaded build)</dd> 
<dt><b><i>GLOBUS_CALLBACK_SPACE_BEHAVIOR_THREADED </i></b></dt> 
<dd>Indicates that you only want poll protection</dd>
</dl> <h2>Function Documentation</h2> <h3>void globus_callback_add_wakeup_handler (void(* wakeup )(void *), void * user_arg)</h3>
<p>Register a wakeup handler with callback library. This is really only needed in non-threaded builds, but for cross builds should be used everywhere that a callback may sleep for an extended period of time.</p>

<p>An example use is for an io poller that sleeps indefinitely on select(). If the callback library receives a signal that it needs to deliver asap, it will call the wakeup handler(s), These wakeup handlers must run as though they were called from a signal handler (don't use any thread utilities). The io poll example will likely write a single byte to a pipe that select() is monitoring.</p>

<p>This handler will not be unregistered until the callback library is deactivated (via common).</p>

<p><b>Parameters</b></p>
<p><i>wakeup</i> function to call when callback library needs you to return asap from any blocked callbacks.
<br/>
<i>user_arg</i> user data that will be passed along in the wakeup handler</p> <h3><b>globus_bool_t</b> globus_callback_get_timeout (globus_reltime_t * time_left)</h3>
<p>Get the amount of time left in a callback. This function retrieves the remaining time a callback is allowed to run. If a callback has already timed out, time_left will be set to zero and GLOBUS_TRUE returned. This function is intended to be called within a callback's stack, but is harmless to call anywhere (will return GLOBUS_FALSE and an infinite time_left)</p>

<p><b>Parameters</b></p>
<p><i>time_left</i> storage for the remaining time.</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_FALSE if time remaining</li> <li>GLOBUS_TRUE if already timed out</li>
</ul> <h3><b>globus_bool_t</b> globus_callback_has_time_expired ()</h3>
<p>See if there is remaining time in a callback. This function returns GLOBUS_TRUE if the running time of a callback has already expired. This function is intended to be called within a callback's stack, but is harmless to call anywhere (will return GLOBUS_FALSE)</p>

<p><b>Returns</b></p> <ul> <li>GLOBUS_FALSE if time remaining</li> <li>GLOBUS_TRUE if already timed out</li>
</ul> <h3><b>globus_result_t</b> globus_callback_space_attr_destroy (<b>globus_callback_space_attr_t</b> attr)</h3>
<p>Destroy a space attr.</p>
<p><b>Parameters</b></p>
<p><i>attr</i> attr to destroy, previously initialized with <b>globus_callback_space_attr_init()</b></p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT on NULL attr</li> <li>GLOBUS_SUCCESS</li>
</ul> <p><b>See also</b></p>
<p><b>globus_callback_space_attr_init()</b></p> <h3><b>globus_result_t</b> globus_callback_space_attr_get_behavior (<b>globus_callback_space_attr_t</b> attr, <b>globus_callback_space_behavior_t</b> * behavior)</h3>
<p>Get the behavior associated with an attr. Note: for a non-threaded build, this will always pass back a behavior == GLOBUS_CALLBACK_SPACE_BEHAVIOR_SINGLE.</p>

<p><b>Parameters</b></p>
<p><i>attr</i> attr on which to query behavior
<br/>
<i>behavior</i> storage for the behavior</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT</li> <li>GLOBUS_SUCCESS</li>
</ul> <h3><b>globus_result_t</b> globus_callback_space_attr_init (<b>globus_callback_space_attr_t</b> * attr)</h3>
<p>Initialize a space attr. Currently, the only attr to set is the behavior. The default behavior associated with this attr is GLOBUS_CALLBACK_SPACE_BEHAVIOR_SINGLE</p>

<p><b>Parameters</b></p>
<p><i>attr</i> storage for the initialized attr. Must be destroyed with <b>globus_callback_space_attr_destroy()</b></p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT on NULL attr</li> <li>GLOBUS_CALLBACK_ERROR_MEMORY_ALLOC</li> <li>GLOBUS_SUCCESS</li>
</ul> <h3><b>globus_result_t</b> globus_callback_space_attr_set_behavior (<b>globus_callback_space_attr_t</b> attr, <b>globus_callback_space_behavior_t</b> behavior)</h3>
<p>Set the behavior of a space.</p>
<p><b>Parameters</b></p>
<p><i>attr</i> attr to associate behavior with
<br/>
<i>behavior</i> desired behavior</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT</li> <li>GLOBUS_SUCCESS</li>
</ul> <p><b>See also</b></p>
<p><b>globus_callback_space_behavior_t</b></p> <h3><b>globus_result_t</b> globus_callback_space_destroy (<b>globus_callback_space_t</b> space)</h3>
<p>Destroy a reference to a user space. This will destroy a reference to a previously initialized space. Space will not actually be destroyed until all callbacks registered with this space have been run and unregistered (if the user has a handle to that callback) AND all references (from <b>globus_callback_space_reference()</b>) have been destroyed.</p>

<p><b>Parameters</b></p>
<p><i>space</i> space to destroy, previously initialized by <b>globus_callback_space_init()</b> or referenced with <b>globus_callback_space_reference()</b></p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_SPACE</li> <li>GLOBUS_SUCCESS</li>
</ul> <p><b>See also</b></p>
<p><b>globus_callback_space_init()</b></p>
<p><b>globus_callback_space_reference()</b></p> <h3><b>globus_result_t</b> globus_callback_space_get (<b>globus_callback_space_t</b> * space)</h3>
<p>Retrieve the space of a currently running callback.</p>
<p><b>Parameters</b></p>
<p><i>space</i> storage for the handle to the space currently running</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT on NULL space</li> <li>GLOBUS_CALLBACK_ERROR_NO_ACTIVE_CALLBACK</li> <li>GLOBUS_SUCCESS</li>
</ul> <h3>int globus_callback_space_get_depth (<b>globus_callback_space_t</b> space)</h3>
<p>Retrieve the current nesting level of a space.</p>
<p><b>Parameters</b></p>
<p><i>space</i> The space to query.</p>
<p><b>Returns</b></p> <ul> <li>the current nesting level</li> <li>-1 on invalid space</li>
</ul> <h3><b>globus_result_t</b> globus_callback_space_init (<b>globus_callback_space_t</b> * space, <b>globus_callback_space_attr_t</b> attr)</h3>
<p>Initialize a user space. This creates a user space.</p>

<p><b>Parameters</b></p>
<p><i>space</i> storage for the initialized space handle. This must be destroyed with <b>globus_callback_space_destroy()</b>
<br/>
<i>attr</i> a space attr describing desired behaviors. If GLOBUS_NULL, the default behavior of GLOBUS_CALLBACK_SPACE_BEHAVIOR_SINGLE is assumed. This attr is copied into the space, so it is acceptable to destroy the attr as soon as it is no longer needed</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT on NULL space</li> <li>GLOBUS_CALLBACK_ERROR_MEMORY_ALLOC</li> <li>GLOBUS_SUCCESS</li>
</ul> <p><b>See also</b></p>
<p><b>globus_condattr_setspace()</b></p>
<p>globus_io_attr_set_callback_space()</p> <h3><b>globus_bool_t</b> globus_callback_space_is_single (<b>globus_callback_space_t</b> space)</h3>
<p>See if the specified space is a single threaded behavior space.</p>
<p><b>Parameters</b></p>
<p><i>space</i> the space to query</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_TRUE if space's behavior is _BEHAVIOR_SINGLE</li> <li>GLOBUS_FALSE otherwise</li>
</ul> <h3><b>globus_result_t</b> globus_callback_space_reference (<b>globus_callback_space_t</b> space)</h3>
<p>Take a reference to a space. A library which has been 'given' a space to provide callbacks on would use this to take a reference on the user's space. This prevents mayhem should a user destroy a space before the library is done with it. This reference should be destroyed with <b>globus_callback_space_destroy()</b> (think dup())</p>

<p><b>Parameters</b></p>
<p><i>space</i> space to reference</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_SPACE</li> <li>GLOBUS_SUCCESS</li>
</ul> <h3><b>globus_result_t</b> globus_callback_space_register_signal_handler (int signum, <b>globus_bool_t</b> persist, <b>globus_callback_func_t</b> callback_func, void * callback_user_arg, <b>globus_callback_space_t</b> space)</h3>
<p>Fire a callback when the specified signal is received. Note that there is a tiny delay between the time this call returns and the signal is actually handled by this library. It is likely that, if the signal was received the instant the call returned, it will be lost (this is normally not an issue, since you would call this in your startup code anyway)</p>

<p><b>Parameters</b></p>
<p><i>signum</i> The signal to receive. The following signals are not allowed: SIGKILL, SIGSEGV, SIGABRT, SIGBUS, SIGFPE, SIGILL, SIGIOT, SIGPIPE, SIGEMT, SIGSYS, SIGTRAP, SIGSTOP, SIGCONT, and SIGWAITING
<br/>
<i>persist</i> If GLOBUS_TRUE, keep this callback registered for multiple signals. If GLOBUS_FALSE, the signal handler will automatically be unregistered once the signal has been received.
<br/>
<i>callback_func</i> the user func to call when a signal is received
<br/>
<i>callback_user_arg</i> user arg that will be passed to callback
<br/>
<i>space</i> the space to deliver callbacks to.</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_SPACE</li> <li>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT</li> <li>GLOBUS_SUCCESS otherwise</li>
</ul> <h3><b>globus_result_t</b> globus_callback_unregister_signal_handler (int signum, <b>globus_callback_func_t</b> unregister_callback, void * unreg_arg)</h3>
<p>Unregister a signal handling callback.</p>
<p><b>Parameters</b></p>
<p><i>signum</i> The signal to unregister.
<br/>
<i>unregister_callback</i> the function to call when the callback has been canceled and there are no running instances of it (may be NULL). This will be delivered to the same space used in the register call.
<br/>
<i>unreg_arg</i> user arg that will be passed to callback</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT if this signal was registered with persist == false, then there is a race between a signal actually being caught and therefore automatically unregistered and the attempt to manually unregister it. If that race occurs, you will receive this error just as you would for any signal not registered.</li> <li>GLOBUS_SUCCESS otherwise</li>
</ul> <h3><b>globus_bool_t</b> globus_callback_was_restarted ()</h3>
<p>See if a callback has been restarted. If the callback is a oneshot, this merely means the callback called globus_thread_blocking_space_will_block (or <b>globus_cond_wait()</b> at some point.</p>

<p>For a periodic, it signifies the same and also that the periodic has been requeued. This means that the callback function may be reentered if the period is short enough (on a threaded build)</p>

<p><b>Returns</b></p> <ul> <li>GLOBUS_FALSE if not restarted</li> <li>GLOBUS_TRUE if restarted</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
