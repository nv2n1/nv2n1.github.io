---
title: "libwget-hashmap(3)"
name: "libwget-hashmap"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-hashmap/"
description: "libwget-hashmap – Hashmap functions"
---

<p>libwget-hashmap – Hashmap functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>wget_hashmap_iterator * wget_hashmap_iterator_alloc (wget_hashmap *h)
void wget_hashmap_iterator_free (wget_hashmap_iterator **iter)
void * wget_hashmap_iterator_next (wget_hashmap_iterator *iter, void **value)
wget_hashmap * wget_hashmap_create (int max, wget_hashmap_hash_fn *hash, wget_hashmap_compare_fn *cmp)
int wget_hashmap_put (wget_hashmap *h, const void *key, const void *value)
int wget_hashmap_contains (const wget_hashmap *h, const void *key)
int wget_hashmap_get (const wget_hashmap *h, const void *key, void **value)
int wget_hashmap_remove (wget_hashmap *h, const void *key)
int wget_hashmap_remove_nofree (wget_hashmap *h, const void *key)
void wget_hashmap_free (wget_hashmap **h)
void wget_hashmap_clear (wget_hashmap *h)
int wget_hashmap_size (const wget_hashmap *h)
int wget_hashmap_browse (const wget_hashmap *h, wget_hashmap_browse_fn *browse, void *ctx)
void wget_hashmap_setcmpfunc (wget_hashmap *h, wget_hashmap_compare_fn *cmp)
int wget_hashmap_sethashfunc (wget_hashmap *h, wget_hashmap_hash_fn *hash)
void wget_hashmap_set_key_destructor (wget_hashmap *h, wget_hashmap_key_destructor *destructor)
void wget_hashmap_set_value_destructor (wget_hashmap *h, wget_hashmap_value_destructor *destructor)
void wget_hashmap_set_load_factor (wget_hashmap *h, float factor)
void wget_hashmap_set_resize_factor (wget_hashmap *h, float factor)
typedef struct wget_hashmap_st wget_hashmap
Type of the hashmap. typedef int wget_hashmap_compare_fn(const void *key1, const void *key2)
Type of the hashmap compare function. typedef unsigned int wget_hashmap_hash_fn(const void *key)
Type of the hashmap hash function. typedef int wget_hashmap_browse_fn(void *ctx, const void *key, void *value)
Type of the hashmap browse callback function. typedef void wget_hashmap_key_destructor(void *key)
Type of the hashmap key destructor function. typedef void wget_hashmap_value_destructor(void *value)
Type of the hashmap value destructor function.</code></pre><h2>Detailed Description</h2>
<p>Hashmaps are key/value stores that perform at O(1) for insertion, searching and removing.</p> <h2>Function Documentation</h2> <h3>wget_hashmap_iterator * wget_hashmap_iterator_alloc (<b>wget_hashmap</b> * h)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap</p>
<p><b>Returns</b></p>
<p>New iterator instance for h</p>
<p>Creates a hashmap iterator for h.</p> <h3>void wget_hashmap_iterator_free (wget_hashmap_iterator ** iter)</h3>
<p><b>Parameters</b></p>
<p><i>iter</i> Hashmap iterator</p>
<p>Free the given iterator iter.</p> <h3>void * wget_hashmap_iterator_next (wget_hashmap_iterator * iter, void ** value)</h3>
<p><b>Parameters</b></p>
<p><i>iter</i> Hashmap iterator
<br/>
<i>value</i> Pointer to the value belonging to the returned key</p>
<p><b>Returns</b></p>
<p>Pointer to the key or NULL if no more elements left</p>
<p>Returns the next key / value in the hashmap. If all key/value pairs have been iterated over the function returns NULL and value is untouched.</p>

<p>When iterating over a hashmap, the order of returned key/value pairs is not defined.</p> <h3><b>wget_hashmap</b> * wget_hashmap_create (int max, <b>wget_hashmap_hash_fn</b> * hash, <b>wget_hashmap_compare_fn</b> * cmp)</h3>
<p><b>Parameters</b></p>
<p><i>max</i> Initial number of pre-allocated entries
<br/>
<i>hash</i> Hash function to build hashes from elements
<br/>
<i>cmp</i> Comparison function used to find elements</p>
<p><b>Returns</b></p>
<p>New hashmap instance</p>
<p>Create a new hashmap instance with initial size max. It should be free'd after use with <b>wget_hashmap_free()</b>.</p>

<p>Before the first insertion of an element, hash and cmp must be set. So if you use NULL values here, you have to call <b>wget_hashmap_setcmpfunc()</b> and/or wget_hashmap_hashcmpfunc() with appropriate function pointers. No doing so will result in undefined behavior (likely you'll see a segmentation fault).</p> <h3>int wget_hashmap_put (<b>wget_hashmap</b> * h, const void * key, const void * value)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap to put data into
<br/>
<i>key</i> Key to insert into h
<br/>
<i>value</i> Value to insert into h</p>
<p><b>Returns</b></p>
<p>0 if inserted a new entry, 1 if entry existed, WGET_E_MEMORY if internal allocation failed</p>
<p>Insert a key/value pair into hashmap h.</p>

<p>key and value are <i>not</i> cloned, the hashmap takes 'ownership' of both.</p>

<p>If key already exists and the pointer values the old and the new key differ, the old key will be destroyed by calling the key destructor function (default is free()).</p>

<p>To realize a hashset (just keys without values), value may be NULL.</p>

<p>Neither h nor key must be NULL, else the return value will always be 0.</p> <h3>int wget_hashmap_contains (const <b>wget_hashmap</b> * h, const void * key)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>key</i> Key to search for</p>
<p><b>Returns</b></p>
<p>1 if key has been found, 0 if not found</p>
<p>Check if key exists in h.</p> <h3>int wget_hashmap_get (const <b>wget_hashmap</b> * h, const void * key, void ** value)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>key</i> Key to search for
<br/>
<i>value</i> Value to be returned</p>
<p><b>Returns</b></p>
<p>1 if key has been found, 0 if not found</p>
<p>Get the value for a given key.</p>

<p>Neither h nor key must be NULL.</p> <h3>int wget_hashmap_remove (<b>wget_hashmap</b> * h, const void * key)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>key</i> Key to be removed</p>
<p><b>Returns</b></p>
<p>1 if key has been removed, 0 if not found</p>
<p>Remove key from hashmap h.</p>

<p>If key is found, the key and value destructor functions are called when removing the entry from the hashmap.</p> <h3>int wget_hashmap_remove_nofree (<b>wget_hashmap</b> * h, const void * key)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>key</i> Key to be removed</p>
<p><b>Returns</b></p>
<p>1 if key has been removed, 0 if not found</p>
<p>Remove key from hashmap h.</p>

<p>Key and value destructor functions are <i>not</i> called when removing the entry from the hashmap.</p> <h3>void wget_hashmap_free (<b>wget_hashmap</b> ** h)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap to be free'd</p>
<p>Remove all entries from hashmap h and free the hashmap instance.</p>

<p>Key and value destructor functions are called for each entry in the hashmap.</p> <h3>void wget_hashmap_clear (<b>wget_hashmap</b> * h)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap to be cleared</p>
<p>Remove all entries from hashmap h.</p>

<p>Key and value destructor functions are called for each entry in the hashmap.</p> <h3>int wget_hashmap_size (const <b>wget_hashmap</b> * h)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap</p>
<p><b>Returns</b></p>
<p>Number of entries in hashmap h</p>
<p>Return the number of entries in the hashmap h.</p> <h3>int wget_hashmap_browse (const <b>wget_hashmap</b> * h, <b>wget_hashmap_browse_fn</b> * browse, void * ctx)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>browse</i> Function to be called for each element of h
<br/>
<i>ctx</i> Context variable use as param to browse</p>
<p><b>Returns</b></p>
<p>Return value of the last call to browse</p>
<p>Call function browse for each element of hashmap h or until browse returns a value not equal to zero.</p>

<p>browse is called with ctx and the pointer to the current element.</p>

<p>The return value of the last call to browse is returned or 0 if either h or browse is NULL.</p> <h3>void wget_hashmap_setcmpfunc (<b>wget_hashmap</b> * h, <b>wget_hashmap_compare_fn</b> * cmp)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>cmp</i> Comparison function used to find keys</p>
<p>Set the comparison function.</p> <h3>int wget_hashmap_sethashfunc (<b>wget_hashmap</b> * h, <b>wget_hashmap_hash_fn</b> * hash)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>hash</i> Hash function used to hash keys</p>
<p><b>Returns</b></p>
<p>WGET_E_SUCCESS if set successfully, else WGET_E_MEMORY or WGET_E_INVALID</p>
<p>Set the key hash function.</p>

<p>The keys of all entries in the hashmap will be hashed again. This includes a memory allocation, so there is a possibility of failure.</p> <h3>void wget_hashmap_set_key_destructor (<b>wget_hashmap</b> * h, <b>wget_hashmap_key_destructor</b> * destructor)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>destructor</i> Destructor function for keys</p>
<p>Set the key destructor function.</p>

<p>Default is free().</p> <h3>void wget_hashmap_set_value_destructor (<b>wget_hashmap</b> * h, <b>wget_hashmap_value_destructor</b> * destructor)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>destructor</i> Destructor function for values</p>
<p>Set the value destructor function.</p>

<p>Default is free().</p> <h3>void wget_hashmap_set_load_factor (<b>wget_hashmap</b> * h, float factor)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>factor</i> The load factor</p>
<p>Set the load factor function.</p>

<p>The load factor is determines when to resize the internal memory. 0.75 means &quot;resize if 75% or more of all slots are used&quot;.</p>

<p>The resize strategy is set by wget_hashmap_set_growth_policy().</p>

<p>The resize (and rehashing) occurs earliest on the next insertion of a new key.</p>

<p>Default is 0.75.</p> <h3>void wget_hashmap_set_resize_factor (<b>wget_hashmap</b> * h, float factor)</h3>
<p><b>Parameters</b></p>
<p><i>h</i> Hashmap
<br/>
<i>factor</i> Hashmap growth factor</p>
<p>Set the factor for resizing the hashmap when it's load factor is reached.</p>

<p>The new size is 'factor * oldsize'. If the new size is less or equal 0, the involved put function will do nothing and the internal state of the hashmap will not change.</p>

<p>Default is 2.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
