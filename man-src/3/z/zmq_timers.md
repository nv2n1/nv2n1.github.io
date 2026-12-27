---
title: "zmq_timers(3)"
name: "zmq_timers"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_timers/"
description: "zmq_timers – helper functions for cross-platform timers callbacks"
---

<p>zmq_timers – helper functions for cross-platform timers callbacks</p> <h2>SYNOPSIS</h2>
<pre><code>typedef void(zmq_timer_fn) (int timer_id, void *arg);
void *zmq_timers_new (void);</code></pre><p>int zmq_timers_destroy (void *timers_p);*</p><pre><code>int zmq_timers_add (void *timers, size_t interval, zmq_timer_fn handler, void *arg);
int zmq_timers_cancel (void *timers, int timer_id);
int zmq_timers_set_interval (void *timers, int timer_id, size_t interval);
int zmq_timers_reset (void *timers, int timer_id);
long zmq_timers_timeout (void *timers);
int zmq_timers_execute (void *timers);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_timers</i>*_ functions provide cross-platform access to timers callbacks. Once a timer has been registered, it will repeat at the specified interval until it gets manually cancelled. To run the callbacks, <i>zmq_timers_execute</i> must be ran.</p>
<p><i>zmq_timers_new</i> and <i>zmq_timers_destroy</i> manage the lifetime of a timer instance. <i>zmq_timers_new</i> creates and returns a new timer instance, while <i>zmq_timers_destroy</i> destroys it. A pointer to a valid timer must be passed as the <i>timers_p</i> argument of <i>zmq_timers_destroy</i>. In particular, <i>zmq_timers_destroy</i> may not be called multiple times for the same timer instance. <i>zmq_timers_destroy</i> sets the passed pointer to NULL in case of a successful execution.</p>
<p><i>zmq_timers_add</i> and <i>zmq_timers_cancel</i> manage the timers registered.</p>
<p><i>zmq_timers_add</i> registers a new <i>timer</i> with a given instance. <i>timers</i> must point to a valid <i>timers</i> object. The <i>interval</i> parameter specifies the expiration of the timer in milliseconds. <i>handler</i> and <i>arg</i> specify the callback that will be invoked on expiration and the optional parameter that will be passed through. The callback must be a valid function implementing the <i>zmq_timer_fn</i> prototype. An ID will be returned that can be used to modify or cancel the timer.</p>
<p><i>zmq_timers_cancel</i> will cancel the timer associated with <i>timer_id</i> from the instance <i>timers</i>.</p>
<p><i>zmq_timers_set_interval</i> will set the expiration of the timer associated with <i>timer_id</i> from the instance <i>timers</i> to <i>interval</i> milliseconds into the future.</p>
<p><i>zmq_timers_reset</i> will restart the timer associated with <i>timer_id</i> from the instance <i>timers</i>.</p>
<p><i>zmq_timers_timeout</i> will return the time left in milliseconds until the next timer registered with <i>timers</i> expires.</p>
<p><i>zmq_timers_execute</i> will run callbacks of all expired timers from the instance <i>timers</i>.</p> <h2>THREAD SAFETY</h2>
<p>Like most other 0MQ objects, timers are not thread-safe. All operations must be called from the same thread. Otherwise, behaviour is undefined.</p> <h2>RETURN VALUE</h2>
<p><i>zmq_timers_new</i> always returns a valid pointer to a poller.</p>
<p>All functions that return an int, return -1 in case of a failure. In that case, zmq_errno() can be used to query the type of the error as described below.</p>
<p><i>zmq_timers_timeout</i> returns the time left in milliseconds until the next timer registered with <i>timers</i> expires, or -1 if there are no timers left.</p>
<p>All other functions return 0 in case of a successful execution.</p> <h2>ERRORS</h2>
<p>On <i>zmq_timers_destroy</i>, <i>zmq_poller_cancel</i>, <i>zmq_timers_set_interval</i>, <i>zmq_timers_reset</i>, zmq_timers_timeout_, and <i>zmq_timers_execute</i>: <b>EFAULT</b>:: <i>timers</i> did not point to a valid timer. Note that passing an invalid pointer (e.g. pointer to deallocated memory) may cause undefined behaviour (e.g. an access violation).</p>
<p>On <i>zmq_timers_add</i>: <b>EFAULT</b>:: <i>timers</i> did not point to a valid timer or <i>handler</i> did not point to a valid function.</p>
<p>On <i>zmq_poller_cancel</i>, <i>zmq_timers_set_interval</i> and zmq_timers_timeout_: <b>EINVAL</b>:: <i>timer_id</i> did not exist or was already cancelled.</p> <h2>EXAMPLE</h2>
<p><b>Add one timer with a simple callback that changes a boolean.</b>.</p>
 <pre>    void handler (int timer_id_, void *arg_)
    {
        (void) timer_id_; //  Stop 'unused' compiler warnings
        *((bool *) arg_) = true;
    }
    ...
    void *timers = zmq_timers_new ();
    assert (timers);
    bool timer_invoked = false;
    const unsigned long full_timeout = 100;
    int timer_id =
      zmq_timers_add (timers, full_timeout, handler, &amp;timer_invoked);
    assert (timer_id);
    //  Timer should not have been invoked yet
    int rc = zmq_timers_execute (timers);
    assert (rc == 0);
    //  Wait half the time and check again
    long timeout = zmq_timers_timeout (timers);
    assert (rc != -1);
    msleep (timeout / 2);
    rc = zmq_timers_execute (timers);
    assert (rc == 0);
    // Wait until the end
    rc = msleep (zmq_timers_timeout (timers));
    assert (rc == 0);
    assert (timer_invoked);
    rc = zmq_timers_destroy (&amp;timers);
    assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
