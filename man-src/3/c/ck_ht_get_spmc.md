---

title: "ck_ht_get_spmc(3)"
name: "ck_ht_get_spmc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ht_get_spmc/"
description: "ck_ht_get_spmc – load a key-value pair from a hash table"
---

<p><code>ck_ht_get_spmc</code> – load a key-value pair from a hash table</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ht.h&gt;
bool
ck_ht_get_spmc(ck_ht_t *ht, ck_ht_hash_t h, ck_ht_entry_t *entry);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ht_get_spmc</code>() function will return the value associated with the key specified in the <var>entry</var> argument in the hash table pointed to by the <var>ht</var> argument. The key specified in <var>entry</var> is expected to have the hash value specified by the <var>h</var> argument.</p>
<p>If <var>ht</var> was created with CK_HT_MODE_BYTESTRING then <var>entry</var> must have been initialized with the ck_ht_entry_set_key(3) or <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3) functions. If <var>ht</var> was created with CK_HT_MODE_DIRECT then <var>entry</var> must have been initialized with the <a href="/docs/linux/man/3-ck_ht_entry_key_set_direct/">ck_ht_entry_key_set_direct</a>(3) or <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3) functions.</p>
<p>It is expected that <var>h</var> was initialized with <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3) if <var>ht</var> was created with CK_HT_MODE_BYTESTRING. If <var>ht</var> was initialized with CK_HT_MODE_DIRECT then it is expected that <var>h</var> was initialized with the <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3) function.</p>
<p>If the call to <code>ck_ht_get_spmc</code>() was successful then the key-value pair in <var>entry</var> was successfully found in the hash table pointed to by <var>h</var> and will fail if the key specified in <var>entry</var> does not exist in the hash table. If successful <var>entry</var> will contain the key-value pair found in the hash table pointed to by the <var>ht</var> argument.</p>
<p>If <var>ht</var> was initialized with CK_HT_MODE_BYTESTRING then the key/value pair in <var>entry</var> may be extracted using the <a href="/docs/linux/man/3-ck_ht_entry_key/">ck_ht_entry_key</a>(3) and <a href="/docs/linux/man/3-ck_ht_entry_value/">ck_ht_entry_value</a>(3) functions. The length of the key may be extracted using the <a href="/docs/linux/man/3-ck_ht_entry_key_length/">ck_ht_entry_key_length</a>(3) function.</p>
<p>If <var>ht</var> was initialized with CK_HT_MODE_DIRECT then the key/value pair in <var>entry</var> may be extracted using the <a href="/docs/linux/man/3-ck_ht_entry_key_direct/">ck_ht_entry_key_direct</a>(3) and <a href="/docs/linux/man/3-ck_ht_entry_value_direct/">ck_ht_entry_value_direct</a>(3) functions.</p>
<p>This function is safe to call in the presence of a concurrent writer.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion <code>ck_ht_get_spmc</code>() returns <code>true.</code> If successful, <var>entry</var> will contain the key/value pair as found in the hash table. Otherwise the function returns <code>false</code> on failure.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>entry</var> or <var>ht</var> are uninitialized. The function will return <code>false</code> if the key as specified in <var>entry</var> was not found in the hash table.</p>
<dl>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ht_stat/">ck_ht_stat</a>(3), <a href="/docs/linux/man/3-ck_ht_init/">ck_ht_init</a>(3), <a href="/docs/linux/man/3-ck_ht_destroy/">ck_ht_destroy</a>(3), <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3), <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_put_spmc/">ck_ht_put_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_gc/">ck_ht_gc</a>(3), <a href="/docs/linux/man/3-ck_ht_grow_spmc/">ck_ht_grow_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_remove_spmc/">ck_ht_remove_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_spmc/">ck_ht_reset_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_size_spmc/">ck_ht_reset_size_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_count/">ck_ht_count</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_empty/">ck_ht_entry_empty</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set/">ck_ht_entry_key_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set_direct/">ck_ht_entry_key_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key/">ck_ht_entry_key</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_length/">ck_ht_entry_key_length</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value/">ck_ht_entry_value</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_direct/">ck_ht_entry_key_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value_direct/">ck_ht_entry_value_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_iterator_init/">ck_ht_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_ht_next/">ck_ht_next</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
