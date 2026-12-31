---

title: "ck_epoch_recycle(3)"
name: "ck_epoch_recycle"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_epoch_recycle/"
description: "ck_epoch_recycle – return an epoch record that may be used by caller"
---

<p><code>ck_epoch_recycle</code> – return an epoch record that may be used by caller</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_epoch.h&gt;
ck_epoch_record_t *
ck_epoch_recycle(ck_epoch_t *epoch);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_epoch_recycle</code>(<var>3</var>) function attempts to return an unused epoch record object for use by the caller. These epoch records were associated with previous calls to the <code>ck_epoch_unregister</code>(<var>3</var>) function.</p> <h2>EXAMPLE</h2> <pre>#include &lt;ck_epoch.h&gt;
#include &lt;stdlib.h&gt;

/*
 * epoch was previously initialized with ck_epoch_init.
 */
ck_epoch_t *epoch;

void
function(void)
{
	ck_epoch_record_t *record;

	record = ck_epoch_recycle(&amp;epoch);
	if (record == NULL) {
		record = malloc(sizeof *record);
		if (record == NULL)
			return;

		ck_epoch_register(&amp;epoch, record, NULL);
	}

	/*
	 * After we are done, we will unregister the record so it
	 * can be used by other new participants in the epoch system
	 * provided by the object pointed to by &quot;epoch&quot;.
	 */
	ck_epoch_unregister(&amp;epoch, record);
	return;
}</pre> <h2>RETURN VALUES</h2>
<p>This function returns a pointer to a <code>ck_epoch_record_t</code> object. If no unused record was found to be associated with the object pointed to by <var>epoch</var>, then the function will return NULL.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if the object pointed to by <var>epoch</var> is not a valid epoch object.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_epoch_init/">ck_epoch_init</a>(3), <a href="/docs/linux/man/3-ck_epoch_register/">ck_epoch_register</a>(3), <a href="/docs/linux/man/3-ck_epoch_unregister/">ck_epoch_unregister</a>(3), <a href="/docs/linux/man/3-ck_epoch_poll/">ck_epoch_poll</a>(3), <a href="/docs/linux/man/3-ck_epoch_synchronize/">ck_epoch_synchronize</a>(3), <a href="/docs/linux/man/3-ck_epoch_reclaim/">ck_epoch_reclaim</a>(3), <a href="/docs/linux/man/3-ck_epoch_barrier/">ck_epoch_barrier</a>(3), <a href="/docs/linux/man/3-ck_epoch_call/">ck_epoch_call</a>(3), <a href="/docs/linux/man/3-ck_epoch_begin/">ck_epoch_begin</a>(3), <a href="/docs/linux/man/3-ck_epoch_end/">ck_epoch_end</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
