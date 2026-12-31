---

title: "ck_epoch_call(3)"
name: "ck_epoch_call"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_epoch_call/"
description: "ck_epoch_call – defer function execution until a grace period"
---

<p><code>ck_epoch_call</code> – defer function execution until a grace period</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_epoch.h&gt; typedef struct ck_epoch_entry ck_epoch_entry_t;
typedef void ck_epoch_cb_t(ck_epoch_entry_t *);
void
ck_epoch_call(ck_epoch_record_t *record, ck_epoch_entry_t *entry, ck_epoch_cb_t *function);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_epoch_call</code>(<var>3</var>) function will defer the execution of the function pointed to by <var>function</var> until a grace-period has been detected in <var>epoch</var>. The function will be provided the pointer specified by <var>entry</var>. The function will execute at some time in the future via calls to <code>ck_epoch_reclaim</code>(<var>3</var>), <code>ck_epoch_barrier</code>(<var>3</var>) or <code>ck_epoch_poll</code>(<var>3</var>).</p> <h2>EXAMPLE</h2> <pre>#include &lt;ck_epoch.h&gt;
#include &lt;ck_stack.h&gt;
#include &lt;stdlib.h&gt;

/*
 * epoch was previously initialized with ck_epoch_init.
 */
ck_epoch_t *epoch;

struct object {
	int value;
	ck_epoch_entry_t epoch_entry;
};
static struct object *global;

CK_EPOCH_CONTAINER(struct object, epoch_entry, object_container)

void
destroy_object(ck_epoch_entry_t *e)
{
	struct object *o = object_container(e);

	free(o);
	return;
}

void
function(void)
{
	ck_epoch_record_t *record;
	struct object *n;

	record = malloc(sizeof *record);
	ck_epoch_register(&amp;epoch, record, NULL);

	n = malloc(sizeof *n);
	if (n == NULL)
		return;

	n-&gt;value = 1;

	/*
	 * We are using an epoch section here because there are multiple
	 * writers. It is also an option to use other forms of blocking
	 * write-side synchronization such as mutexes.
	 */
	ck_epoch_begin(record);
	n = ck_pr_fas_ptr(&amp;global, n);
	ck_epoch_end(record);

	/* Defer destruction of previous object. */
	ck_epoch_call(record, &amp;n-&gt;epoch_entry, destroy_object);

	/* Poll epoch sub-system in non-blocking manner. */
	ck_epoch_poll(record);
	return;
}</pre> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>ERRORS</h2>
<p>The object pointed to by <var>record</var> must have been previously registered via <code>ck_epoch_register</code>(<var>3</var>).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_epoch_init/">ck_epoch_init</a>(3), <a href="/docs/linux/man/3-ck_epoch_register/">ck_epoch_register</a>(3), <a href="/docs/linux/man/3-ck_epoch_unregister/">ck_epoch_unregister</a>(3), <a href="/docs/linux/man/3-ck_epoch_recycle/">ck_epoch_recycle</a>(3), <a href="/docs/linux/man/3-ck_epoch_poll/">ck_epoch_poll</a>(3), <a href="/docs/linux/man/3-ck_epoch_synchronize/">ck_epoch_synchronize</a>(3), <a href="/docs/linux/man/3-ck_epoch_reclaim/">ck_epoch_reclaim</a>(3), <a href="/docs/linux/man/3-ck_epoch_barrier/">ck_epoch_barrier</a>(3), <a href="/docs/linux/man/3-ck_epoch_begin/">ck_epoch_begin</a>(3), <a href="/docs/linux/man/3-ck_epoch_end/">ck_epoch_end</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
