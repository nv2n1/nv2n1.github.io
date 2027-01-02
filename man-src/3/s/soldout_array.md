---
title: "soldout_array(3)"
name: "soldout_array"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soldout_array/"
description: "soldout_array – array handling functions for soldout"
---

<p><code>soldout_array</code>, <code>arr_adjust</code>, <code>arr_free</code>, <code>arr_grow</code>, <code>arr_init</code>, <code>arr_insert</code>, <code>arr_item</code>, <code>arr_newitem</code>, <code>arr_remove</code>, <code>arr_sorted_find</code>, <code>arr_sorted_find_i</code>, <code>parr_adjust</code>, <code>parr_free</code>, <code>parr_grow</code>, <code>parr_init</code>, <code>parr_insert</code>, <code>parr_pop</code>, <code>parr_push</code>, <code>parr_remove</code>, <code>parr_sorted_find</code>, <code>parr_sorted_find_i</code>, <code>parr_top</code> – array handling functions for soldout</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;array.h&gt;
int
(*array_cmp_fn)(void *key, void *array_entry);
int
arr_adjust(struct array *arr);
void
arr_free(struct array *arr);
int
arr_grow(struct array *arr, int need);
void
arr_init(struct array *arr, size_t unit);
int
arr_insert(struct array *arr, int nb, int n);
void *
arr_item(struct array *arr, int no);
int
arr_newitem(struct array *arr);
void
arr_remove(struct array *arr, int idx);
void *
arr_sorted_find(struct array *arr, void *key, array_cmp_fn cmp);
int
arr_sorted_find_i(struct array *arr, void *key, array_cmp_fn cmp);
int
parr_adjust(struct parray *arr);
void
parr_free(struct parray *arr);
int
parr_grow(struct parray *arr, int need);
void
parr_init(struct parray *arr);
int
parr_insert(struct parray *parr, int nb, int n);
void *
parr_pop(struct parray *arr);
int
parr_push(struct parray *arr, void *i);
void *
parr_remove(struct parray *arr, int idx);
void *
parr_sorted_find(struct parray *arr, void *key, array_cmp_fn cmp);
int
parr_sorted_find_i(struct parray *arr, void *key, array_cmp_fn cmp);
void *
parr_top(struct parray *arr);</code></pre><h2>DESCRIPTION</h2> <h3>Types</h3>
<dl> 
<dt><var>struct array</var></dt> 
<dd>generic linear array. Consists of the following fields: <dl> 
<dt><var>void *</var> <var>base</var></dt> 
<dd>actual array data.</dd> 
<dt><var>int</var> <var>size</var></dt> 
<dd>size of the array.</dd> 
<dt><var>int</var> <var>asize</var></dt> 
<dd>allocated size.</dd> 
<dt><var>size_t</var> <var>unit</var></dt> 
<dd>reallocation unit size.</dd> </dl> </dd> 
<dt><var>struct parray</var></dt> 
<dd>array of pointers. Consists of the following fields: <dl> 
<dt><var>void **</var> <var>item</var></dt> 
<dd>actual parray data.</dd> 
<dt><var>int</var> <var>size</var></dt> 
<dd>size of the parray.</dd> 
<dt><var>int</var> <var>asize</var></dt> 
<dd>allocated size.</dd> </dl> </dd> 
<dt><var>array_cmp_fn</var></dt> 
<dd>comparison function for sorted arrays.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><code>arr_adjust</code>()</dt> 
<dd>shrink the allocated memory to fit exactly the needs.</dd> 
<dt><code>arr_free</code>()</dt> 
<dd>free the structure contents (but NOT the struct itself).</dd> 
<dt><code>arr_grow</code>()</dt> 
<dd>increase the array size to fit the given number of elements.</dd> 
<dt><code>arr_init</code>()</dt> 
<dd>initialize the contents of the struct.</dd> 
<dt><code>arr_insert</code>()</dt> 
<dd>insert <var>nb</var> elements before the <var>n</var> one.</dd> 
<dt><code>arr_item</code>()</dt> 
<dd>return a pointer to the <var>n</var> element.</dd> 
<dt><code>arr_newitem</code>()</dt> 
<dd>return the index of a new element appended to the array <var>arr</var>.</dd> 
<dt><code>arr_remove</code>()</dt> 
<dd>remove the n-th elements of the array.</dd> 
<dt><code>arr_sorted_find</code>()</dt> 
<dd>O(log n) search in a sorted array, returning entry.</dd> 
<dt><code>arr_sorted_find_i</code>()</dt> 
<dd>O(log n) search in a sorted array, returning index of the smallest element larger than the key.</dd> 
<dt><code>parr_adjust</code>()</dt> 
<dd>shrink the allocated memory to fit exactly the needs.</dd> 
<dt><code>parr_free</code>()</dt> 
<dd>free the structure contents (but NOT the struct itself).</dd> 
<dt><code>parr_grow</code>()</dt> 
<dd>increase the array size to fit the given number of elements.</dd> 
<dt><code>parr_init</code>()</dt> 
<dd>initialize the contents of the struct.</dd> 
<dt><code>parr_insert</code>()</dt> 
<dd>insert <var>nb</var> elements before the <var>n</var> one.</dd> 
<dt><code>parr_pop</code>()</dt> 
<dd>pop the last item of the array and return it.</dd> 
<dt><code>parr_push</code>()</dt> 
<dd>push a pointer at the end of the array (= append).</dd> 
<dt><code>parr_remove</code>()</dt> 
<dd>remove the <var>idx</var> element of the array and return it.</dd> 
<dt><code>parr_sorted_find</code>()</dt> 
<dd>O(log n) search in a sorted array, returning entry.</dd> 
<dt><code>parr_sorted_find_i</code>()</dt> 
<dd>O(log n) search in a sorted array, returning index of the smallest element larger than the key.</dd> 
<dt><code>parr_top</code>()</dt> 
<dd>return the top the stack (i.e. the last element of the array).</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>arr_adjust</code>(), <code>arr_grow</code>(), <code>arr_insert</code>(), <code>parr_adjust</code>(), <code>parr_grow</code>(), <code>parr_insert</code>() and <code>parr_push</code>() functions return on success 1; on error - 0.</p>
<p>The <code>arr_free</code>(), <code>arr_init</code>(), <code>arr_remove</code>(), <code>parr_free</code>() and <code>parr_init</code>() functions do not return a value.</p>
<p>The <code>arr_item</code>(), <code>arr_sorted_find</code>(), <code>parr_pop</code>(), <code>parr_remove</code>(), <code>parr_sorted_find</code>() and <code>parr_top</code>() functions return a pointer to the element on success; on error - <code>NULL</code>.</p>
<p>The <code>arr_newitem</code>() function returns the index on success; on error -1.</p>
<p>The <code>arr_sorted_find_i</code>() and <code>parr_sorted_find_i</code>() functions return an index.</p> <h2>SEE ALSO</h2>
<p>soldout(3)</p> <h2>AUTHORS</h2>
<p>The <code>soldout</code> library was written by Natasha &quot;Kerensikova&quot; Porte &lt;<a href="mailto:natacha@instinctive.eu">natacha@instinctive.eu</a>&gt;. Manual page was originally written by Massimo Manghi &lt;<a href="mailto:mxmanghi@apache.org">mxmanghi@apache.org</a>&gt;, and rewritten to mdoc format by Svyatoslav Mishyn &lt;<a href="mailto:juef@openmailbox.org">juef@openmailbox.org</a>&gt;.</p>
