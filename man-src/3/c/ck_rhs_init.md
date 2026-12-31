---

title: "ck_rhs_init(3)"
name: "ck_rhs_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_rhs_init/"
description: "ck_rhs_init – initialize a hash set"
---

<p><code>ck_rhs_init</code> – initialize a hash set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_rhs.h&gt;
typedef unsigned long
ck_rhs_hash_cb_t(const void *key, unsigned long seed);
typedef bool
ck_rhs_compare_cb_t(const void *c1, const void *c2);
bool
ck_rhs_init(ck_rhs_t *hs, unsigned int mode, ck_rhs_hash_cb_t *hash_function, ck_rhs_compare_cb_t *compare, struct ck_malloc *allocator, unsigned long capacity, unsigned long seed);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_rhs_init</code>() function initializes the hash set pointed to by the <var>hs</var> pointer.</p>
<p>The argument <var>mode</var> specifies the type of key-value pairs to be stored in the hash set as well as the expected concurrent access model. The value of <var>mode</var> consists of a bitfield of one of the following:</p>
<dl> 
<dt>CK_RHS_MODE_OBJECT</dt> 
<dd>The hash set is meant to store pointers to objects. This provides a hint that only CK_MD_VMA_BITS are necessary to encode the key argument. Any unused pointer bits are leveraged for internal optimizations.</dd> 
<dt>CK_RHS_MODE_DIRECT</dt> 
<dd>The hash set is meant to directly store key values and that all bits of the key are used to encode values.</dd> 
<dt>CK_RHS_MODE_READ_MOSTLY</dt> 
<dd>Optimize read operations over put/delete.</dd>
</dl>
<p>The concurrent access model is specified by:</p>
<dl> 
<dt>CK_RHS_MODE_SPMC</dt> 
<dd>The hash set should allow for concurrent readers in the presence of a single writer.</dd> 
<dt>CK_RHS_MODE_MPMC</dt> 
<dd>The hash set should allow for concurrent readers in the presence of concurrent writers. This is currently unsupported.</dd>
</dl>
<p>The developer is free to specify additional workload hints. These hints are one of:</p>
<dl>
</dl>
<p>The argument <var>hash_function</var> is a mandatory pointer to a user-specified hash function. A user-specified hash function takes two arguments. The <var>key</var> argument is a pointer to a key. The <var>seed</var> argument is the initial seed associated with the hash set. This initial seed is specified by the user in <a href="/docs/linux/man/3-ck_rhs_init/">ck_rhs_init</a>(3).</p>
<p>The <var>compare</var> argument is an optional pointer to a user-specified key comparison function. If NULL is specified in this argument, then pointer equality will be used to determine key equality. A user-specified comparison function takes two arguments representing pointers to the objects being compared for equality. It is expected to return true if the keys are of equal value and false otherwise.</p>
<p>The <var>allocator</var> argument is a pointer to a structure containing <var>malloc</var> and <var>free</var> function pointers which respectively define the memory allocation and destruction functions to be used by the hash set being initialized.</p>
<p>The argument <var>capacity</var> represents the initial number of keys the hash set is expected to contain. This argument is simply a hint and the underlying implementation is free to allocate more or less memory than necessary to contain the number of entries <var>capacity</var> specifies.</p>
<p>The argument <var>seed</var> specifies the initial seed used by the underlying hash function. The user is free to choose a value of their choice.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion <code>ck_rhs_init</code>() returns a value of <code>true</code> and otherwise returns a value of <code>false</code> to indicate an error.</p> <h2>ERRORS</h2>
<p>The behavior of <code>ck_rhs_init</code>() is undefined if <var>hs</var> is not a pointer to a <var>ck_rhs_t</var> object.</p>
<dl>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_rhs_move/">ck_rhs_move</a>(3), <a href="/docs/linux/man/3-ck_rhs_destroy/">ck_rhs_destroy</a>(3), <a href="/docs/linux/man/3-ck_rhs_hash/">CK_RHS_HASH</a>(3), <a href="/docs/linux/man/3-ck_rhs_iterator_init/">ck_rhs_iterator_init</a>(3), <a href="/docs/linux/man/3-ck_rhs_next/">ck_rhs_next</a>(3), <a href="/docs/linux/man/3-ck_rhs_get/">ck_rhs_get</a>(3), <a href="/docs/linux/man/3-ck_rhs_put/">ck_rhs_put</a>(3), <a href="/docs/linux/man/3-ck_rhs_put_unique/">ck_rhs_put_unique</a>(3), <a href="/docs/linux/man/3-ck_rhs_set/">ck_rhs_set</a>(3), <a href="/docs/linux/man/3-ck_rhs_fas/">ck_rhs_fas</a>(3), <a href="/docs/linux/man/3-ck_rhs_remove/">ck_rhs_remove</a>(3), <a href="/docs/linux/man/3-ck_rhs_grow/">ck_rhs_grow</a>(3), <a href="/docs/linux/man/3-ck_rhs_rebuild/">ck_rhs_rebuild</a>(3), <a href="/docs/linux/man/3-ck_rhs_gc/">ck_rhs_gc</a>(3), <a href="/docs/linux/man/3-ck_rhs_count/">ck_rhs_count</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset/">ck_rhs_reset</a>(3), <a href="/docs/linux/man/3-ck_rhs_reset_size/">ck_rhs_reset_size</a>(3), <a href="/docs/linux/man/3-ck_rhs_stat/">ck_rhs_stat</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
