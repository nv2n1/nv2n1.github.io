---

title: "ck_rhs_apply(3)"
name: "ck_rhs_apply"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_apply/"
description: "ck_rhs_apply – apply a function to hash set value"
---

<p><code>ck_rhs_apply</code> – apply a function to hash set value</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
void *
ck_rhs_apply_fn_t(void *key, void *closure);
bool
ck_rhs_apply(ck_rhs_t *hs, unsigned long hash, const void *key, ck_rhs_apply_fn_t *function, void *argument);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_apply</code>(<var>3</var>) function will lookup the hash set slot associated with <var>key</var> and pass it to function pointed to by <var>function</var> for further action. This callback may remove or replace the value by respectively returning NULL or a pointer to another object with an identical key. The first argument passed to <var>function</var> is a pointer to the object found in the hash set and the second argument is the <var>argument</var> pointer passed to <code>ck_rhs_apply</code>(<var>3</var>). If the pointer returned by <var>function</var> is equivalent to the first argument then no modification is made to the hash set.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>ck_rhs_apply</code>(<var>3</var>) returns true and otherwise returns false on failure.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
