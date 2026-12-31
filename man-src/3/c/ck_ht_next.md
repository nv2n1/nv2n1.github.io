---

title: "ck_ht_next(3)"
name: "ck_ht_next"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ht_next/"
description: "ck_ht_next – iterate to next entry in hash table"
---

<p><code>ck_ht_next</code> – iterate to next entry in hash table</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ht.h&gt;
bool
ck_ht_next(ck_ht_t *ht, ck_ht_iterator_t *iterator, ck_ht_entry_t **entry);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ht_next</code>() function will increment the iterator object pointed to by <var>iterator</var> to point to the next non-empty hash table entry. If <code>ck_ht_next</code>() returns <code>true</code> then the pointer pointed to by <var>entry</var> is initialized to the current hash table entry pointed to by the <var>iterator</var> object.</p>
<p>It is expected that <var>iterator</var> has been initialized using the <a href="/docs/linux/man/3-ck_ht_iterator_init/">ck_ht_iterator_init</a>(3) function or statically initialized using <code>CK_HT_ITERATOR_INITIALIZER.</code></p> <h2>RETURN VALUES</h2>
<p>If <code>ck_ht_next</code>() returns <code>true</code> then the object pointed to by <var>entry</var> points to a valid hash table entry. If <code>ck_ht_next</code>() returns <code>false</code> then value of the object pointed to by <var>entry</var> is undefined.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>iterator</var> or <var>ht</var> are uninitialized.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ht_stat/">ck_ht_stat</a>(3), <a href="/docs/linux/man/3-ck_ht_init/">ck_ht_init</a>(3), <a href="/docs/linux/man/3-ck_ht_destroy/">ck_ht_destroy</a>(3), <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3), <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_put_spmc/">ck_ht_put_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_gc/">ck_ht_gc</a>(3), <a href="/docs/linux/man/3-ck_ht_get_spmc/">ck_ht_get_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_grow_spmc/">ck_ht_grow_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_remove_spmc/">ck_ht_remove_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_count/">ck_ht_count</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_spmc/">ck_ht_reset_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_size_spmc/">ck_ht_reset_size_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_empty/">ck_ht_entry_empty</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set/">ck_ht_entry_key_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set_direct/">ck_ht_entry_key_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_length/">ck_ht_entry_key_length</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key/">ck_ht_entry_key</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_direct/">ck_ht_entry_key_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value/">ck_ht_entry_value</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value_direct/">ck_ht_entry_value_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_iterator_init/">ck_ht_iterator_init</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
