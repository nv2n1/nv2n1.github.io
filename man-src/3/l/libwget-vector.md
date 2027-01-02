---
title: "libwget-vector(3)"
name: "libwget-vector"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-vector/"
description: "libwget-vector – Vector functions"
---

<p>libwget-vector – Vector functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>wget_vector * wget_vector_create (int max, wget_vector_compare_fn *cmp)
void wget_vector_set_resize_factor (wget_vector *v, float factor)
int wget_vector_insert (wget_vector *v, const void *elem, int pos)
int wget_vector_insert_sorted (wget_vector *v, const void *elem)
int wget_vector_add_memdup (wget_vector *v, const void *elem, size_t size)
int wget_vector_add (wget_vector *v, const void *elem)
int wget_vector_add_vprintf (wget_vector *v, const char *fmt, va_list args)
int wget_vector_add_printf (wget_vector *v, const char *fmt,...)
int wget_vector_replace (wget_vector *v, const void *elem, int pos)
int wget_vector_remove (wget_vector *v, int pos)
int wget_vector_remove_nofree (wget_vector *v, int pos)
int wget_vector_move (wget_vector *v, int old_pos, int new_pos)
int wget_vector_swap (wget_vector *v, int pos1, int pos2)
void wget_vector_free (wget_vector **v)
void wget_vector_clear (wget_vector *v)
void wget_vector_clear_nofree (wget_vector *v)
int wget_vector_size (const wget_vector *v)
void * wget_vector_get (const wget_vector *v, int pos)
int wget_vector_browse (const wget_vector *v, wget_vector_browse_fn *browse, void *ctx)
void wget_vector_setcmpfunc (wget_vector *v, wget_vector_compare_fn *cmp)
void wget_vector_set_destructor (wget_vector *v, wget_vector_destructor *destructor)
void wget_vector_sort (wget_vector *v)
int wget_vector_find (const wget_vector *v, const void *elem)
bool wget_vector_contains (const wget_vector *v, const void *elem)
int wget_vector_findext (const wget_vector *v, int start, int direction, wget_vector_find_fn *find)</code></pre><h2>Detailed Description</h2>
<p>Functions to realize vectors (growable arrays).</p> <h2>Function Documentation</h2> <h3>wget_vector * wget_vector_create (int max, wget_vector_compare_fn * cmp)</h3>
<p><b>Parameters</b></p>
<p><i>max</i> Initial number of pre-allocated entries.
<br/>
<i>cmp</i> Comparison function for sorting/finding/sorted insertion or NULL.</p>
<p><b>Returns</b></p>
<p>New vector instance</p>
<p>Create a new vector instance, to be free'd after use with <b>wget_vector_free()</b>.</p> <h3>void wget_vector_set_resize_factor (wget_vector * v, float factor)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector
<br/>
<i>factor</i> Vector growth factor</p>
<p>Set the factor for resizing the vector when it is full.</p>

<p>The new size is 'factor * oldsize'. If the new size is less or equal the old size, the involved insertion function will return an error and the internal state of the vector will not change.</p>

<p>Default is 2.</p> <h3>int wget_vector_insert (wget_vector * v, const void * elem, int pos)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector where elem is inserted into
<br/>
<i>elem</i> Element to insert into v
<br/>
<i>pos</i> Position to insert elem at</p>
<p><b>Returns</b></p>
<p>Index of inserted element (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Insert elem of at index pos.</p>

<p>elem is <i>not</i> cloned, the vector takes 'ownership' of the element.</p>

<p>An error is returned if v is NULL or pos is out of range (&lt; 0 or &gt; # of entries).</p> <h3>int wget_vector_insert_sorted (wget_vector * v, const void * elem)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector where elem is inserted into
<br/>
<i>elem</i> Element to insert into v</p>
<p><b>Returns</b></p>
<p>Index of inserted element (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Insert elem of at a position that keeps the sort order of the elements. If the vector has no comparison function, elem will be inserted as the last element. If the elements in the vector are not sorted, they will be sorted after returning from this function.</p>

<p>elem is <i>not</i> cloned, the vector takes 'ownership' of the element.</p>

<p>An error is returned if v is NULL.</p> <h3>int wget_vector_add_memdup (wget_vector * v, const void * elem, size_t size)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector where elem is appended to
<br/>
<i>elem</i> Element to append to a v
<br/>
<i>size</i> Size of elem</p>
<p><b>Returns</b></p>
<p>Index of inserted element (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Append elem of given size to vector v.</p>

<p>elem is cloned / copied (shallow).</p>

<p>An error is returned if v is NULL.</p> <h3>int wget_vector_add (wget_vector * v, const void * elem)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector where elem is appended to
<br/>
<i>elem</i> Element to append to a v</p>
<p><b>Returns</b></p>
<p>Index of inserted element (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Append elem to vector v.</p>

<p>elem is <i>not</i> cloned, the vector takes 'ownership' of the element.</p>

<p>An error is returned if v is NULL.</p> <h3>int wget_vector_add_vprintf (wget_vector * v, const char * fmt, va_list args)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector where s is appended to
<br/>
<i>fmt</i> Printf-like format string
<br/>
<i>args</i> Arguments for the fmt</p>
<p><b>Returns</b></p>
<p>Index of appended element (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Construct string in a printf-like manner and append it as an element to vector v.</p>

<p>An error is returned if v or fmt is NULL.</p> <h3>int wget_vector_add_printf (wget_vector * v, const char * fmt, ...)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector where s is appended to
<br/>
<i>fmt</i> Printf-like format string
<br/>
<i>...</i> Arguments for the fmt</p>
<p><b>Returns</b></p>
<p>Index of appended element (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Construct string in a printf-like manner and append it as an element to vector v.</p>

<p>An error is returned if v or fmt is NULL.</p> <h3>int wget_vector_replace (wget_vector * v, const void * elem, int pos)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector where elem is inserted
<br/>
<i>elem</i> Element to insert into v
<br/>
<i>pos</i> Position to insert elem at</p>
<p><b>Returns</b></p>
<p>Index of inserted element (same as pos) (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Replace the element at position pos with elem. If the vector has an element destructor function, this is called. The old element is free'd.</p>

<p>elem is <i>not</i> cloned, the vector takes 'ownership' of the element.</p>

<p>An error is returned if v is NULL or pos is out of range (&lt; 0 or &gt; # of entries).</p> <h3>int wget_vector_remove (wget_vector * v, int pos)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector to remove an element from
<br/>
<i>pos</i> Position of element to remove</p>
<p><b>Returns</b></p>
<p>Index of appended element (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Remove the element at position pos. If the vector has an element destructor function, this is called. The element is free'd.</p>

<p>An error is returned if v is NULL or pos is out of range (&lt; 0 or &gt; # of entries).</p> <h3>int wget_vector_remove_nofree (wget_vector * v, int pos)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector to remove an element from
<br/>
<i>pos</i> Position of element to remove</p>
<p><b>Returns</b></p>
<p>Index of removed element (same as pos) (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Remove the element at position pos. No element destructor function is called, the element is not free'd.</p>

<p>An error is returned if v is NULL or pos is out of range (&lt; 0 or &gt; # of entries).</p> <h3>int wget_vector_move (wget_vector * v, int old_pos, int new_pos)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector to act on
<br/>
<i>old_pos</i> Position to move element from
<br/>
<i>new_pos</i> Position to move element to</p>
<p><b>Returns</b></p>
<p>Index of new position (same as new_pos) (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Move the element at position old_pos to new_pos.</p>

<p>Other elements may change the position.</p>

<p>An error is returned if v is NULL or either old_pos or new_pos is out of range (&lt; 0 or &gt; # of entries).</p> <h3>int wget_vector_swap (wget_vector * v, int pos1, int pos2)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector to act on
<br/>
<i>pos1</i> Position of element one
<br/>
<i>pos2</i> Position of element two</p>
<p><b>Returns</b></p>
<p>Index of second position (same as pos2) (&gt;= 0) or WGET_E_* on error (&lt; 0)</p>
<p>Swap the two elements at position pos1 and pos2.</p>

<p>An error is returned if v is NULL or either pos1 or pos2 is out of range (&lt; 0 or &gt; # of entries).</p> <h3>void wget_vector_free (wget_vector ** v)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector to be free'd</p>
<p>Free the vector v and it's contents.</p>

<p>For each element the destructor function is called and the element free'd thereafter. Then the vector itself is free'd and set to NULL.</p> <h3>void wget_vector_clear (wget_vector * v)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector to be cleared</p>
<p>Free all elements of the vector v but not the vector itself.</p>

<p>For each element the destructor function is called and the element free'd thereafter. The vector is then empty and can be reused.</p> <h3>void wget_vector_clear_nofree (wget_vector * v)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector to be cleared</p>
<p>Remove all elements of the vector v without free'ing them. The caller is responsible to care for the elements.</p>

<p>The vector is then empty and can be reused.</p> <h3>int wget_vector_size (const wget_vector * v)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector</p>
<p><b>Returns</b></p>
<p>The number of elements in the vector v</p>
<p>Retrieve the number of elements of the vector v. If v is NULL, 0 is returned.</p> <h3>void * wget_vector_get (const wget_vector * v, int pos)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector
<br/>
<i>pos</i> Position of element to retrieve</p>
<p><b>Returns</b></p>
<p>The element at position pos or NULL on error</p>
<p>Retrieve the element at position pos.</p>

<p>NULL is returned if v is NULL or pos is out of range (&lt; 0 or &gt; # of entries).</p> <h3>int wget_vector_browse (const wget_vector * v, wget_vector_browse_fn * browse, void * ctx)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector
<br/>
<i>browse</i> Function to be called for each element of v
<br/>
<i>ctx</i> Context variable use as param to browse</p>
<p><b>Returns</b></p>
<p>Return value of the last call to browse</p>
<p>Call function browse for each element of vector v or until browse returns a value not equal to zero.</p>

<p>browse is called with ctx and the pointer to the current element.</p>

<p>The return value of the last call to browse is returned or 0 if v is NULL.</p> <h3>void wget_vector_setcmpfunc (wget_vector * v, wget_vector_compare_fn * cmp)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector
<br/>
<i>cmp</i> Function to compare elements</p>
<p>Set the compare function used by <b>wget_vector_sort()</b>.</p> <h3>void wget_vector_set_destructor (wget_vector * v, wget_vector_destructor * destructor)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector
<br/>
<i>destructor</i> Function to be called for element destruction</p>
<p>Set the destructor function that is called for each element to be removed. It should not free the element (pointer) itself.</p> <h3>void wget_vector_sort (wget_vector * v)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector</p>
<p>Sort the elements in vector v using the compare function. Do nothing if v is NULL or the compare function is not set.</p> <h3>int wget_vector_find (const wget_vector * v, const void * elem)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector
<br/>
<i>elem</i> Element to search for</p>
<p><b>Returns</b></p>
<p>Index of the found element, WGET_E_UNKNOWN if not found or WGET_E_INVALID if v was NULL or there was no comparison function set</p>
<p>Searches for the given element using the compare function of the vector.</p> <h3>bool wget_vector_contains (const wget_vector * v, const void * elem)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector
<br/>
<i>elem</i> Element to check for</p>
<p><b>Returns</b></p>
<p>True if element exists, else false</p>
<p>Checks whether the element elem exists or not.</p> <h3>int wget_vector_findext (const wget_vector * v, int start, int direction, wget_vector_find_fn * find)</h3>
<p><b>Parameters</b></p>
<p><i>v</i> Vector
<br/>
<i>start</i> Index to start search from
<br/>
<i>direction</i> Direction of search
<br/>
<i>find</i> Function to be called for each element</p>
<p><b>Returns</b></p>
<p>Index of the found element, WGET_E_UNKNOWN if not found or WGET_E_INVALID if v was NULL or there was no comparison function set</p>
<p>Call find for each element starting at start. If find returns 0 the current index is returned.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
