---
title: "bson_lifetimes(3)"
name: "bson_lifetimes"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_lifetimes/"
description: "A bson_t may contain its data directly or may contain pointers to heap-allocated memory. Overwriting an existing bson_t or allowing a stack-allocated bson_t to go out of scope may cause a memory leak. A bson_t should always be destroyed with bson_destroy()."
---

<p>A bson_t may contain its data directly or may contain pointers to heap-allocated memory. Overwriting an existing bson_t or allowing a stack-allocated bson_t to go out of scope may cause a memory leak. A bson_t should always be destroyed with bson_destroy().</p> <h2>BSON_T OUT PARAMETERS</h2>
<p>A bson_t pointer used as an out parameter must point to valid overwritable storage for a new bson_t which must be one of:</p> <dl> 
<dt>1.</dt> 
<dd>Uninitialized storage for a bson_t.</dd> 
<dt>2.</dt> 
<dd>A zero-initialized bson_t object.</dd> 
<dt>3.</dt> 
<dd>A bson_t object initialized with <b>BSON_INITIALIZER</b>.</dd> 
<dt>4.</dt> 
<dd>A bson_t object not created with bson_new() that was destroyed with bson_destroy().</dd>
</dl><p>This can be on the stack:</p> 
<pre>bson_t stack_doc = BSON_INITIALIZER;
example_get_doc (&amp;stack_doc);
bson_destroy (&amp;stack_doc);
</pre>
<p>Or on the heap:</p> 
<pre>bson_t *heap_doc = bson_malloc (sizeof (bson_t));
example_get_doc (heap_doc);
bson_destroy (heap_doc);
bson_free (heap_doc);
</pre>
<p>Omitting bson_destroy() in either case may cause memory leaks.</p>
<p><b>Warning:</b></p> <p>Passing a bson_t pointer obtained from bson_new() as an out parameter will result in a leak of the bson_t struct.</p> 
<pre>bson_t *heap_doc = bson_new ();
example_get_doc (heap_doc);
bson_destroy (heap_doc); // Leaks the `bson_t` struct!
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
