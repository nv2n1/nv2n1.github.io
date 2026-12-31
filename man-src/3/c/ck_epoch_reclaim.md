---

title: "ck_epoch_reclaim(3)"
name: "ck_epoch_reclaim"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_epoch_reclaim/"
description: "ck_epoch_reclaim – immediately execute all deferred callbacks"
---

<p><code>ck_epoch_reclaim</code> – immediately execute all deferred callbacks</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_epoch.h&gt;
void
ck_epoch_reclaim(ck_epoch_record_t *record);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_epoch_reclaim</code>(<var>3</var>) function will unconditionally execute all callbacks that have been deferred with <code>ck_epoch_call</code>(<var>3</var>).</p> <h2>EXAMPLE</h2> <pre>#include &lt;ck_epoch.h&gt;
#include &lt;ck_stack.h&gt;
#include &lt;stdlib.h&gt;

/*
 * epoch was previously initialized with ck_epoch_init.
 */
ck_epoch_t *epoch;

void
function(void)
{
	ck_epoch_record_t *record;

	logically_delete(object);
	ck_epoch_call(epoch, record, &amp;object-&gt;epoch_entry, destructor);

	/*
	 * Wait until no threads could possibly have a reference to the
	 * object we just deleted.
	 */
	ck_epoch_synchronize(epoch, record);

	/*
	 * Execute all deferred callbacks.
	 */
	ck_epoch_reclaim(record);

	return;
}</pre> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_epoch_init/">ck_epoch_init</a>(3), <a href="/docs/linux/man/3-ck_epoch_register/">ck_epoch_register</a>(3), <a href="/docs/linux/man/3-ck_epoch_unregister/">ck_epoch_unregister</a>(3), <a href="/docs/linux/man/3-ck_epoch_recycle/">ck_epoch_recycle</a>(3), <a href="/docs/linux/man/3-ck_epoch_poll/">ck_epoch_poll</a>(3), <a href="/docs/linux/man/3-ck_epoch_reclaim/">ck_epoch_reclaim</a>(3), <a href="/docs/linux/man/3-ck_epoch_barrier/">ck_epoch_barrier</a>(3), <a href="/docs/linux/man/3-ck_epoch_call/">ck_epoch_call</a>(3), <a href="/docs/linux/man/3-ck_epoch_begin/">ck_epoch_begin</a>(3), <a href="/docs/linux/man/3-ck_epoch_end/">ck_epoch_end</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
