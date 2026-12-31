---

title: "ck_epoch_barrier(3)"
name: "ck_epoch_barrier"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_epoch_barrier/"
description: "ck_epoch_barrier – block until a grace period and all callbacks have been dispatched"
---

<p><code>ck_epoch_barrier</code> – block until a grace period and all callbacks have been dispatched</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_epoch.h&gt;
void
ck_epoch_barrier(ck_epoch_record_t *record);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_epoch_barrier</code>(<var>3</var>) function will block the caller until a grace period has been detected, according to the semantics of epoch reclamation. Any objects requiring safe memory reclamation which are logically deleted are safe for physical deletion following a call to <code>ck_epoch_barrier</code>(<var>3</var>). This function will also dispatch all callbacks associated with <var>epoch</var> that were previously scheduled via <code>ck_epoch_call</code>(<var>3</var>).</p> <h2>EXAMPLE</h2> <pre>#include &lt;ck_epoch.h&gt;
#include &lt;ck_stack.h&gt;
#include &lt;stdlib.h&gt;

/*
 * epoch was previously initialized with ck_epoch_init.
 * stack was previously initialized with ck_stack_init.
 */
ck_epoch_t *epoch;
ck_stack_t *stack;

void
function(void)
{
	ck_epoch_record_t *record;
	ck_stack_entry_t *s;

	record = malloc(sizeof *record);
	ck_epoch_register(&amp;epoch, record, NULL);

	/*
	 * We are using an epoch section here to guarantee no
	 * nodes in the stack are deleted while we are dereferencing
	 * them. This is needed here because there are multiple writers.
	 * If there was only one thread popping from the this stack,
	 * then there is no need to ck_epoch_begin/ck_epoch_end.
	 */
	ck_epoch_begin(record);

	/* Logically delete an object. */
	s = ck_stack_pop_upmc(stack);

	ck_epoch_end(record);

	/*
	 * Wait until no threads could possibly have a reference to the
	 * object we just popped (assume all threads are simply executing
	 * ck_stack_pop_upmc).
	 */
	ck_epoch_barrier(record);

	/* It is now safe to physically delete the object. */
	free(s);
	return;
}</pre> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if the object pointed to by <var>epoch</var> is not a valid epoch object. The object pointed to by <var>record</var> must have been previously registered via <code>ck_epoch_register</code>(<var>3</var>).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_epoch_init/">ck_epoch_init</a>(3), <a href="/docs/linux/man/3-ck_epoch_register/">ck_epoch_register</a>(3), <a href="/docs/linux/man/3-ck_epoch_unregister/">ck_epoch_unregister</a>(3), <a href="/docs/linux/man/3-ck_epoch_recycle/">ck_epoch_recycle</a>(3), <a href="/docs/linux/man/3-ck_epoch_poll/">ck_epoch_poll</a>(3), <a href="/docs/linux/man/3-ck_epoch_synchronize/">ck_epoch_synchronize</a>(3), <a href="/docs/linux/man/3-ck_epoch_reclaim/">ck_epoch_reclaim</a>(3), <a href="/docs/linux/man/3-ck_epoch_call/">ck_epoch_call</a>(3), <a href="/docs/linux/man/3-ck_epoch_begin/">ck_epoch_begin</a>(3), <a href="/docs/linux/man/3-ck_epoch_end/">ck_epoch_end</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
