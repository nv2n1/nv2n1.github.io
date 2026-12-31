---

title: "ck_ht_entry_empty(3)"
name: "ck_ht_entry_empty"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ht_entry_empty/"
description: "ck_ht_entry_empty – determine whether entry contains a key-value pair"
---

<p><code>ck_ht_entry_empty</code> – determine whether entry contains a key-value pair</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ht.h&gt;
bool
ck_ht_entry_empty(ck_ht_entry_t *entry);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ht_entry_empty</code>() function will return <code>false</code> if <var>entry</var> points to a valid key-value pair. If <var>entry</var> does not point to a valid key-value pair it returns <code>true.</code> It is expected that the object pointed to by <var>entry</var> was initialized by a preceding call to the ck_ht_entry_set family of functions, the <a href="/docs/linux/man/3-ck_ht_get_spmc/">ck_ht_get_spmc</a>(3) function or the <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3) function.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>entry</var> has not been initialized.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ht_stat/">ck_ht_stat</a>(3), <a href="/docs/linux/man/3-ck_ht_init/">ck_ht_init</a>(3), <a href="/docs/linux/man/3-ck_ht_destroy/">ck_ht_destroy</a>(3), <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3), <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_put_spmc/">ck_ht_put_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_gc/">ck_ht_gc</a>(3), <a href="/docs/linux/man/3-ck_ht_get_spmc/">ck_ht_get_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_grow_spmc/">ck_ht_grow_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_remove_spmc/">ck_ht_remove_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_count/">ck_ht_count</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_spmc/">ck_ht_reset_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_size_spmc/">ck_ht_reset_size_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set/">ck_ht_entry_key_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set_direct/">ck_ht_entry_key_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key/">ck_ht_entry_key</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_length/">ck_ht_entry_key_length</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value/">ck_ht_entry_value</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_direct/">ck_ht_entry_key_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value_direct/">ck_ht_entry_value_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_iterator_init/">ck_ht_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_ht_next/">ck_ht_next</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
