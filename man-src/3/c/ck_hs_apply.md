---

title: "ck_hs_apply(3)"
name: "ck_hs_apply"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_hs_apply/"
description: "ck_hs_apply – apply a function to hash set value"
---

<p><code>ck_hs_apply</code> – apply a function to hash set value</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_hs.h&gt;
void *
ck_hs_apply_fn_t(void *key, void *closure);
bool
ck_hs_apply(ck_hs_t *hs, unsigned long hash, const void *key, ck_hs_apply_fn_t *function, void *argument);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_hs_apply</code>(<var>3</var>) function will lookup the hash set slot associated with <var>key</var> and pass it to function pointed to by <var>function</var> for further action. This callback may remove or replace the value by respectively returning NULL or a pointer to another object with an identical key. The first argument passed to <var>function</var> is a pointer to the object found in the hash set and the second argument is the <var>argument</var> pointer passed to <code>ck_hs_apply</code>(<var>3</var>). If the pointer returned by <var>function</var> is equivalent to the first argument then no modification is made to the hash set.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>ck_hs_apply</code>(<var>3</var>) returns true and otherwise returns false on failure.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_hs_init/">ck_hs_init</a>(3), <a href="/docs/linux/man/3-ck_hs_move/">ck_hs_move</a>(3), <a href="/docs/linux/man/3-ck_hs_destroy/">ck_hs_destroy</a>(3), <a href="/docs/linux/man/3-ck_hs_fas/">ck_hs_fas</a>(3), <a href="/docs/linux/man/3-ck_hs_hash/">CK_HS_HASH</a>(3), <a href="/docs/linux/man/3-ck_hs_iterator_init/">ck_hs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_hs_next/">ck_hs_next</a>(3), <a href="/docs/linux/man/3-ck_hs_get/">ck_hs_get</a>(3), <a href="/docs/linux/man/3-ck_hs_put/">ck_hs_put</a>(3), <a href="/docs/linux/man/3-ck_hs_put_unique/">ck_hs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_hs_remove/">ck_hs_remove</a>(3), <a href="/docs/linux/man/3-ck_hs_grow/">ck_hs_grow</a>(3), <a href="/docs/linux/man/3-ck_hs_rebuild/">ck_hs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_hs_gc/">ck_hs_gc</a>(3), <a href="/docs/linux/man/3-ck_hs_count/">ck_hs_count</a>(3), <a href="/docs/linux/man/3-ck_hs_reset/">ck_hs_reset</a>(3), <a href="/docs/linux/man/3-ck_hs_reset_size/">ck_hs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_hs_stat/">ck_hs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
