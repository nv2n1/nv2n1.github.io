---

title: "ck_epoch_register(3)"
name: "ck_epoch_register"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_epoch_register/"
description: "ck_epoch_register – register a thread for epoch reclamation"
---

<p><code>ck_epoch_register</code> – register a thread for epoch reclamation</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_epoch.h&gt;
void
ck_epoch_register(ck_epoch_t *epoch, ck_epoch_record_t *record, void *cl);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_epoch_register</code>(<var>3</var>) function associates a record object specified by the <var>record</var> pointer with the epoch object pointed to by <var>epoch</var>. Any thread or processor that will require safe memory reclamation guarantees must register a unique record object. After registration, the object pointed to by the <var>record</var> argument will have lifetime managed by the underlying epoch sub-system. The record object must not be destroyed after it is associated with a <code>ck_epoch_register</code>(<var>3</var>) call. An optional context pointer <var>cl</var> may be passed that is retrievable with the <code>ck_epoch_record_ct</code>(<var>3</var>) function.</p> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_epoch_init/">ck_epoch_init</a>(3), <a href="/docs/linux/man/3-ck_epoch_unregister/">ck_epoch_unregister</a>(3), <a href="/docs/linux/man/3-ck_epoch_recycle/">ck_epoch_recycle</a>(3), <a href="/docs/linux/man/3-ck_epoch_poll/">ck_epoch_poll</a>(3), <a href="/docs/linux/man/3-ck_epoch_synchronize/">ck_epoch_synchronize</a>(3), <a href="/docs/linux/man/3-ck_epoch_reclaim/">ck_epoch_reclaim</a>(3), <a href="/docs/linux/man/3-ck_epoch_barrier/">ck_epoch_barrier</a>(3), <a href="/docs/linux/man/3-ck_epoch_call/">ck_epoch_call</a>(3), <a href="/docs/linux/man/3-ck_epoch_begin/">ck_epoch_begin</a>(3), <a href="/docs/linux/man/3-ck_epoch_end/">ck_epoch_end</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
