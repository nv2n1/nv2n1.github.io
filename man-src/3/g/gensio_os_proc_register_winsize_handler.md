---
title: "gensio_os_proc_register_winsize_handler(3)"
name: "gensio_os_proc_register_winsize_handler"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_os_proc_register_winsize_handler/"
description: "gensio_os_funcs – Abstraction for some operating system functions used by the gensio library"
---

<p>gensio_os_funcs – Abstraction for some operating system functions used by the gensio library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio_os_funcs_public.h&gt;</code></pre><p>struct gensio_os_funcs {}</p><pre><code>int gensio_default_os_hnd(int wake_sig, struct gensio_os_funcs **o)
int gensio_alloc_os_funcs(int wake_sig, struct gensio_os_funcs **o,
unsigned int flags, ...)
int gensio_unix_funcs_alloc(struct selector_s *sel, int wake_sig,
struct gensio_os_funcs **o)
int gensio_win_funcs_alloc(struct gensio_os_funcs **o)
void gensio_os_funcs_free(struct gensio_os_funcs *o);
int gensio_os_proc_setup(struct gensio_os_funcs *o,
struct gensio_os_proc_data **data)
void gensio_os_proc_cleanup(struct gensio_os_proc_data *data);
int gensio_os_thread_setup(struct gensio_os_funcs *o);
sigset_t *gensio_os_proc_unix_get_wait_sigset(
struct gensio_os_proc_data *data);
int gensio_os_new_thread(struct gensio_os_funcs *o,
void (*start_func)(void *data), void *data,
struct gensio_thread **thread_id);
int gensio_os_wait_thread(struct gensio_thread *thread_id);
int gensio_os_proc_register_term_handler(struct gensio_os_proc_data *data,
void (*handler)(void *handler_data),
void *handler_data);
int gensio_os_proc_register_reload_handler(struct gensio_os_proc_data *data,
void (*handler)(void *handler_data),
void *handler_data);
int gensio_os_proc_register_winsize_handler(struct gensio_os_proc_data *data,
struct gensio_iod *console_iod,
void (*handler)(int x_chrs, int y_chrs,
int x_bits, int y_bits,
void *handler_data),
void *handler_data);
void *gensio_os_funcs_zalloc(struct gensio_os_funcs *o, gensiods len);
void gensio_os_funcs_zfree(struct gensio_os_funcs *o, void *data);
struct gensio_lock *gensio_os_funcs_alloc_lock(struct gensio_os_funcs *o);
void gensio_os_funcs_free_lock(struct gensio_os_funcs *o,
struct gensio_lock *lock);
void gensio_os_funcs_lock(struct gensio_os_funcs *o,
struct gensio_lock *lock);
void gensio_os_funcs_unlock(struct gensio_os_funcs *o,
struct gensio_lock *lock);
void gensio_os_funcs_get_monotonic_time(struct gensio_os_funcs *o,
gensio_time *time);
struct gensio_timer *gensio_os_funcs_alloc_timer(struct gensio_os_funcs *o,
void (*handler)(struct gensio_timer *t,
void *cb_data),
void *cb_data);
void gensio_os_funcs_free_timer(struct gensio_os_funcs *o,
struct gensio_timer *timer);
int gensio_os_funcs_start_timer(struct gensio_os_funcs *o,
struct gensio_timer *timer,
gensio_time *timeout);
int gensio_os_funcs_start_timer_abs(struct gensio_os_funcs *o,
struct gensio_timer *timer,
gensio_time *timeout);
int gensio_os_funcs_stop_timer(struct gensio_os_funcs *o,
struct gensio_timer *timer);
int gensio_os_funcs_stop_timer_with_done(struct gensio_os_funcs *o,
struct gensio_timer *timer,
void (*done_handler)(struct gensio_timer *t,
void *cb_data),
void *cb_data);
struct gensio_runner *gensio_os_funcs_alloc_runner(struct gensio_os_funcs *o,
void (*handler)(struct gensio_runner *r,
void *cb_data),
void *cb_data);
void gensio_os_funcs_free_runner(struct gensio_os_funcs *o,
struct gensio_runner *runner);
int gensio_os_funcs_run(struct gensio_os_funcs *o,
struct gensio_runner *runner);
typedef void (gensio_vlog_func)(struct gensio_os_funcs *o,
enum gensio_log_levels level,
const char *log, va_list args);
void gensio_os_funcs_set_vlog(struct gensio_os_funcs *o,
gensio_vlog_func func);
int gensio_os_funcs_service(struct gensio_os_funcs *o, gensio_time *timeout);
int gensio_os_funcs_handle_fork(struct gensio_os_funcs *o);
struct gensio_waiter *gensio_os_funcs_alloc_waiter(struct gensio_os_funcs *o);
void gensio_os_funcs_free_waiter(struct gensio_os_funcs *o,
struct gensio_waiter *waiter);
int gensio_os_funcs_wait(struct gensio_os_funcs *o,
struct gensio_waiter *waiter, unsigned int count,
gensio_time *timeout);
int gensio_os_funcs_wait_intr(struct gensio_os_funcs *o,
struct gensio_waiter *waiter, unsigned int count,
gensio_time *timeout);
int gensio_os_funcs_wait_intr_sigmask(struct gensio_os_funcs *o,
struct gensio_waiter *waiter,
unsigned int count,
gensio_time *timeout,
struct gensio_os_proc_data *proc_data);
void gensio_os_funcs_wake(struct gensio_os_funcs *o,
struct gensio_waiter *waiter);
void gensio_os_funcs_set_data(struct gensio_os_funcs *o, void *data);
void *gensio_os_funcs_get_data(struct gensio_os_funcs *o);</code></pre><h2>DESCRIPTION</h2>
<p>This structure provides an abstraction for the gensio library that lets it work with various event libraries. It provides the following basic functions:</p>
<dl> 
<dt>memory allocation - Allocate and free memory.</dt> 
 
<dt>mutexes - Provide mutual exclusion.</dt> 
 
<dt>file handler callbacks - Allows file descriptors to be monitored</dt> 
<dd>and report when I/O is ready on them.</dd> 
<dt>timers - Call callbacks after a certain amount of time has elapsed.</dt> 
 
<dt>runners - Run a function in a new execution context. Calling callbacks</dt> 
<dd>straight from user functions can result in deadlocks, this provides a way to call callbacks from a separate context.</dd> 
<dt>waiters - Wait for operations to occur while running timers, runners</dt> 
<dd>and watching for file descriptors.</dd> 
<dt>logging - Allow the gensio library to generate logs to report issues.</dt> 

</dl>
<p>This document describes the public functions that users can use. An os handler has many other functions for use by gensios, these are documented in the os funcs include file.</p>
<p>The basic issue is that there are various event handling libraries (Tcl/Tk, glib, Xlib, custom ones, etc.) and you may want to integrate the gensio library with one of these. Even though it's a bit of a pain to have to pass one of these around, it adds needed flexibility.</p>
<p><b>gensio_default_os_hnd (Deprecated)</b> provides a way to get the default OS function handler for the platform. The same value will be returned each time, only one is created. You should generally use this one unless you have a special need as documented above. Use of this is now discouraged in general. Having two independent parts of a system share an OS funcs without knowing about it is likely to lead to issues. If a program knows it is the only thing using it, then this is ok for now, but it's going to be deprecated at some point.</p>
<p><b>gensio_alloc_os_funcs</b> allocates a new OS function handler for the platform, for Unix or Windows. Multiple OS handlers can be used to handle different I/O at different priorities. When you create a gensio, all I/O callbacks will be handled from the OS handler used to create it. So you can run different OS handlers in threads of different priority to run different gensios at different priority. Otherwise there is not much reason for more than one of these.</p>
<p>The <i>wake_sig</i> parameter usage on Windows is unused. For Unix systems, this signal is used to signal other processes that may be waiting that they need to wake up. This is used to wake up a process waiting on a waiter, and it's used to signal all waiting processes if a timer is added that is sooner than any other timer so they can adjust their waits.</p>
<p>If you are running your program in a single thread, you can safely pass zero into this parameter. If you pass in anything but zero, it will set up that signal by removing it from the sigmask and installing a handler for it.</p>
<p>If your app is multi-threaded (or, more accurately, if your app has multiple threads that are making gensio calls) you must pass a valid signal into this, and you must set up an empty handler for this signal, and the signal must be blocked in all threads that call a wait function. You should not use this signal for anything else. The function that allocates a signal handler will block the signal in the calling thread, and that sigmask is passed on to other threads it creates. But if you have allocated threads before allocating the os funcs, you must make sure those other threads have this signal blocked.</p>
<p>You can pass in GENSIO_OS_FUNCS_DEFAULT_THREAD_SIGNAL to take the default signal handler, which is SIGUSR1.</p>
<p>On unix, <b>gensio_os_proc_setup</b> function handles all the above mentioned signal setup for you (blocking signals, setting signal handler), for the wake signal as above and also for some other signals like SIGTERM, SIGCHILD, SIGPIPE, and others. You should generally use that unless you have special needs. It also does neccessary setup on Windows.</p>
<p>Also, if you pass in a different value to <b>gensio_default_os_hnd</b> than the first one you passed in, it will return <i>GE_INVAL.</i> You can pass in different values to <b>gensio_unix_funcs_alloc</b> calls, and it will use them, but there's not much value in this. The os funcs for Unix can share a signal handler. And there's not much value is multiple OS funcs, anyway.</p>
<p><b>gensio_os_thread_setup</b> is much like gensio_os_proc_setup, but it only sets up the signal handlers and blocking signals for the wakeup signal, it doesn't do any of the other setup. It allows you to bring a thread in to gensio that wasn't created by gensio. It also does some necessary setup on Windows for the thread. If you have no signal handling needs, you can generally use this instead of <b>gensio_os_proc_setup().</b> If you have signal handling needs, one thread should call <b>gensio_os_proc_setup()</b> and all other threads should call this function if they were not created by gensio.</p>
<p><b>gensio_unix_funcs_alloc</b> and <b>gensio_win_funcs_alloc</b> allocate the normal os funcs for Unix and Windows based systems, respectively.</p>
<p>The <i>sel</i> parameter for Unix allows you to create your own selector object and pass it to the OS handler. Passing in NULL will cause it to allocate it's own selector object. See the selector.h include file for details.</p>
<p>The <i>wake_sig</i> value is a signal for use by the OS functions for internal communication between threads. If you are running a multi-threaded application, you must provide a valid signal that you don't use for any other purpose, generally <b>SIGUSR1</b> or <b>SIGUSR2.</b> You can use <b>GENSIO_DEF_WAKE_SIG</b> which is zero on Windows and <b>SIGUSR1</b> on Unix.</p>
<p>The <i>gensio_os_proc_setup</i> function does all the standard setup for a process. You should almost certainly use this function. On Windows this sets up some basic things so termination registering will work, but on Unix it does all the signal handling setup, so you don't have to do all the things mentioned above. This will block SIGPIPE (because those come in when connections die and most applications don't care), SIGCHLD (those come in for stdio and pty gensios), and the <i>wake_sig</i> if that is set. It also install signal handlers for SIGCHLD and the <i>wake_sig</i> (if set) and sets up a signal mask.</p>
<p>For Unix this is generally what you want, you don't want SIGPIPE doing bad things and having SIGCHLD wake up a wait can speed things up a bit when waiting for subprograms.</p>
<p>If you use the <i>gensio_os_funcs_wait_intr_sigmask</i> OS function, you must pass the proc_data value returned by <i>gensio_os_proc_setup</i> into that. If you want to modify the wait signal mask, you can use <i>gensio_os_proc_unix_get_wait_sigset</i> to fetch a pointer to it and modify it.</p>
<p>Note that if you call this more than once without calling <i>gensio_os_proc_cleanup</i> inbetween, it will return <i>GE_INUSE.</i></p>
<p>The <i>gensio_os_proc_cleanup</i> function undoes all the changes <i>gensio_os_proc_setup</i> does, along with unregistering any signal handlers done by register calls. On Unix it restores the signal mask and signal handlers it sets to their previous values. On Windows it remove registered handlers.</p>
<p>The <i>gensio_os_new_thread</i> function starts a new thread at <b>start_func</b> passing in the given data value. It returns a <b>thread_id</b> that you must pass into the wait function. This is just basic generic threads, you can use your OS functions if you need more control over the threads. If you use threads, make sure to see the notes above about setting up for them properly. This must be called from a thread that is already set up.</p>
<p>The <i>gensio_os_wait_thread</i> waits for a thread to stop. Note that it does not cause the thread to stop, it waits for it to stop. You have to cause the thread to stop yourself.</p>
<p>The <i>gensio_os_proc_register_term_handler</i> function passes a handler to call when a termination (SIGINT, SIGQUIT, SIGTERM on Unix, console control handler or WM_CLOSE on windows) is received by the process. Set <b>handler</b> to <b>NULL</b> to disable. If you do this on Unix, the signals will be blocked except when in a wait or service call. Call this before starting any other threads so they inherit the proper sigmask.</p>
<p>The <i>gensio_os_proc_register_reload_handler</i> sets the function to call when a reload is requested by the operating system (SIGHUP on Unix). Set <b>handler</b> to <b>NULL</b> to disable. On Unix, this will cause SIGHUP to be blocked except when in a wait or service call. Call this before starting any other threads so they inherit the proper sigmask.</p>
<p>The <i>gensio_os_proc_register_winsize_handler</i> function sets the function to call when a console window size change is requested by the operating system (SIGWINCH on Unix, through the console interface on Windows). It will supply the new size parameters. Set <b>handler</b> and <b>console_iod</b> to <b>NULL</b> to disable. Note that the handler will be called with current window size parameters after this is called. This may be called after threads are started, the SIGWINCH signal mask is set up by default in gensio_os_proc_setup on *nix systems.</p>
<p><b>gensio_os_funcs_zalloc</b> allocates a block of memory and zeroes it. The <b>gensio</b> library has it's own allocator/deallocator that is using in testing to track if all allocated data is freed when the tests shut down, and to catch memory overruns, underruns, and use after free errors. Returns <b>NULL</b> if the memory cannot be allocated. Use <b>gensio_os_funcs_zfree</b> to free the allocated memory.</p>
<p><b>gensio_os_funcs_alloc_lock</b> allocates a mutex that can be used for locking by the user. Use <b>gensio_os_funcs_lock</b> and <b>gensio_os_funcs_unlock</b> to lock/unlock the mutex. The <b>gensio_os_funcs_free_lock</b> will make sure the lock is not locked and free the data associated with the lock. Note that even for os funcs that don't implement locks, this will implement a counter to make sure that all locks are balanced.</p>
<p><b>gensio_os_funcs_get_monotonic_time</b> returns a time value from the monotonic clock used for <b>gensio_os_start_timer_abs.</b> It can also be used as a standard monotonic clock, but is not a wall clock of any kind.</p>
<p><b>gensio_os_funcs_set_vlog</b> <i>must</i> be called by the user to set a log handling function for the os funcs. If something goes wrong internally in the gensio library, this log function will be called to report the issue.</p>
<p>Timers are allocated with <b>gensio_os_funcs_alloc_timer.</b> When the timer expires, the <b>handlers</b> will be called with the given <b>cb_data.</b> This will return <b>NULL</b> if the timer cannot be allocated. Timers are not running when allocated, the must be started with <b>gensio_os_funcs_start_timer,</b> or <b>gensio_os_funcs_start_timer_abs.</b> The first starts a timer relative to the current time. The second starts a timer based upon a monotonic clock, see <b>gensio_os_funcs_get_monotonic_time</b> for details. These will return <b>GE_INUSE</b> if the timer was already running. To stop a timer, call either <b>gensio_os_funcs_stop_timer</b> or <b>gensio_os_funcs_stop_timer_with_done.</b> These both return <b>GE_TIMEDOUT</b> if the timer is not running. The first has no way to assure that the timer is finished running its handlers; the timer handler may still be active when it returns. If it does not return an error, the second will call the <b>done_handler</b> function when the timer is completely stopped and all the handlers are finished. The second also returns <b>GE_INUSE</b> if the timer has already been stopped but the done handler hasn't been called yet. Note that you cannot start the timer again until the done handler is called. And finally, to free a timer, use <b>gensio_os_funcs_free_timer.</b> The timer should not be running when calling this.</p>
<p>Runners are sort of like zero-time timers, they will just be called immediately. They are useful for escaping from deep locking situations where you want to do something at the base context. Use <b>gensio_os_funcs_alloc_runner</b> to allocate one of these. It returns <b>NULL</b> if the runner cannot be allocated. <b>gensio_os_funcs_run</b> causes the handler to be called. It returns <b>GE_INUSE</b> if the runner is currently already scheduled to be run. And <b>gensio_os_funcs_free_runner</b> frees the runner. It should not be currently scheduled to run.</p>
<p><b>gensio_os_funcs_service</b> provides the main service function to run timers, runners, I/O handling, etc. If it is interrupted by a signal (on Unix), it returns <b>GE_INTERRUPTED.</b> If <b>timeout</b> is non-NULL, it is a relative amount of time to wait and this will return <b>GE_TIMEDOUT</b> if the timeout expires. Note that for long timeouts (days) this may return early on some os funcs, so don't rely on this for timing. When this returns, the timeout will be updated to any remaining time, even on an early timeout. Generally you don't use this function, you use waiters instead.</p>
<p>Call <b>gensio_os_funcs_handle_fork</b> in the child function after a fork (Unix only). This cleans up various things and readies the gensio library to be used after a fork. If this returns an error, it is likely that the gensio library is unusable on the child.</p>
<p>Waiters are used to wait for things to happen. When the thing happens occurs, that code should call wake to wake the waiter. Normal servicing of tiers, runners, I/O, etc. are done while waiting. Waiters and wakes are count based, if you call the wake before the wait that's ok, the wake will be waiting when the wait happens. If you call wake 3 times, there are 3 wakes pending. To allocate a waiter, call <b>gensio_os_funcs_alloc_waiter.</b> It returns NULL if it cannot allocate the waiter. <b>gensio_os_funcs_wait</b> waits for <b>count</b> wakeups to be done and then returns zero. If <b>timeout</b> is <b>NULL</b> it waits forever. Otherwise if the timeout expires it returns <b>GE_TIMEDOUT</b> and the timeout is updated to the remaining time. If this times out, no wakeups are &quot;used&quot; by the function, if only some are pending those are still pending. <b>gensio_os_funcs_wait_intr</b> is like <b>gensio_os_funcs_wait</b> except if an signal is received (Unix only) it will return <b>GE_INTERRUPTED.</b> <b>gensio_os_funcs_wait_intr_sigmask</b> is like <b>gensio_os_funcs_wait_intr</b> but allows a user-specified signal mask to be installed (Unix only). See <b>gensio_os_proc_setup</b> for details. To send a single wakeup to a waiter, use <b>gensio_os_funcs_wake.</b> And, of course, call <b>gensio_os_funcs_free_waiter</b> to free a waiter.</p>
<p>An os funcs has a single void pointer that the user may install some data in for their own use. Use <b>gensio_os_funcs_set_data</b> to set this data and <b>gensio_os_funcs_get_data</b> to retrieve it.</p>
 <h2>RETURN VALUES</h2>
<p>Return values are documented in the text above.</p> <h2>SEE ALSO</h2>
<p>gensio_set_log_mask(3), gensio_get_log_mask(3), gensio_log_level_to_str(3), gensio(5), gensio_err(3)</p>
