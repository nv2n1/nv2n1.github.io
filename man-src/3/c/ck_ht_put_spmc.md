---

title: "ck_ht_put_spmc(3)"
name: "ck_ht_put_spmc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ht_put_spmc/"
description: "ck_ht_put_spmc – store unique key-value pair into hash table"
---

<p><code>ck_ht_put_spmc</code> – store unique key-value pair into hash table</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ht.h&gt;
bool
ck_ht_put_spmc(ck_ht_t *ht, ck_ht_hash_t h, ck_ht_entry_t *entry);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ht_put_spmc</code>() function will store the key-value pair specified in the <var>entry</var> argument in the hash table pointed to by the <var>ht</var> argument. The key specified in <var>entry</var> is expected to have the hash value specified by the <var>h</var> argument.</p>
<p>If <var>ht</var> was created with CK_HT_MODE_BYTESTRING then <var>entry</var> must have been initialized with the <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3) function. If <var>ht</var> was created with CK_HT_MODE_DIRECT then <var>entry</var> must have been initialized with the <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3) function.</p>
<p>It is expected that <var>h</var> was initialized with <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3) if <var>ht</var> was created with CK_HT_MODE_BYTESTRING. If <var>ht</var> was initialized with CK_HT_MODE_DIRECT then it is expected that <var>h</var> was initialized with the <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3) function.</p>
<p>If the call to <code>ck_ht_put_spmc</code>() was successful then the key-value pair in <var>entry</var> was successfully stored in the hash table pointed to by <var>ht</var> and will fail if the key specified in <var>entry</var> already exists with-in the hash table. Replacement semantics are provided by the <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3) function.</p>
<p>This function is safe to call in the presence of concurrent <a href="/docs/linux/man/3-ck_ht_get_spmc/">ck_ht_get_spmc</a>(3) operations.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion <code>ck_ht_put_spmc</code>() returns <code>true</code> and otherwise returns <code>false</code> on failure.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>entry</var> or <var>ht</var> are uninitialized. The function will return <code>false</code> if the hash table required to be grown but failed while attempting to grow or if the key specified in <var>entry</var> was already present in the hash table.</p>
<dl>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ht_stat/">ck_ht_stat</a>(3), <a href="/docs/linux/man/3-ck_ht_init/">ck_ht_init</a>(3), <a href="/docs/linux/man/3-ck_ht_destroy/">ck_ht_destroy</a>(3), <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3), <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_gc/">ck_ht_gc</a>(3), <a href="/docs/linux/man/3-ck_ht_get_spmc/">ck_ht_get_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_grow_spmc/">ck_ht_grow_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_remove_spmc/">ck_ht_remove_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_spmc/">ck_ht_reset_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_size_spmc/">ck_ht_reset_size_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_count/">ck_ht_count</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_empty/">ck_ht_entry_empty</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set/">ck_ht_entry_key_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set_direct/">ck_ht_entry_key_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key/">ck_ht_entry_key</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_length/">ck_ht_entry_key_length</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value/">ck_ht_entry_value</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_direct/">ck_ht_entry_key_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value_direct/">ck_ht_entry_value_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_iterator_init/">ck_ht_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_ht_next/">ck_ht_next</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
