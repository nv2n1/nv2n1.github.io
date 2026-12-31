---

title: "ck_epoch_unregister(3)"
name: "ck_epoch_unregister"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_epoch_unregister/"
description: "ck_epoch_unregister – unregister a thread for epoch reclamation"
---

<p><code>ck_epoch_unregister</code> – unregister a thread for epoch reclamation</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_epoch.h&gt;
void
ck_epoch_unregister(ck_epoch_record_t *record);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_epoch_unregister</code>(<var>3</var>) function allows for the record pointed by the <var>record</var> pointer to be used as a return value by the <code>ck_epoch_recycle</code>(<var>3</var>) function. This record can now be used by another thread of execution. Behavior is undefined if the object pointed by <var>record</var> is modified in any way, even after a call is made to the <code>ck_epoch_unregister</code>(<var>3</var>) function.</p> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_epoch_init/">ck_epoch_init</a>(3), <a href="/docs/linux/man/3-ck_epoch_register/">ck_epoch_register</a>(3), <a href="/docs/linux/man/3-ck_epoch_recycle/">ck_epoch_recycle</a>(3), <a href="/docs/linux/man/3-ck_epoch_poll/">ck_epoch_poll</a>(3), <a href="/docs/linux/man/3-ck_epoch_synchronize/">ck_epoch_synchronize</a>(3), <a href="/docs/linux/man/3-ck_epoch_reclaim/">ck_epoch_reclaim</a>(3), <a href="/docs/linux/man/3-ck_epoch_barrier/">ck_epoch_barrier</a>(3), <a href="/docs/linux/man/3-ck_epoch_call/">ck_epoch_call</a>(3), <a href="/docs/linux/man/3-ck_epoch_begin/">ck_epoch_begin</a>(3), <a href="/docs/linux/man/3-ck_epoch_end/">ck_epoch_end</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
