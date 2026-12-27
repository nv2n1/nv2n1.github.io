---

title: "globus_callback_signal(3)"
name: "globus_callback_signal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_callback_signal/"
description: "globus_callback_signal – Globus Callback Signal Handling"
---

<p>globus_callback_signal – Globus Callback Signal Handling</p>
<p> <br/> - Globus Callback Signal Handling.</p>
 <h2>SYNOPSIS</h2>
<h3>Miscellaneous</h3><pre><code>globus_result_t globus_callback_space_register_signal_handler (int signum, globus_bool_t persist, globus_callback_func_t callback_func, void *callback_user_arg, globus_callback_space_t space)
Fire a callback when the specified signal is received. globus_result_t globus_callback_unregister_signal_handler (int signum, globus_callback_func_t unregister_callback, void *unreg_arg)
Unregister a signal handling callback. void globus_callback_add_wakeup_handler (void(*wakeup)(void *), void *user_arg)
Register a wakeup handler with callback library. #define GLOBUS_SIGNAL_INTERRUPT</code></pre><h2>Detailed Description</h2>
<p>Globus Callback Signal Handling.</p>

 <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_SIGNAL_INTERRUPT</h3>
<p>Use this to trap interrupts (SIGINT on unix). In the future, this will also map to handle ctrl-C on win32.</p> <h2>Function Documentation</h2> <h3>void globus_callback_add_wakeup_handler (void(* wakeup )(void *), void * user_arg)</h3>
<p>Register a wakeup handler with callback library. This is really only needed in non-threaded builds, but for cross builds should be used everywhere that a callback may sleep for an extended period of time.</p>

<p>An example use is for an io poller that sleeps indefinitely on select(). If the callback library receives a signal that it needs to deliver asap, it will call the wakeup handler(s), These wakeup handlers must run as though they were called from a signal handler (don't use any thread utilities). The io poll example will likely write a single byte to a pipe that select() is monitoring.</p>

<p>This handler will not be unregistered until the callback library is deactivated (via common).</p>

<p><b>Parameters</b></p>
<p><i>wakeup</i> function to call when callback library needs you to return asap from any blocked callbacks.
<br/>
<i>user_arg</i> user data that will be passed along in the wakeup handler</p> <h3><b>globus_result_t</b> globus_callback_space_register_signal_handler (int signum, <b>globus_bool_t</b> persist, <b>globus_callback_func_t</b> callback_func, void * callback_user_arg, <b>globus_callback_space_t</b> space)</h3>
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
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
