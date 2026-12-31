---

title: "ck_epoch_poll(3)"
name: "ck_epoch_poll"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_epoch_poll/"
description: "ck_epoch_poll – non-blocking poll of epoch object for dispatch cycles"
---

<p><code>ck_epoch_poll</code> – non-blocking poll of epoch object for dispatch cycles</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_epoch.h&gt;
bool
ck_epoch_poll(ck_epoch_record_t *record);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_epoch_poll</code>(<var>3</var>) function will attempt to dispatch any functions associated with the object pointed to by <var>epoch</var> via <code>ck_epoch_call</code>(<var>3</var>) if deemed safe. This function is meant to be used in cases epoch reclamation cost must be amortized over time in a manner that does not affect caller progress.</p> <h2>RETURN VALUES</h2>
<p>This functions returns false if the following conditions are met: no memory was reclaimed, the records are not in a grace period and no forward progress was made.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if the object pointed to by <var>record</var> has not have been previously registered via <code>ck_epoch_register</code>(<var>3</var>).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_epoch_init/">ck_epoch_init</a>(3), <a href="/docs/linux/man/3-ck_epoch_register/">ck_epoch_register</a>(3), <a href="/docs/linux/man/3-ck_epoch_unregister/">ck_epoch_unregister</a>(3), <a href="/docs/linux/man/3-ck_epoch_recycle/">ck_epoch_recycle</a>(3), <a href="/docs/linux/man/3-ck_epoch_synchronize/">ck_epoch_synchronize</a>(3), <a href="/docs/linux/man/3-ck_epoch_reclaim/">ck_epoch_reclaim</a>(3), <a href="/docs/linux/man/3-ck_epoch_barrier/">ck_epoch_barrier</a>(3), <a href="/docs/linux/man/3-ck_epoch_call/">ck_epoch_call</a>(3), <a href="/docs/linux/man/3-ck_epoch_begin/">ck_epoch_begin</a>(3), <a href="/docs/linux/man/3-ck_epoch_end/">ck_epoch_end</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
