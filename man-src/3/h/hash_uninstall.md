---
title: "hash_uninstall(3)"
name: "hash_uninstall"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash_uninstall/"
description: "hash_create, hash_destroy, hash_install, hash_lookup, hash_uninstall, hash_iter – generic hash tables"
---

<p>hash_create, hash_destroy, hash_install, hash_lookup, hash_uninstall, hash_iter – generic hash tables</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
Hashtab *hash_create(unsigned long (*fun)(void *),
         int (*cmp)(const void *, const void *));
void hash_destroy(Hashtab *ht);
void *hash_install(Hashtab *ht, void *data, size_t size);
void *hash_lookup(Hashtab *ht, void *data);
int hash_uninstall(Hashtab *ht, void *data);
int hash_iter(Hashtab *ht, int (*doit)(void *, void *), void *param);</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement generic hash tables. The table is created by <i>hash_create</i> and destroyed by <i>hash_destroy</i>. The <i>fun</i> argument is a pointer to the hashing function, which must convert a datum to an unsigned long, which is then converted to an index into the hashing table. <i>cmp</i> is a <i><a href="/docs/linux/man/3-qsort/">qsort</a></i>(3)-like comparison functions, used to compare to (wannabe) hash table elements.</p>
<p><i>hash_install</i> installs a new datum into the table. A pointer to the data and the size of the data are given as the arguments. If the size is 0, only the pointer value is copied to the table. Otherwise a copy of the data is made into dynamically allocated memory.</p>
<p><i>hash_lookup</i> attempts to find a datum in the hash table. A pointer to another datum is given as the argument. The comparison function should compare equal (return 0) the desired datum and this datum (but the argument needn't be a fully initialized datum, although that is up to the writer of the comparison function). There cannot be two elements in the hash table that are equal (the comparison function returns 0 for them). It is up to the user to handle collisions.</p>
<p><i>hash_uninstall</i> removes an element from a table. The argument is a pointer to a datum that identifies the element.</p>
<p><i>hash_iter</i> goes through every element in the hash table and calls the <i>doit</i> function for each. The first argument it provides to <i>doit</i> is the element in question, the second is whatever was given to <i>hash_iter</i> as <i>param</i>. If <i>doit</i> returns -1 or 0 for any element in the hash table, <i>hash_iter</i> immediately returns without going through the remaining elements in the hash table. Any other return value from <i>doit</i> is ignored.</p> <h2>RETURNS</h2>
<p><i>hash_create</i> returns a pointer to the new hash table, or NULL if it fails.</p>
<p><i>hash_install</i> returns a pointer to an element in the table (either the installed one, or one that was already installed, if one tries to install the same datum twice).</p>
<p><i>hash_uninstall</i> returns 0 if it found the element in the array, or -1 if it didn't.</p>
<p><i>hash_lookup</i> return a pointer to the element it finds, or NULL if it doesn't find anything beautiful.</p>
<p><i>hash_iter</i> returns -1, 0, or 1. If <i>hash_iter</i> receives a return value of -1 or 0 for some element from <i>doit</i>, <i>hash_iter</i> immediately returns -1 or 0, respectively. In all other cases <i>hash_iter</i> returns 1.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-qsort/">qsort</a>(3), <a href="/docs/linux/man/3-bsearch/">bsearch</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
