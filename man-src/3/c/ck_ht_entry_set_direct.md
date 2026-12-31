---

title: "ck_ht_entry_set_direct(3)"
name: "ck_ht_entry_set_direct"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ht_entry_set_direct/"
description: "ck_ht_entry_set_direct – initialize a key-value pair"
---

<p><code>ck_ht_entry_set_direct</code> – initialize a key-value pair</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ht.h&gt;
void
ck_ht_entry_set_direct(ck_ht_entry_t *entry, ck_ht_hash_t h, uintptr_t key, uintptr_t value);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ht_entry_set</code>() function will initialize the object pointed to by <var>entry</var> with the hash value specified by the <var>h</var> argument, the key value specified in the <var>key</var> argument and the value specified by the <var>value</var> argument.</p>
<p>This function is typically used to initialize an entry for <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3) and <a href="/docs/linux/man/3-ck_ht_put_spmc/">ck_ht_put_spmc</a>(3) operations. It is expected that the entry will be associated with a hash table initialized with <code>CK_HT_MODE_DIRECT</code> (see <a href="/docs/linux/man/3-ck_ht_init/">ck_ht_init</a>(3) for more information).</p> <h2>RETURN VALUES</h2>
<p><code>ck_ht_entry_set_direct</code>() has no return value.</p> <h2>ERRORS</h2>
<p>This function will never fail.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ht_stat/">ck_ht_stat</a>(3), <a href="/docs/linux/man/3-ck_ht_init/">ck_ht_init</a>(3), <a href="/docs/linux/man/3-ck_ht_destroy/">ck_ht_destroy</a>(3), <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3), <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_put_spmc/">ck_ht_put_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_gc/">ck_ht_gc</a>(3), <a href="/docs/linux/man/3-ck_ht_get_spmc/">ck_ht_get_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_grow_spmc/">ck_ht_grow_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_remove_spmc/">ck_ht_remove_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_count/">ck_ht_count</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_spmc/">ck_ht_reset_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_size_spmc/">ck_ht_reset_size_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_empty/">ck_ht_entry_empty</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key/">ck_ht_entry_key</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_length/">ck_ht_entry_key_length</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value/">ck_ht_entry_value</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set/">ck_ht_entry_key_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set_direct/">ck_ht_entry_key_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_direct/">ck_ht_entry_key_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value_direct/">ck_ht_entry_value_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_iterator_init/">ck_ht_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_ht_next/">ck_ht_next</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
