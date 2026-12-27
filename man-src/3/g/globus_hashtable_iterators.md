---

title: "globus_hashtable_iterators(3)"
name: "globus_hashtable_iterators"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_hashtable_iterators/"
description: "globus_hashtable_iterators – Iterators"
---

<p>globus_hashtable_iterators – Iterators</p>
<p> <br/> - Iterators.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>void * globus_hashtable_first (globus_hashtable_t *table) Initialize iterator to first hash table entry. void * globus_hashtable_next (globus_hashtable_t *table) Increment hash table iterator. void * globus_hashtable_last (globus_hashtable_t *table) Initialize iterator to last hash table entry. void * globus_hashtable_prev (globus_hashtable_t *table) Decrement hash table iterator.</p><h2>Detailed Description</h2>
<p>Iterators.</p>
<p>The iterator is initially NULL until one of <b>globus_hashtable_first()</b> or <b>globus_hashtable_last()</b> has been called. All other calls have no effect on iterator except for <b>globus_hashtable_remove()</b>. If the iterator points at the entry being removed, the iterator is moved to the next entry.</p>

<p>Once an 'end' has been reached with <b>globus_hashtable_next()</b> or <b>globus_hashtable_prev()</b>, the iterator must again be reset with <b>globus_hashtable_first()</b> or <b>globus_hashtable_last()</b> before being used.</p> <h2>Function Documentation</h2> <h3>void * globus_hashtable_first (globus_hashtable_t * table)</h3>
<p>Initialize iterator to first hash table entry. Set iterator to first entry and return datum, NULL if empty</p> <h3>void * globus_hashtable_last (globus_hashtable_t * table)</h3>
<p>Initialize iterator to last hash table entry. Set iterator to last entry and return datum, NULL if empty</p> <h3>void * globus_hashtable_next (globus_hashtable_t * table)</h3>
<p>Increment hash table iterator. Set iterator to next entry and return datum, NULL if at end</p> <h3>void * globus_hashtable_prev (globus_hashtable_t * table)</h3>
<p>Decrement hash table iterator. Set iterator to the previous entry and return datum, NULL if at end</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
