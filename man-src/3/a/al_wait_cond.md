---
title: "al_wait_cond(3)"
name: "al_wait_cond"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_wait_cond/"
description: "al_wait_cond – Allegro 5 API"
---

<p>al_wait_cond – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_wait_cond(ALLEGRO_COND *cond, ALLEGRO_MUTEX *mutex)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>On entering this function, mutex must be locked by the calling thread. The function will atomically release mutex and block on cond. The function will return when cond is “signalled”, acquiring the lock on the mutex in the process.</p>
<p>Example of proper use:</p>
<dl> 
 
<dd> <pre>al_lock_mutex(mutex);
while (something_not_true) {
   al_wait_cond(cond, mutex);
}
do_something();
al_unlock_mutex(mutex);
    </pre> </dd>
</dl>
<p>The mutex should be locked before checking the condition, and should be rechecked al_wait_cond(3alleg5) returns. al_wait_cond(3alleg5) can return for other reasons than the condition becoming true (e.g. the process was signalled). If multiple threads are blocked on the condition variable, the condition may no longer be true by the time the second and later threads are unblocked. Remember not to unlock the mutex prematurely.</p> <h2>SEE ALSO</h2>
<p>al_wait_cond_until(3alleg5), al_broadcast_cond(3alleg5), al_signal_cond(3alleg5).</p>
