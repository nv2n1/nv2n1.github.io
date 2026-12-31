---

title: "ck_ht_remove_spmc(3)"
name: "ck_ht_remove_spmc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ht_remove_spmc/"
description: "ck_ht_remove_spmc – resize a hash table if necessary"
---

<p><code>ck_ht_remove_spmc</code> – resize a hash table if necessary</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ht.h&gt;
bool
ck_ht_remove_spmc(ck_ht_t *ht, ck_ht_hash_t h, ck_ht_entry_t *entry);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ht_remove_spmc</code>() function will remove the key-value pair associated with the key specified by the <var>entry</var> argument.</p>
<p>If <var>ht</var> was created with CK_HT_MODE_BYTESTRING then <var>entry</var> must have been initialized with the ck_ht_entry_set_key(3) or <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3) functions. If <var>ht</var> was created with CK_HT_MODE_DIRECT then <var>entry</var> must have been initialized with the <a href="/docs/linux/man/3-ck_ht_entry_key_set_direct/">ck_ht_entry_key_set_direct</a>(3) or <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3) functions.</p>
<p>It is expected that <var>h</var> was initialized with <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3) if <var>ht</var> was created with CK_HT_MODE_BYTESTRING. If <var>ht</var> was initialized with CK_HT_MODE_DIRECT then it is expected that <var>h</var> was initialized with the <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3) function.</p> <h2>RETURN VALUES</h2>
<p>If successful, <var>entry</var> will contain the key-value pair that was found in the hash table and <code>ck_ht_remove_spmc</code>() will return <code>true.</code> If the entry could not be found then <code>ck_ht_remove_spmc</code>() will return <code>false.</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ht_stat/">ck_ht_stat</a>(3), <a href="/docs/linux/man/3-ck_ht_init/">ck_ht_init</a>(3), <a href="/docs/linux/man/3-ck_ht_destroy/">ck_ht_destroy</a>(3), <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3), <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_put_spmc/">ck_ht_put_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_gc/">ck_ht_gc</a>(3), <a href="/docs/linux/man/3-ck_ht_get_spmc/">ck_ht_get_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_grow_spmc/">ck_ht_grow_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_spmc/">ck_ht_reset_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_size_spmc/">ck_ht_reset_size_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_count/">ck_ht_count</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_empty/">ck_ht_entry_empty</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set/">ck_ht_entry_key_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set_direct/">ck_ht_entry_key_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key/">ck_ht_entry_key</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_length/">ck_ht_entry_key_length</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value/">ck_ht_entry_value</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_direct/">ck_ht_entry_key_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value_direct/">ck_ht_entry_value_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_iterator_init/">ck_ht_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_ht_next/">ck_ht_next</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
