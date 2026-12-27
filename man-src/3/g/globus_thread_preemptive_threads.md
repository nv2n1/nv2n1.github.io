---

title: "globus_thread_preemptive_threads(3)"
name: "globus_thread_preemptive_threads"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_thread_preemptive_threads/"
description: "globus_thread – Threading"
---

<p>globus_thread – Threading</p>
<p> <br/> - Portable Thread Abstraction.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Mutual Exclusion Mutual Exclusion. Condition Variables Condition Variables. Thread-Specific Storage Thread-Specific Storage. One-time execution One-time execution.</p><h3>Data Structures</h3><p>union globus_thread_t Thread ID. union globus_threadattr_t Thread attributes. union globus_thread_key_t Thread-specific data key.</p><h3>Macros</h3><pre><code>#define GLOBUS_THREAD_CANCEL_DISABLE 0
Disable thread cancellation value. #define GLOBUS_THREAD_CANCEL_ENABLE 1
Enable thread cancellation value. #define GLOBUS_THREAD_MODULE
Thread Module.</code></pre><h3>Typedefs</h3><pre><code>typedef void(* globus_thread_key_destructor_func_t) (void *value)
Thread-specific data destructor.</code></pre><h3>Functions</h3><p>int globus_thread_set_model (const char *model) Select threading model for an application. int globus_thread_create (globus_thread_t *thread, globus_threadattr_t *attr, globus_thread_func_t func, void *user_arg) Create a new thread. void globus_thread_yield (void) Yield execution to another thread. void globus_thread_exit (void *value) Terminate the current thread. int globus_thread_sigmask (int how, const sigset_t *new_mask, sigset_t *old_mask) Modify the current thread's signal mask. int globus_thread_kill (globus_thread_t thread, int sig) Send a signal to a thread. globus_thread_t globus_thread_self (void) Determine the current thread's ID. globus_bool_t globus_thread_equal (globus_thread_t thread1, globus_thread_t thread2) Check whether thread identifiers match. globus_bool_t globus_thread_preemptive_threads (void) Indicate whether the active thread model supports preemption. globus_bool_t globus_i_am_only_thread (void) Determine if threads are supported. void * globus_thread_cancellable_func (void *(*func)(void *), void *arg, void(*cleanup_func)(void *), void *cleanup_arg, globus_bool_t execute_cleanup) Execute a function with thread cleanup in case of cancellation. int globus_thread_cancel (globus_thread_t thr) Cancel a thread. void globus_thread_testcancel (void) Thread cancellation point. int globus_thread_setcancelstate (int state, int *oldstate) Set the thread's cancellable state.</p><h2>Detailed Description</h2>
<p>Portable Thread Abstraction.</p>
<p>The Globus runtime includes support for portably creating threads on POSIX and Windows systems. It also provides a callback-driven system for applications that may use threads but don't require them. The Globus Thread API is modeled closely after the POSIX threads API.</p>

<p>Applications can choose whether to run as threaded or non-threaded at runtime by either setting the GLOBUS_THREAD_MODEL environment variable or calling the <b>globus_thread_set_model()</b> function prior to activating any Globus modules.</p>

<p>The Globus thread system provides primitives for mutual exclusion (<b>globus_mutex_t</b>, <b>globus_rmutex_t</b>, globus_rw_mutex_t), event synchronization (<b>globus_cond_t</b>), one-time execution (globus_once_t), and threading (<b>globus_thread_t</b>).</p>

<p>In non-threaded operation, <b>globus_cond_wait()</b> and its variants will poll the callback queue and I/O system to allow event-driven programs to run in the absence of threads. The <b>globus_thread_create()</b> function will fail in that model. Other primitive operations will return success but not provide any thread exclusion as there is only one thread.</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_THREAD_CANCEL_DISABLE 0</h3>
<p>Disable thread cancellation value.</p>
<p><b>See also</b></p>
<p><b>globus_thread_setcancelstate()</b></p> <h3>#define GLOBUS_THREAD_CANCEL_ENABLE 1</h3>
<p>Enable thread cancellation value.</p>
<p><b>See also</b></p>
<p><b>globus_thread_setcancelstate()</b></p> <h2>Function Documentation</h2> <h3><b>globus_bool_t</b> globus_i_am_only_thread (void )</h3>
<p>Determine if threads are supported. The <b>globus_i_am_only_thread()</b> function determines whether multiple threads may be running in this process.</p>
<p><b>Returns</b></p>
<p>The <b>globus_i_am_only_thread()</b> function returns GLOBUS_TRUE if the current thread model is the &quot;none&quot; thread model; GLOBUS_FALSE otherwise.</p> <h3>int globus_thread_cancel (<b>globus_thread_t</b> thr)</h3>
<p>Cancel a thread. The <b>globus_thread_cancel()</b> function cancels the thread with the identifier <i>thr</i> if it is still executing. If it is running with a cancellation cleanup stack, the functions in that stack are executed. The target thread's cancel state determines when the cancellation is delivered.</p>

<p><b>Parameters</b></p>
<p><i>thr</i> The id of the thread to cancel</p>
<p><b>Returns</b></p>
<p>On success, the <b>globus_thread_cancel()</b> function delivers the cancellation to the target thread and returns GLOBUS_SUCCESS. If an error occurs, <b>globus_thread_cancel()</b> returns an implementation-specific non-zero error value.</p> <h3>void * globus_thread_cancellable_func (void *(* func )(void *), void * arg, void(* cleanup_func )(void *), void * cleanup_arg, <b>globus_bool_t</b> execute_cleanup)</h3>
<p>Execute a function with thread cleanup in case of cancellation. The <b>globus_thread_cancellable_func()</b> function provides an interface to POSIX thread cancellation points that does not rely on preprocessor macros. It is roughly equivalent to</p>

<pre>pthread_cleanup_push(cleanup_func, cleanup_arg);
(*func)(arg);
pthread_cleanup_pop(execute_cleanup)
</pre>
<p><b>Parameters</b></p>
<p><i>func</i> Pointer to a function which may be cancelled.
<br/>
<i>arg</i> Parameter to the <i>func</i> function.
<br/>
<i>cleanup_func</i> Pointer to a function to execute if thread cancellation occurs during <i>func</i>.
<br/>
<i>cleanup_arg</i> Parameter to the <i>cleanup_func</i> function.
<br/>
<i>execute_cleanup</i> Flag indicating whether the function pointed to by <i>cleanup_func</i> should be executed after <i>func</i> completes even if it is not cancelled.</p>
<p><b>Returns</b></p>
<p><b>globus_thread_cancellable_func()</b> returns the value returned by <i>func</i>.</p> <h3>int globus_thread_create (<b>globus_thread_t</b> * thread, <b>globus_threadattr_t</b> * attr, globus_thread_func_t func, void * user_arg)</h3>
<p>Create a new thread. The <b>globus_thread_create()</b> function creates a new thread of execution in the current process to run the function pointed to by the <i>func</i> parameter passed the <i>user_arg</i> value as its only parameter. This new thread will be detached, so that storage associated with the thread will be automatically reclaimed by the operating system. A thread identifier will be copied to the value pointed by the <i>thread</i> parameter if it is non-NULL. The caller may use this thread identifier to signal or cancel this thread. The <i>attr</i> parameter is ignored by this function. If the &quot;none&quot; threading model is used by an application, then this function will always fail. One alternative that will work both with and without threads is to use the functions in the <b>Globus Callback API </b>.</p>

<p><b>Parameters</b></p>
<p><i>thread</i> Pointer to a variable to contain the new thread's identifier.
<br/>
<i>attr</i> Ignored
<br/>
<i>func</i> Pointer to a function to start in the new thread.
<br/>
<i>user_arg</i> Argument to the new thread's function.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_thread_create()</b> will start a new thread, invoking (*func)(user_arg), modify the value pointed to by the <i>thread</i> parameter to contain the new thread's identifier and return GLOBUS_SUCCESS. If an error occurs, then the value of <i>thread</i> is undefined and <b>globus_thread_create()</b> returns an implementation-specific non-zero error value.</p> <h3><b>globus_bool_t</b> globus_thread_equal (<b>globus_thread_t</b> thread1, <b>globus_thread_t</b> thread2)</h3>
<p>Check whether thread identifiers match. The <b>globus_thread_equal()</b> function checks whether the thread identifiers passed as the <i>thread1</i> and <i>thread2</i> parameters refer to the same thread. If so, <b>globus_thread_equal()</b> returns GLOBUS_TRUE; otherwise GLOBUS_FALSE.</p>

<p><b>Parameters</b></p>
<p><i>thread1</i> Thread identifier to compare.
<br/>
<i>thread2</i> Thread identifier to compare.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_TRUE</i> thread1 and thread2 refer to the same thread.
<br/>
<i>GLOBUS_FALSE</i> thread1 and thread2 do not refer to the same thread.</p> <h3>void globus_thread_exit (void * value)</h3>
<p>Terminate the current thread. The <b>globus_thread_exit()</b> terminates the current thread with the value passed to it. This function does not return.</p> <h3>int globus_thread_kill (<b>globus_thread_t</b> thread, int sig)</h3>
<p>Send a signal to a thread. The <b>globus_thread_kill()</b> function sends the signal specified by the <i>sig</i> number to the thread whose ID matches the <i>thread</i> parameter. Depending on the signal mask of that thread, this may result in a signal being delivered or not, and depending on the process's signal actions, a signal handler, termination, or no operation will occur in that thread.</p>

<p><b>Parameters</b></p>
<p><i>thread</i> The thread identifier of the thread to signal.
<br/>
<i>sig</i> The signal to send to the thread.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_thread_kill()</b> queues the signal for delivery to the specified thread and returns GLOBUS_SUCCESS. If an error occurs, <b>globus_thread_kill()</b> returns an implementation-specific non-zero error value.</p> <h3><b>globus_bool_t</b> globus_thread_preemptive_threads (void )</h3>
<p>Indicate whether the active thread model supports preemption.</p>
<p><b>Returns</b></p>
<p>The <b>globus_thread_preemptive_threads()</b> function returns GLOBUS_TRUE if the current thread model supports thread preemption; otherwise it returns GLOBUS_FALSE.</p> <h3><b>globus_thread_t</b> globus_thread_self (void )</h3>
<p>Determine the current thread's ID. The <b>globus_thread_self()</b> function returns the thread identifier of the current thread. This value is unique among all threads which are running at any given time.</p>
<p><b>Returns</b></p>
<p>The <b>globus_thread_self()</b> function returns the current thread's ID.</p> <h3>int globus_thread_set_model (const char * model)</h3>
<p>Select threading model for an application. The <b>globus_thread_set_model()</b> function selects which runtime model the current application will use. By default, the Globus runtime uses a non-threaded model. Additional models may be available based on system support: pthread, or windows. This function must be called prior to activating any globus module, as it changes how certain functions (like <b>globus_mutex_lock()</b> and <b>globus_cond_wait()</b>) behave. This function overrides the value set by the GLOBUS_THREAD_MODEL environment variable.</p>

<p>The <b>globus_thread_set_model()</b> function will fail if a Globus module has been activated already.</p>

<p><b>Parameters</b></p>
<p><i>model</i> The name of the thread model to use. Depending on operating system capabilities, this may be &quot;none&quot;, &quot;pthread&quot;, &quot;windows&quot;, or some other custom thread implementation. The corresponding libtool module &quot;libglobus_thread_pthread.la&quot; or &quot;libglobus_thread_windows.la&quot; must be installed on the system for it to be used.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_thread_set_model()</b> sets the name of the thread model to use and returns GLOBUS_SUCCESS. If an error occurs, then <b>globus_thread_set_model()</b> returns GLOBUS_FAILURE.</p> <h3>int globus_thread_setcancelstate (int state, int * oldstate)</h3>
<p>Set the thread's cancellable state. The <b>globus_thread_setcancelstate()</b> function sets the current cancellation state to either GLOBUS_THREAD_CANCEL_DISABLE or GLOBUS_THREAD_CANCEL_ENABLE, do control whether <b>globus_thread_cancel()</b> is able to cancel this thread.</p>

<p><b>Parameters</b></p>
<p><i>state</i> The desired cancellation state. If the value is GLOBUS_THREAD_CANCEL_DISABLE, then cancellation will be disabled for this thread. If the value is GLOBUS_THREAD_CANCEL_ENABLE, then cancellation will be enabled for this thread.
<br/>
<i>oldstate</i> A pointer to a value which will be set to the value of the thread's cancellation state when this function call began. This may be NULL if the caller is not interested in the previous value.</p>
<p><b>Returns</b></p>
<p>On success, the <b>globus_thread_setcancelstate()</b> function modifies the thread cancellation state, modifies oldstate (if non-NULL) to the value of its previous state, and returns GLOBUS_SUCCESS. If an error occurs, <b>globus_thread_setcancelstate()</b> returns an implementation-specific non-zero error value.</p> <h3>int globus_thread_sigmask (int how, const sigset_t * new_mask, sigset_t * old_mask)</h3>
<p>Modify the current thread's signal mask. The <b>globus_thread_sigmask()</b> function modifies the current thread's signal mask and returns the old value of the signal mask in the value pointed to by the <i>old_mask</i> parameter. The <i>how</i> parameter can be one of SIG_BLOCK, SIG_UNBLOCK, or SIG_SETMASK to control how the signal mask is modified.</p>

<p><b>Parameters</b></p>
<p><i>how</i> Flag indicating how to interpret <i>new_mask</i> if it is non-NULL. If <i>how</i> is SIG_BLOCK, then all signals in <i>new_mask</i> are blocked, as well as any which were previously blocked. If <i>how</i> is SIG_UNBLOCK, then all signals in which were previously blocked in <i>new_mask</i> are unblocked. If <i>how</i> is SIG_SETMASK, then the old signal mask is replaced with the value of <i>new_mask</i>.
<br/>
<i>new_mask</i> Set of signals to block or unblock, based on the <i>how</i> parameter.
<br/>
<i>old_mask</i> A pointer to be set to the old signal mask associated with the current thread.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_thread_sigmask()</b> modifies the signal mask, modifies the value pointed to by <i>old_mask</i> with the signal mask prior to this function's execution and returns GLOBUS_SUCCESS. If an error occurs, <b>globus_thread_sigmask()</b> returns an implementation-specific non-zero error value.</p> <h3>void globus_thread_testcancel (void )</h3>
<p>Thread cancellation point. The <b>globus_thread_testcancel()</b> function acts as a cancellation point for the current thread. If a thread has called <b>globus_thread_cancel()</b> and cancellation is enabled, this will cause the thread to be cancelled and any functions on the thread's cleanup stack to be executed. This function will not return if the thread is cancelled.</p> <h3>void globus_thread_yield (void )</h3>
<p>Yield execution to another thread. The <b>globus_thread_yield()</b> function yields execution to other threads which are ready for execution. The current thread may continue to execute if there are no other threads in the system's ready queue.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
