---

title: "ck_epoch_end(3)"
name: "ck_epoch_end"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_epoch_end/"
description: "ck_epoch_end – end epoch-protected segment of execution"
---

<p><code>ck_epoch_end</code> – end epoch-protected segment of execution</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_epoch.h&gt;
void
ck_epoch_end(ck_epoch_record_t *record, ck_epoch_section_t *section);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_epoch_end</code>(<var>3</var>) function will mark the end of an epoch-protected code section. <var>section</var> must point to a section object initialized previously with <code>ck_epoch_begin</code>(<var>3</var>).</p> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>ERRORS</h2>
<p>The object pointed to by <var>record</var> must have been previously registered via <code>ck_epoch_register</code>(<var>3</var>).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_epoch_init/">ck_epoch_init</a>(3), <a href="/docs/linux/man/3-ck_epoch_register/">ck_epoch_register</a>(3), <a href="/docs/linux/man/3-ck_epoch_unregister/">ck_epoch_unregister</a>(3), <a href="/docs/linux/man/3-ck_epoch_recycle/">ck_epoch_recycle</a>(3), <a href="/docs/linux/man/3-ck_epoch_poll/">ck_epoch_poll</a>(3), <a href="/docs/linux/man/3-ck_epoch_synchronize/">ck_epoch_synchronize</a>(3), <a href="/docs/linux/man/3-ck_epoch_reclaim/">ck_epoch_reclaim</a>(3), <a href="/docs/linux/man/3-ck_epoch_barrier/">ck_epoch_barrier</a>(3), <a href="/docs/linux/man/3-ck_epoch_call/">ck_epoch_call</a>(3), <a href="/docs/linux/man/3-ck_epoch_begin/">ck_epoch_begin</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
