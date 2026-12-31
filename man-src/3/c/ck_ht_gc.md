---

title: "ck_ht_gc(3)"
name: "ck_ht_gc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ht_gc/"
description: "ck_ht_gc – perform maintenance on a hash table"
---

<p><code>ck_ht_gc</code> – perform maintenance on a hash table</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ht.h&gt;
bool
ck_ht_gc(ck_ht_t *ht, unsigned long cycles, unsigned long seed);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ht_gc</code>() function will perform various maintenance routines on the hash table pointed to by <var>ht</var>, including defragmentation of probe sequences with respect to tombstones and in the case that the delete workload hint has been passed, recalculation of probe sequence bounds. The <var>cycles</var> argument is used to indicate how many hash table entries should be subject to attempted maintenance. If <var>cycles</var> is 0, then maintenance is performed on the complete hash table. The <var>seed</var> argument determines the start location of the maintenance process. If <var>cycles</var> is non-zero, it is recommended that <var>seed</var> is some random value. If the delete hint has been passed, the function will require an additional 12% of memory (with respect to existing memory usage of the set), until operation completion.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>ck_ht_gc</code>(<var>3</var>) returns true and otherwise returns false on failure due to memory allocation failure.</p> <h2>ERRORS</h2>
<p>This function will only return false if there are internal memory allocation failures.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ht_count/">ck_ht_count</a>(3), <a href="/docs/linux/man/3-ck_ht_stat/">ck_ht_stat</a>(3), <a href="/docs/linux/man/3-ck_ht_init/">ck_ht_init</a>(3), <a href="/docs/linux/man/3-ck_ht_destroy/">ck_ht_destroy</a>(3), <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3), <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_put_spmc/">ck_ht_put_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_get_spmc/">ck_ht_get_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_grow_spmc/">ck_ht_grow_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_remove_spmc/">ck_ht_remove_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_size_spmc/">ck_ht_reset_size_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_spmc/">ck_ht_reset_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_empty/">ck_ht_entry_empty</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set/">ck_ht_entry_key_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set_direct/">ck_ht_entry_key_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key/">ck_ht_entry_key</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_length/">ck_ht_entry_key_length</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value/">ck_ht_entry_value</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_direct/">ck_ht_entry_key_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value_direct/">ck_ht_entry_value_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_iterator_init/">ck_ht_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_ht_next/">ck_ht_next</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
