---

title: "ck_ht_init(3)"
name: "ck_ht_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ht_init/"
description: "ck_ht_init – initialize a hash table"
---

<p><code>ck_ht_init</code> – initialize a hash table</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ht.h&gt;
typedef void
ck_ht_hash_cb_t(ck_ht_hash_t *h, const void *key, size_t key_length, uint64_t seed);
bool
ck_ht_init(ck_ht_t *ht, enum ck_ht_mode mode, ck_ht_hash_cb_t *hash_function, struct ck_malloc *allocator, uint64_t capacity, uint64_t seed);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ht_init</code>() function initializes the hash table pointed to by the <var>ht</var> pointer.</p>
<p>The argument <var>mode</var> specifies the type of key-value pairs to be stored in the hash table. The value of <var>mode</var> may be one of:</p>
<dl> 
<dt>CK_HT_MODE_BYTESTRING</dt> 
<dd>The hash table is meant to store key-value pointers where key is a region of memory that is up to 65536 bytes long. This pointer will be dereferenced during hash table operations for key comparison. Entries of this hash table are expected to be interacted with using the <a href="/docs/linux/man/3-ck_ht_entry_empty/">ck_ht_entry_empty</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key/">ck_ht_entry_key</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_length/">ck_ht_entry_key_length</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value/">ck_ht_entry_value</a>(3), and <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3) functions. Attempting a hash table operation with a key of value NULL or (void *)UINTPTR_MAX will result in undefined behavior.</dd> 
<dt>CK_HT_MODE_DIRECT</dt> 
<dd>The hash table is meant to store key-value pointers where the key is of fixed width field compatible with the <var>uintptr_t</var> type. The key will be directly compared with other keys for equality. Entries of this hash table are expected to be interacted with using the <a href="/docs/linux/man/3-ck_ht_entry_empty/">ck_ht_entry_empty</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_direct/">ck_ht_entry_key_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value_direct/">ck_ht_entry_value_direct</a>(3) and <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3) functions. Attempting a hash table operation with a key of value of 0 or UINTPTR_MAX will result in undefined behavior.</dd>
</dl>
<p>In addition to this, the user may bitwise OR the mode flag with CK_HT_WORKLOAD_DELETE to indicate that the hash table will have to handle a delete heavy workload, in which case stronger bounds on latency can be provided at the cost of approximately 13% higher memory usage. The argument <var>hash_function</var> is a pointer to a user-specified hash function. It is optional, if <code>NULL</code> is specified, then the default hash function implementation will be used ( <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3) ). A user-specified hash function takes four arguments. The <var>h</var> argument is a pointer to a hash value object. The hash function is expected to update the <var>value</var> object of type <var>uint64_t</var> contained with-in the object pointed to by <var>h</var>. The <var>key</var> argument is a pointer to a key, the <var>key_length</var> argument is the length of the key and the <var>seed</var> argument is the initial seed associated with the hash table. This initial seed is specified by the user in <a href="/docs/linux/man/3-ck_ht_init/">ck_ht_init</a>(3).</p>
<p>The <var>allocator</var> argument is a pointer to a structure containing <var>malloc</var> and <var>free</var> function pointers which respectively define the memory allocation and destruction functions to be used by the hash table being initialized.</p>
<p>The argument <var>capacity</var> represents the initial number of key-value pairs the hash table is expected to contain. This argument is simply a hint and the underlying implementation is free to allocate more or less memory than necessary to contain the number of entries <var>capacity</var> specifies.</p>
<p>The argument <var>seed</var> specifies the initial seed used by the underlying hash function. The user is free to choose a value of their choice.</p>
<p>The hash table is safe to access by multiple readers in the presence of one concurrent writer. Behavior is undefined in the presence of concurrent writers.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion <code>ck_ht_init</code>() returns a value of <code>true</code> and otherwise returns a value of <code>false</code> to indicate an error.</p> <h2>ERRORS</h2>
<p>The behavior of <code>ck_ht_init</code>() is undefined if <var>ht</var> is not a pointer to a <var>ck_ht_t</var> object.</p>
<dl>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ht_stat/">ck_ht_stat</a>(3), <a href="/docs/linux/man/3-ck_ht_destroy/">ck_ht_destroy</a>(3), <a href="/docs/linux/man/3-ck_ht_hash/">ck_ht_hash</a>(3), <a href="/docs/linux/man/3-ck_ht_hash_direct/">ck_ht_hash_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_set_spmc/">ck_ht_set_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_put_spmc/">ck_ht_put_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_gc/">ck_ht_gc</a>(3), <a href="/docs/linux/man/3-ck_ht_get_spmc/">ck_ht_get_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_grow_spmc/">ck_ht_grow_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_remove_spmc/">ck_ht_remove_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_spmc/">ck_ht_reset_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_reset_size_spmc/">ck_ht_reset_size_spmc</a>(3), <a href="/docs/linux/man/3-ck_ht_count/">ck_ht_count</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_empty/">ck_ht_entry_empty</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set/">ck_ht_entry_key_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_set_direct/">ck_ht_entry_key_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key/">ck_ht_entry_key</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_length/">ck_ht_entry_key_length</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value/">ck_ht_entry_value</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set/">ck_ht_entry_set</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_set_direct/">ck_ht_entry_set_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_key_direct/">ck_ht_entry_key_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_entry_value_direct/">ck_ht_entry_value_direct</a>(3), <a href="/docs/linux/man/3-ck_ht_iterator_init/">ck_ht_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_ht_next/">ck_ht_next</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
