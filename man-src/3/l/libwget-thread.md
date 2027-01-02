---
title: "libwget-thread(3)"
name: "libwget-thread"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-thread/"
description: "libwget-thread – Implementation of multi-threading basic functionality"
---

<p>libwget-thread – Implementation of multi-threading basic functionality</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct wget_thread_st struct wget_thread_mutex_st struct wget_thread_cond_st</p><h3>Functions</h3><pre><code>int wget_thread_mutex_init (wget_thread_mutex *mutex)
int wget_thread_mutex_destroy (wget_thread_mutex *mutex)
void wget_thread_mutex_lock (wget_thread_mutex mutex)
void wget_thread_mutex_unlock (wget_thread_mutex mutex)
int wget_thread_cond_init (wget_thread_cond *cond)
int wget_thread_cond_destroy (wget_thread_cond *cond)
int wget_thread_cond_signal (wget_thread_cond cond)
int wget_thread_cond_wait (wget_thread_cond cond, wget_thread_mutex mutex, long long ms)
int wget_thread_start (wget_thread *thread, void *(*start_routine)(void *), void *arg, WGET_GCC_UNUSED int flags)
int wget_thread_cancel (WGET_GCC_UNUSED wget_thread thread)
int wget_thread_kill (WGET_GCC_UNUSED wget_thread thread, WGET_GCC_UNUSED int sig)
int wget_thread_join (wget_thread *thread)
wget_thread_id wget_thread_self (void)
bool wget_thread_support (void)</code></pre><h2>Detailed Description</h2>
<p>This is a wrapper around Gnulib's glthread functionality.</p>

<p>It currently supports Posix threads (pthreads), GNU Pth threads, Solaris threads and Windows threads.</p> <h2>Function Documentation</h2> <h3>int wget_thread_mutex_init (wget_thread_mutex * mutex)</h3>
<p><b>Parameters</b></p>
<p><i>mutex</i> The mutex to initialize</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure</p>
<p>Initializes the mutex.</p>

<p>After usage, a call to <b>wget_thread_mutex_destroy()</b> frees the allocated resources.</p> <h3>int wget_thread_mutex_destroy (wget_thread_mutex * mutex)</h3>
<p><b>Parameters</b></p>
<p><i>mutex</i> The mutex to destroy</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure</p>
<p>Free's the mutex and it's resources.</p>

<p>After calling this function, the mutex cannot be used any more.</p> <h3>void wget_thread_mutex_lock (wget_thread_mutex mutex)</h3>
<p><b>Parameters</b></p>
<p><i>mutex</i> The mutex to be locked</p>
<p>Creates a lock on the mutex.</p>

<p>To unlock the mutex, call <b>wget_thread_mutex_unlock()</b>.</p> <h3>void wget_thread_mutex_unlock (wget_thread_mutex mutex)</h3>
<p><b>Parameters</b></p>
<p><i>mutex</i> The mutex to be unlocked</p>
<p>Unlocks the mutex.</p> <h3>int wget_thread_cond_init (wget_thread_cond * cond)</h3>
<p><b>Parameters</b></p>
<p><i>cond</i> The conditional to initialize</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure</p>
<p>Initializes the conditional cond.</p>

<p>After usage, a call to <b>wget_thread_cond_destroy()</b> frees the allocated resources.</p> <h3>int wget_thread_cond_destroy (wget_thread_cond * cond)</h3>
<p><b>Parameters</b></p>
<p><i>cond</i> The conditional to destroy</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure</p>
<p>Free's the conditional cond and it's resources.</p>

<p>After calling this function, cond cannot be used any more.</p> <h3>int wget_thread_cond_signal (wget_thread_cond cond)</h3>
<p><b>Parameters</b></p>
<p><i>cond</i> The conditional to signal a condition</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure</p>
<p>Wakes up one (random) thread that waits on the conditional.</p> <h3>int wget_thread_cond_wait (wget_thread_cond cond, wget_thread_mutex mutex, long long ms)</h3>
<p><b>Parameters</b></p>
<p><i>cond</i> The conditional to wait for
<br/>
<i>mutex</i> The mutex needed for thread-safety
<br/>
<i>ms</i> The wait timeout in milliseconds</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure</p>
<p>Waits for a condition with a max. timeout of ms milliseconds.</p>

<p>To wait forever use a timeout lower or equal then 0.</p> <h3>int wget_thread_start (wget_thread * thread, void *(* start_routine )(void *), void * arg, WGET_GCC_UNUSED int flags)</h3>
<p><b>Parameters</b></p>
<p><i>thread</i> The thread variable to be initialized
<br/>
<i>start_routine</i> The thread function to start
<br/>
<i>arg</i> The argument given to start_routine
<br/>
<i>flags</i> Currently unused</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure</p>
<p>Start start_routine as own thread with argument arg.</p> <h3>int wget_thread_cancel (WGET_GCC_UNUSED wget_thread thread)</h3>
<p><b>Parameters</b></p>
<p><i>thread</i> Thread to cancel</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure</p>
<p>Currently a no-op function, since it's not portable.</p> <h3>int wget_thread_kill (WGET_GCC_UNUSED wget_thread thread, WGET_GCC_UNUSED int sig)</h3>
<p><b>Parameters</b></p>
<p><i>thread</i> Thread to send the signal to
<br/>
<i>sig</i> Signal to send</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure</p>
<p>Currently a no-op function, since it's not portable.</p> <h3>int wget_thread_join (wget_thread * thread)</h3>
<p><b>Parameters</b></p>
<p><i>thread</i> Thread to wait for</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero on failure</p>
<p>Wait until the thread has been stopped.</p>

<p>This function just waits - to stop a thread you have take your own measurements.</p> <h3>wget_thread_id wget_thread_self (void )</h3>
<p><b>Returns</b></p>
<p>The thread id of the caller.</p> <h3>bool wget_thread_support (void )</h3>
<p><b>Returns</b></p>
<p>Whether libwget supports multi-threading on this platform or not.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
