---

title: "globus_hashtable_destructor_func_t(3)"
name: "globus_hashtable_destructor_func_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_hashtable_destructor_func_t/"
description: "globus_hashtable – Hash Table"
---

<p>globus_hashtable – Hash Table</p>
<p> <br/> - Hash Table.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Iterators Iterators.</p><h3>Typedefs</h3><pre><code>typedef int(* globus_hashtable_hash_func_t) (void *key, int limit)
typedef int(* globus_hashtable_keyeq_func_t) (void *key1, void *key2)
typedef void(* globus_hashtable_copy_func_t) (void **dest_key, void **dest_datum, void *src_key, void *src_datum)
typedef void(* globus_hashtable_destructor_func_t) (void *datum)</code></pre><h3>Functions</h3><p>int globus_hashtable_init (globus_hashtable_t *table, int size, globus_hashtable_hash_func_t hash_func, globus_hashtable_keyeq_func_t keyeq_func) Initialize a hash table. int globus_hashtable_insert (globus_hashtable_t *table, void *key, void *datum) Insert a datum into a hash table. void * globus_hashtable_update (globus_hashtable_t *table, void *key, void *datum) Update a hash table mapping. void * globus_hashtable_lookup (globus_hashtable_t *table, void *key) Look up a datum in a hash table. void * globus_hashtable_remove (globus_hashtable_t *table, void *key) Remove a datum from a hash table. int globus_hashtable_to_list (globus_hashtable_t *table, globus_list_t **list) Create a list of all datums in a hash table. globus_bool_t globus_hashtable_empty (globus_hashtable_t *table) Test hash table emptiness. int globus_hashtable_size (globus_hashtable_t *table) Hash table size. int globus_hashtable_destroy (globus_hashtable_t *table) Destroy a hash table</p><p>Destroys a hashtable representation, releasing any resources used to represent the mappings (abandoning any data in the queue). After this call, a hashtable is no longer considered initialized. " int globus_hashtable_string_hash (void *string, int limit) Null-terminated string hash function. int globus_hashtable_string_keyeq (void *string1, void *string2) Null-terminated string equality predicate. int globus_hashtable_voidp_hash (void *voidp, int limit) Void pointer hash function. int globus_hashtable_voidp_keyeq (void *voidp1, void *voidp2) Void pointer equality predicate. int globus_hashtable_int_hash (void *integer, int limit) Integer hash function. int globus_hashtable_int_keyeq (void *integer1, void *integer2) Integer equality predicate.</p><h2>Detailed Description</h2>
<p>Hash Table.</p>
<p>The globus_hashtable data type provides an abstract hashtable mapping representation and operations on such mappings. These queues can contain arbitrary data in the form of a void pointer for each key and a void pointer for each datum. It is the user's responsibility to provide and interpret keys and data of the correct type.</p> <h2>Typedef Documentation</h2> <h3>typedef void(* globus_hashtable_copy_func_t) (void **dest_key, void **dest_datum, void *src_key, void *src_datum)</h3>
<p>datum copy func</p> <h3>typedef void(* globus_hashtable_destructor_func_t) (void *datum)</h3>
<p>Destructor callback for use with globus_hashtable_destroy_all</p> <h3>typedef int(* globus_hashtable_hash_func_t) (void *key, int limit)</h3>
<p>An anonymous hash function providing an onto mapping of (key, limit) pairs to integers, where the result integer is in the range [ 0, limit - 1 ] .</p>
<dl> 
<dt>•</dt> 
<dd>Note that as a proper function, such hash routines must always compute the same result given the same key and limit value.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>key</i> Value to map
<br/>
<i>limit</i> Map range limit</p>
<p><b>Returns</b></p>
<p>Integer hash value of key</p> <h3>typedef int(* globus_hashtable_keyeq_func_t) (void *key1, void *key2)</h3>
<p>An anonymous predicate that returns true when the keys are equal and false otherwise. Truth and falsity are represented by non-zero and zero (0) integers for use directly in C language conditionals.</p> <h2>Function Documentation</h2> <h3>int globus_hashtable_destroy (globus_hashtable_t * table)</h3>
<p>Destroy a hash table</p>

<p>Destroys a hashtable representation, releasing any resources used to represent the mappings (abandoning any data in the queue). After this call, a hashtable is no longer considered initialized. It is an error to destroy a hashtable that is not initialized.</p>
<p><b>Parameters</b></p>
<p><i>table</i> Hash table to destroy.</p> <h3><b>globus_bool_t</b> globus_hashtable_empty (globus_hashtable_t * table)</h3>
<p>Test hash table emptiness.</p>
<p><b>Returns</b></p>
<p>GLOBUS_TRUE if hashtable is empty, GLOBUS_FALSE otherwise</p> <h3>int globus_hashtable_init (globus_hashtable_t * table, int size, <b>globus_hashtable_hash_func_t</b> hash_func, <b>globus_hashtable_keyeq_func_t</b> keyeq_func)</h3>
<p>Initialize a hash table. Initializes a generic chaining hashtable to represent an empty mapping and returns zero, or returns non-zero on failure. The size parameter specifies the number of chains with which to represent the mapping. This defines the maximum possible number of mappings that can be represented without conflict given a perfect hash, and therefore affects performance as hash conflicts will be resolved by linear chains.</p>

<p>The hash_func and keyeq_func anonymous functions will be used by the table to manipulate the user's keys.</p> <h3>int globus_hashtable_insert (globus_hashtable_t * table, void * key, void * datum)</h3>
<p>Insert a datum into a hash table. The routine globus_hashtable_insert adds a new mapping to the table, returning zero on success or non-zero on failure. Any previous mapping for the same key (where equality is defined by the keyeq_func provided at table initialization) is lost.</p>

<p>It is an error to call this routine on an uninitialized table.</p> <h3>int globus_hashtable_int_hash (void * integer, int limit)</h3>
<p>Integer hash function. A pathetic hash function for integers, calculating the index as the remainder of dividing the integer by the table size.</p>

<p>Your pet gerbil could probably design a better hash function for your integer keys, but you might as well use this one if you were going to use modular division anyway.</p> <h3>void * globus_hashtable_lookup (globus_hashtable_t * table, void * key)</h3>
<p>Look up a datum in a hash table. The globus_hashtable_lookup routine returns the datum mapped to the given key in the table, or NULL if the key is not mapped.</p>

<p>It is an error to call this routine on an uninitialized or empty table.</p> <h3>void * globus_hashtable_remove (globus_hashtable_t * table, void * key)</h3>
<p>Remove a datum from a hash table. The <b>globus_hashtable_remove()</b> function removes the mapping of key in the table, or does nothing if no such mapping exists.</p>

<p>It is an error to call this routine on an uninitialized or empty table.</p> <h3>int globus_hashtable_size (globus_hashtable_t * table)</h3>
<p>Hash table size.</p>
<p><b>Returns</b></p>
<p>Number of entries in hashtable</p> <h3>int globus_hashtable_string_hash (void * string, int limit)</h3>
<p>Null-terminated string hash function. A decent hash function for null-terminated character arrays.</p> <h3>void * globus_hashtable_update (globus_hashtable_t * table, void * key, void * datum)</h3>
<p>Update a hash table mapping. Update an existing key -&gt; datum association with new values for both, key and datum. The old datum is returned. If key is non-scalar (eg, string), it should be part of datum so its resources may be recovered. If old key does not exist, NULL is returned.</p> <h3>int globus_hashtable_voidp_hash (void * voidp, int limit)</h3>
<p>Void pointer hash function. A decent hash function for void pointers. This routine goes to some effort to distribute the information from the address into the hash index by XORing the upper and lower halves of the pointer into one accumulator and calculating the index as the remainder of dividing the accumulator by the table size.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
