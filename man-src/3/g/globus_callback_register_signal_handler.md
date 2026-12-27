---

title: "globus_callback_register_signal_handler(3)"
name: "globus_callback_register_signal_handler"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_callback_register_signal_handler/"
description: "globus_callback_api – Globus Callback API"
---

<p>globus_callback_api – Globus Callback API</p>
<p> <br/> - Globus Callback API.</p>
 <h2>SYNOPSIS</h2>
<h3>Callback Prototypes</h3><pre><code>typedef void(* globus_callback_func_t) (void *user_arg)
Globus callback prototype.</code></pre><h3>Oneshot Callbacks</h3><p>globus_result_t globus_callback_space_register_oneshot (globus_callback_handle_t *callback_handle, const globus_reltime_t *delay_time, globus_callback_func_t callback_func, void *callback_user_arg, globus_callback_space_t space) Register a oneshot some delay from now.</p><h3>Periodic Callbacks</h3><p>globus_result_t globus_callback_space_register_periodic (globus_callback_handle_t *callback_handle, const globus_reltime_t *delay_time, const globus_reltime_t *period, globus_callback_func_t callback_func, void *callback_user_arg, globus_callback_space_t space) Register a periodic callback. globus_result_t globus_callback_unregister (globus_callback_handle_t callback_handle, globus_callback_func_t unregister_callback, void *unreg_arg, globus_bool_t *active) Unregister a callback. globus_result_t globus_callback_adjust_oneshot (globus_callback_handle_t callback_handle, const globus_reltime_t *new_delay) Adjust the delay of a oneshot callback. globus_result_t globus_callback_adjust_period (globus_callback_handle_t callback_handle, const globus_reltime_t *new_period) Adjust the period of a periodic callback.</p><h3>Callback Polling</h3><p>void globus_callback_space_poll (const globus_abstime_t *timestop, globus_callback_space_t space) Poll for ready callbacks. void globus_callback_signal_poll () Signal the poll.</p><h3>Miscellaneous</h3><p>globus_bool_t globus_callback_get_timeout (globus_reltime_t *time_left) Get the amount of time left in a callback. globus_bool_t globus_callback_has_time_expired () See if there is remaining time in a callback. globus_bool_t globus_callback_was_restarted () See if a callback has been restarted.</p><h3>Convenience Macros</h3><pre><code>#define globus_callback_poll(a)
Poll the global callback space. #define globus_poll_blocking()
Blocking poll of the global callback space. #define globus_poll_nonblocking()
Nonblocking poll of the global callback space. #define globus_poll()
Nonblocking poll of the global callback space. #define globus_signal_poll()
Wake up callback polling thread. #define globus_callback_register_oneshot( callback_handle, delay_time, callback_func, callback_user_arg)
Register a oneshot function in the global callback space. #define globus_callback_register_periodic( callback_handle, delay_time, period, callback_func, callback_user_arg)
Register a periodic function in the global callback space. #define globus_callback_register_signal_handler( signum, persist, callback_func, callback_user_arg)
Register a signal handler in the global callback space.</code></pre><h2>Detailed Description</h2>
<p>Globus Callback API.</p>

 <h2>Macro Definition Documentation</h2> <h3>#define globus_callback_poll( a)</h3>
<p>Poll the global callback space. Specifies the global space for <b>globus_callback_space_poll()</b>. argument is the timeout</p>

<p><b>See also</b></p>
<p><b>globus_callback_space_poll()</b></p> <h3>#define globus_callback_register_oneshot( callback_handle, delay_time, callback_func, callback_user_arg)</h3>
<p>Register a oneshot function in the global callback space. Specifies the global space for <b>globus_callback_space_register_oneshot()</b> all other arguments are the same as specified there.</p>

<p><b>See also</b></p>
<p><b>globus_callback_space_register_oneshot()</b></p> <h3>#define globus_callback_register_periodic( callback_handle, delay_time, period, callback_func, callback_user_arg)</h3>
<p>Register a periodic function in the global callback space. Specifies the global space for <b>globus_callback_space_register_periodic()</b> all other arguments are the same as specified there.</p>

<p><b>See also</b></p>
<p><b>globus_callback_space_register_periodic()</b></p> <h3>#define globus_callback_register_signal_handler( signum, persist, callback_func, callback_user_arg)</h3>
<p>Register a signal handler in the global callback space. Specifies the global space for <b>globus_callback_space_register_signal_handler()</b> all other arguments are the same as specified there.</p>

<p><b>See also</b></p>
<p><b>globus_callback_space_register_signal_handler()</b></p> <h3>#define globus_poll()</h3>
<p>Nonblocking poll of the global callback space. Specifies that <b>globus_callback_space_poll()</b> should poll on the global space with an immediate timeout</p>

<p><b>See also</b></p>
<p><b>globus_callback_space_poll()</b></p> <h3>#define globus_poll_blocking()</h3>
<p>Blocking poll of the global callback space. Specifies that <b>globus_callback_space_poll()</b> should poll on the global space with an infinite timeout</p>

<p><b>See also</b></p>
<p><b>globus_callback_space_poll()</b></p> <h3>#define globus_poll_nonblocking()</h3>
<p>Nonblocking poll of the global callback space. Specifies that <b>globus_callback_space_poll()</b> should poll on the global space with an immediate timeout</p>

<p><b>See also</b></p>
<p><b>globus_callback_space_poll()</b></p> <h3>#define globus_signal_poll()</h3>
<p>Wake up callback polling thread. Counterpart to <b>globus_poll()</b>.</p>

<p><b>See also</b></p>
<p><b>globus_callback_signal_poll()</b></p> <h2>Typedef Documentation</h2> <h3>typedef void(* globus_callback_func_t) (void *user_arg)</h3>
<p>Globus callback prototype. This is the signature of the function registered with the globus_callback_register_* calls.</p>

<p>If this is a periodic callback, it is guaranteed that the call canNOT be reentered unless globus_thread_blocking_space_will_block() is called (explicitly, or implicitly via <b>globus_cond_wait()</b>). Also, if <b>globus_callback_unregister()</b> is called to cancel this periodic from within this callback, it is guaranteed that the callback will NOT be requeued again</p>

<p>If the function will block at all, the user should call <b>globus_callback_get_timeout()</b> to see how long this function can safely block or call globus_thread_blocking_space_will_block()</p>

<p><b>Parameters</b></p>
<p><i>user_arg</i> The user argument registered with this callback</p>
<p><b>See also</b></p>
<p><b>globus_callback_space_register_oneshot()</b></p>
<p><b>globus_callback_space_register_periodic()</b></p>

<p>globus_thread_blocking_space_will_block()</p>

<p><b>globus_callback_get_timeout()</b></p> <h2>Function Documentation</h2> <h3><b>globus_result_t</b> globus_callback_adjust_oneshot (<b>globus_callback_handle_t</b> callback_handle, const globus_reltime_t * new_delay)</h3>
<p>Adjust the delay of a oneshot callback. This function allows a user to adjust the delay of a previously registered callback. It is safe to call this within or outside of the callback that is being modified.</p>

<p>Note if the oneshot has already been fired, this function will still return GLOBUS_SUCCESS, but won't affect anything.</p>

<p><b>Parameters</b></p>
<p><i>callback_handle</i> the handle received from a <b>globus_callback_space_register_oneshot()</b> call
<br/>
<i>new_delay</i> The new delay from now. If NULL, then callback will be fired as soon as possible.</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_CALLBACK_HANDLE</li> <li>GLOBUS_CALLBACK_ERROR_ALREADY_CANCELED</li> <li>GLOBUS_SUCCESS</li>
</ul> <p><b>See also</b></p>
<p><b>globus_callback_space_register_periodic()</b></p> <h3><b>globus_result_t</b> globus_callback_adjust_period (<b>globus_callback_handle_t</b> callback_handle, const globus_reltime_t * new_period)</h3>
<p>Adjust the period of a periodic callback. This function allows a user to adjust the period of a previously registered callback. It is safe to call this within or outside of the callback that is being modified.</p>

<p>This func also allows a user to effectively 'suspend' a periodic callback until another time by passing a period of NULL. The callback can later be resumed by passing in a new period.</p>

<p>Note that the callback will not be fired sooner than 'new_period' from now. A 'suspended' callback must still be unregistered to free its resources.</p>

<p><b>Parameters</b></p>
<p><i>callback_handle</i> the handle received from a <b>globus_callback_space_register_periodic()</b> call
<br/>
<i>new_period</i> The new period. If NULL or globus_i_reltime_infinity, then callback will be 'suspended' as soon as the last running instance of it returns.</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_CALLBACK_HANDLE</li> <li>GLOBUS_CALLBACK_ERROR_ALREADY_CANCELED</li> <li>GLOBUS_SUCCESS</li>
</ul> <p><b>See also</b></p>
<p><b>globus_callback_space_register_periodic()</b></p> <h3><b>globus_bool_t</b> globus_callback_get_timeout (globus_reltime_t * time_left)</h3>
<p>Get the amount of time left in a callback. This function retrieves the remaining time a callback is allowed to run. If a callback has already timed out, time_left will be set to zero and GLOBUS_TRUE returned. This function is intended to be called within a callback's stack, but is harmless to call anywhere (will return GLOBUS_FALSE and an infinite time_left)</p>

<p><b>Parameters</b></p>
<p><i>time_left</i> storage for the remaining time.</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_FALSE if time remaining</li> <li>GLOBUS_TRUE if already timed out</li>
</ul> <h3><b>globus_bool_t</b> globus_callback_has_time_expired ()</h3>
<p>See if there is remaining time in a callback. This function returns GLOBUS_TRUE if the running time of a callback has already expired. This function is intended to be called within a callback's stack, but is harmless to call anywhere (will return GLOBUS_FALSE)</p>

<p><b>Returns</b></p> <ul> <li>GLOBUS_FALSE if time remaining</li> <li>GLOBUS_TRUE if already timed out</li>
</ul> <h3>void globus_callback_signal_poll ()</h3>
<p>Signal the poll. This function signals <b>globus_callback_space_poll()</b> that something has changed and it should return to its caller as soon as possible.</p>

<p>In general, you never need to call this function directly. It is called (when necessary) by <b>globus_cond_signal()</b> or globus_cond_broadcast. The only case in which a user may wish to call this explicitly is if the application has no aspirations of ever being built threaded.</p>

<p><b>See also</b></p>
<p><b>globus_callback_space_poll()</b></p> <h3>void globus_callback_space_poll (const globus_abstime_t * timestop, <b>globus_callback_space_t</b> space)</h3>
<p>Poll for ready callbacks. This function is used to poll for registered callbacks.</p>

<p>For non-threaded builds, callbacks are not/can not be delivered unless this is called. Any call to this can cause callbacks registered with the 'global' space to be fired. Whereas callbacks registered with a user's space will only be delivered when this is called with that space.</p>

<p>For threaded builds, this only needs to be called to poll user spaces with behavior == GLOBUS_CALLBACK_SPACE_BEHAVIOR_SINGLE. The 'global' space and other user spaces are constantly polled in a separate thread. (If it is called in a threaded build for these spaces, it will just yield its thread)</p>

<p>In general, you never need to call this function directly. It is called (when necessary) by <b>globus_cond_wait()</b>. The only case in which a user may wish to call this explicitly is if the application has no aspirations of ever being built threaded.</p>

<p>This function (when not yielding) will block up to timestop or until <b>globus_callback_signal_poll()</b> is called by one of the fired callbacks. It will always try and kick out ready callbacks, regardless of the timestop.</p>

<p><b>Parameters</b></p>
<p><i>timestop</i> The time to block until. If this is NULL or less than the cuurent time, an attempt to fire only ready callbacks is made (no blocking).
<br/>
<i>space</i> The callback space to poll. Note: regardless of what space is passed here, the 'global' space is also always polled.</p>
<p><b>See also</b></p>
<p><b>Globus Callback Spaces</b></p>
<p><b>globus_condattr_setspace()</b></p> <h3><b>globus_result_t</b> globus_callback_space_register_oneshot (<b>globus_callback_handle_t</b> * callback_handle, const globus_reltime_t * delay_time, <b>globus_callback_func_t</b> callback_func, void * callback_user_arg, <b>globus_callback_space_t</b> space)</h3>
<p>Register a oneshot some delay from now. This function registers the callback_func to start some delay_time from now.</p>

<p><b>Parameters</b></p>
<p><i>callback_handle</i> Storage for a handle. This may be NULL. If it is NOT NULL, you must unregister the callback to reclaim resources.
<br/>
<i>delay_time</i> The relative time from now to fire this callback. If NULL, will fire as soon as possible
<br/>
<i>callback_func</i> the user func to call
<br/>
<i>callback_user_arg</i> user arg that will be passed to callback
<br/>
<i>space</i> The space with which to register this callback</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT</li> <li>GLOBUS_CALLBACK_ERROR_MEMORY_ALLOC</li> <li>GLOBUS_SUCCESS</li>
</ul> <p><b>See also</b></p>
<p><b>globus_callback_func_t</b></p>
<p><b>Globus Callback Spaces</b></p> <h3><b>globus_result_t</b> globus_callback_space_register_periodic (<b>globus_callback_handle_t</b> * callback_handle, const globus_reltime_t * delay_time, const globus_reltime_t * period, <b>globus_callback_func_t</b> callback_func, void * callback_user_arg, <b>globus_callback_space_t</b> space)</h3>
<p>Register a periodic callback. This function registers a periodic callback_func to start some delay_time and run every period from then.</p>

<p><b>Parameters</b></p>
<p><i>callback_handle</i> Storage for a handle. This may be NULL. If it is NOT NULL, you must cancel the periodic to reclaim resources.
<br/>
<i>delay_time</i> The relative time from now to fire this callback. If NULL, will fire the first callback as soon as possible
<br/>
<i>period</i> The relative period of this callback
<br/>
<i>callback_func</i> the user func to call
<br/>
<i>callback_user_arg</i> user arg that will be passed to callback
<br/>
<i>space</i> The space with which to register this callback</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_ARGUMENT</li> <li>GLOBUS_CALLBACK_ERROR_MEMORY_ALLOC</li> <li>GLOBUS_SUCCESS</li>
</ul> <p><b>See also</b></p>
<p><b>globus_callback_unregister()</b></p>
<p><b>globus_callback_func_t</b></p>

<p><b>globus_callback_spaces</b></p> <h3><b>globus_result_t</b> globus_callback_unregister (<b>globus_callback_handle_t</b> callback_handle, <b>globus_callback_func_t</b> unregister_callback, void * unreg_arg, <b>globus_bool_t</b> * active)</h3>
<p>Unregister a callback. This function will cancel a callback and free the resources associated with the callback handle. If the callback was able to be canceled immediately (or if it has already run), GLOBUS_SUCCESS is returned and it is guaranteed that there are no running instances of the callback.</p>

<p>If the callback is currently running (or unstoppably about to be run), then the callback is prevented from being requeued, but, the 'official' cancel is deferred until the last running instance of the callback returns. If you need to know when the callback is guaranteed to have been canceled, pass an unregister callback.</p>

<p>If you would like to know if you unregistered a callback before it ran, pass storage for a boolean 'active'. This will be GLOBUS_TRUE if callback was running. GLOBUS_FALSE otherwise.</p>

<p><b>Parameters</b></p>
<p><i>callback_handle</i> the handle received from a globus_callback_space_register_*() call
<br/>
<i>unregister_callback</i> the function to call when the callback has been canceled and there are no running instances of it. This will be delivered to the same space used in the register call.
<br/>
<i>unreg_arg</i> user arg that will be passed to the unregister callback
<br/>
<i>active</i> storage for an indication of whether the callback was running when this call was made</p>
<p><b>Returns</b></p> <ul> <li>GLOBUS_CALLBACK_ERROR_INVALID_CALLBACK_HANDLE</li> <li>GLOBUS_CALLBACK_ERROR_ALREADY_CANCELED</li> <li>GLOBUS_SUCCESS</li>
</ul> <p><b>See also</b></p>
<p><b>globus_callback_space_register_periodic()</b></p>
<p><b>globus_callback_func_t</b></p> <h3><b>globus_bool_t</b> globus_callback_was_restarted ()</h3>
<p>See if a callback has been restarted. If the callback is a oneshot, this merely means the callback called globus_thread_blocking_space_will_block (or <b>globus_cond_wait()</b> at some point.</p>

<p>For a periodic, it signifies the same and also that the periodic has been requeued. This means that the callback function may be reentered if the period is short enough (on a threaded build)</p>

<p><b>Returns</b></p> <ul> <li>GLOBUS_FALSE if not restarted</li> <li>GLOBUS_TRUE if restarted</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
