---
title: "Vector.h(3)"
name: "vector-h"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vector-h/"
description: "include/Zycore/Vector.h"
---

<p>include/Zycore/Vector.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Allocator.h&gt;
#include &lt;Zycore/Comparison.h&gt;
#include &lt;Zycore/Object.h&gt;
#include &lt;Zycore/Status.h&gt;
#include &lt;Zycore/Types.h&gt;</code></pre><h3>Classes</h3><p>struct ZyanVector_</p><h3>Macros</h3><pre><code>#define ZYAN_VECTOR_MIN_CAPACITY 1
#define ZYAN_VECTOR_DEFAULT_GROWTH_FACTOR 2
#define ZYAN_VECTOR_DEFAULT_SHRINK_THRESHOLD 4
#define ZYAN_VECTOR_INITIALIZER
#define ZYAN_VECTOR_GET(type, vector, index)
#define ZYAN_VECTOR_FOREACH(type, vector, item_name, body)
#define ZYAN_VECTOR_FOREACH_MUTABLE(type, vector, item_name, body)</code></pre><h3>Typedefs</h3><pre><code>typedef struct ZyanVector_ ZyanVector</code></pre><h3>Functions</h3><pre><code>ZYCORE_EXPORT ZYAN_REQUIRES_LIBC ZyanStatus ZyanVectorInit (ZyanVector *vector, ZyanUSize element_size, ZyanUSize capacity, ZyanMemberProcedure destructor)
ZYCORE_EXPORT ZyanStatus ZyanVectorInitEx (ZyanVector *vector, ZyanUSize element_size, ZyanUSize capacity, ZyanMemberProcedure destructor, ZyanAllocator *allocator, ZyanU8 growth_factor, ZyanU8 shrink_threshold)
ZYCORE_EXPORT ZyanStatus ZyanVectorInitCustomBuffer (ZyanVector *vector, ZyanUSize element_size, void *buffer, ZyanUSize capacity, ZyanMemberProcedure destructor)
ZYCORE_EXPORT ZyanStatus ZyanVectorDestroy (ZyanVector *vector)
ZYCORE_EXPORT ZYAN_REQUIRES_LIBC ZyanStatus ZyanVectorDuplicate (ZyanVector *destination, const ZyanVector *source, ZyanUSize capacity)
ZYCORE_EXPORT ZyanStatus ZyanVectorDuplicateEx (ZyanVector *destination, const ZyanVector *source, ZyanUSize capacity, ZyanAllocator *allocator, ZyanU8 growth_factor, ZyanU8 shrink_threshold)
ZYCORE_EXPORT ZyanStatus ZyanVectorDuplicateCustomBuffer (ZyanVector *destination, const ZyanVector *source, void *buffer, ZyanUSize capacity)
ZYCORE_EXPORT const void * ZyanVectorGet (const ZyanVector *vector, ZyanUSize index)
ZYCORE_EXPORT void * ZyanVectorGetMutable (const ZyanVector *vector, ZyanUSize index)
ZYCORE_EXPORT ZyanStatus ZyanVectorGetPointer (const ZyanVector *vector, ZyanUSize index, const void **value)
ZYCORE_EXPORT ZyanStatus ZyanVectorGetPointerMutable (const ZyanVector *vector, ZyanUSize index, void **value)
ZYCORE_EXPORT ZyanStatus ZyanVectorSet (ZyanVector *vector, ZyanUSize index, const void *value)
ZYCORE_EXPORT ZyanStatus ZyanVectorPushBack (ZyanVector *vector, const void *element)
ZYCORE_EXPORT ZyanStatus ZyanVectorInsert (ZyanVector *vector, ZyanUSize index, const void *element)
ZYCORE_EXPORT ZyanStatus ZyanVectorInsertRange (ZyanVector *vector, ZyanUSize index, const void *elements, ZyanUSize count)
ZYCORE_EXPORT ZyanStatus ZyanVectorEmplace (ZyanVector *vector, void **element, ZyanMemberFunction constructor)
ZYCORE_EXPORT ZyanStatus ZyanVectorEmplaceEx (ZyanVector *vector, ZyanUSize index, void **element, ZyanMemberFunction constructor)
ZYCORE_EXPORT ZyanStatus ZyanVectorSwapElements (ZyanVector *vector, ZyanUSize index_first, ZyanUSize index_second)
ZYCORE_EXPORT ZyanStatus ZyanVectorDelete (ZyanVector *vector, ZyanUSize index)
ZYCORE_EXPORT ZyanStatus ZyanVectorDeleteRange (ZyanVector *vector, ZyanUSize index, ZyanUSize count)
ZYCORE_EXPORT ZyanStatus ZyanVectorPopBack (ZyanVector *vector)
ZYCORE_EXPORT ZyanStatus ZyanVectorClear (ZyanVector *vector)
ZYCORE_EXPORT ZyanStatus ZyanVectorFind (const ZyanVector *vector, const void *element, ZyanISize *found_index, ZyanEqualityComparison comparison)
ZYCORE_EXPORT ZyanStatus ZyanVectorFindEx (const ZyanVector *vector, const void *element, ZyanISize *found_index, ZyanEqualityComparison comparison, ZyanUSize index, ZyanUSize count)
ZYCORE_EXPORT ZyanStatus ZyanVectorBinarySearch (const ZyanVector *vector, const void *element, ZyanUSize *found_index, ZyanComparison comparison)
ZYCORE_EXPORT ZyanStatus ZyanVectorBinarySearchEx (const ZyanVector *vector, const void *element, ZyanUSize *found_index, ZyanComparison comparison, ZyanUSize index, ZyanUSize count)
ZYCORE_EXPORT ZyanStatus ZyanVectorResize (ZyanVector *vector, ZyanUSize size)
ZYCORE_EXPORT ZyanStatus ZyanVectorResizeEx (ZyanVector *vector, ZyanUSize size, const void *initializer)
ZYCORE_EXPORT ZyanStatus ZyanVectorReserve (ZyanVector *vector, ZyanUSize capacity)
ZYCORE_EXPORT ZyanStatus ZyanVectorShrinkToFit (ZyanVector *vector)
ZYCORE_EXPORT ZyanStatus ZyanVectorGetCapacity (const ZyanVector *vector, ZyanUSize *capacity)
ZYCORE_EXPORT ZyanStatus ZyanVectorGetSize (const ZyanVector *vector, ZyanUSize *size)</code></pre><h2>Detailed Description</h2>
<p>Implements the vector container class.</p> <h2>Macro Definition Documentation</h2> <h3>#define ZYAN_VECTOR_DEFAULT_GROWTH_FACTOR 2</h3>
<p>The default growth factor for all vector instances.</p> <h3>#define ZYAN_VECTOR_DEFAULT_SHRINK_THRESHOLD 4</h3>
<p>The default shrink threshold for all vector instances.</p> <h3>#define ZYAN_VECTOR_FOREACH( type, vector, item_name, body)</h3>
<p><b>Value:</b></p>
<pre>    { \
        const ZyanUSize ZYAN_MACRO_CONCAT_EXPAND(size_d50d3303, item_name) = (vector)-&gt;size; \
        for (ZyanUSize ZYAN_MACRO_CONCAT_EXPAND(i_bfd62679, item_name) = 0; \
            ZYAN_MACRO_CONCAT_EXPAND(i_bfd62679, item_name) &lt; \
            ZYAN_MACRO_CONCAT_EXPAND(size_d50d3303, item_name); \
            ++ZYAN_MACRO_CONCAT_EXPAND(i_bfd62679, item_name)) \
        { \
            const type item_name = ZYAN_VECTOR_GET(type, vector, \
                ZYAN_MACRO_CONCAT_EXPAND(i_bfd62679, item_name)); \
            body \
        } \
    }</pre>

<p>Loops through all elements of the vector.</p>

<p><b>Parameters</b></p>
<p><i>type</i> The desired value type.
<br/>
<i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>item_name</i> The name of the iterator item.
<br/>
<i>body</i> The body to execute for each item in the vector.</p> <h3>#define ZYAN_VECTOR_FOREACH_MUTABLE( type, vector, item_name, body)</h3>
<p><b>Value:</b></p>
<pre>    { \
        const ZyanUSize ZYAN_MACRO_CONCAT_EXPAND(size_d50d3303, item_name) = (vector)-&gt;size; \
        for (ZyanUSize ZYAN_MACRO_CONCAT_EXPAND(i_bfd62679, item_name) = 0; \
            ZYAN_MACRO_CONCAT_EXPAND(i_bfd62679, item_name) &lt; \
            ZYAN_MACRO_CONCAT_EXPAND(size_d50d3303, item_name); \
            ++ZYAN_MACRO_CONCAT_EXPAND(i_bfd62679, item_name)) \
        { \
            type* const item_name = ZyanVectorGetMutable(vector, \
                ZYAN_MACRO_CONCAT_EXPAND(i_bfd62679, item_name)); \
            body \
        } \
    }</pre>

<p>Loops through all elements of the vector.</p>

<p><b>Parameters</b></p>
<p><i>type</i> The desired value type.
<br/>
<i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>item_name</i> The name of the iterator item.
<br/>
<i>body</i> The body to execute for each item in the vector.</p> <h3>#define ZYAN_VECTOR_GET( type, vector, index)</h3>
<p><b>Value:</b></p>
<pre>    (*(const type*)ZyanVectorGet(vector, index))</pre>

<p>Returns the value of the element at the given index.</p>

<p><b>Parameters</b></p>
<p><i>type</i> The desired value type.
<br/>
<i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The element index.</p>
<p><b>Returns</b></p>
<p>The value of the desired element in the vector.</p>
<p>Note that this function is unsafe and might dereference a null-pointer.</p> <h3>#define ZYAN_VECTOR_INITIALIZER</h3>
<p><b>Value:</b></p>
<pre>    { \
        /* allocator        */ ZYAN_NULL, \
        /* growth_factor    */ 0, \
        /* shrink_threshold */ 0, \
        /* size             */ 0, \
        /* capacity         */ 0, \
        /* element_size     */ 0, \
        /* destructor       */ ZYAN_NULL, \
        /* data             */ ZYAN_NULL \
    }</pre>

<p>Defines an uninitialized <b>ZyanVector</b><b> instance.</b></p> <h3>#define ZYAN_VECTOR_MIN_CAPACITY 1</h3>
<p>The initial minimum capacity (number of elements) for all dynamically allocated vector instances.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>ZyanVector_</b> <b>ZyanVector</b></h3>
<p>Defines the <b>ZyanVector</b><b> struct.</b></p>

<p>All fields in this struct should be considered as &quot;private&quot;. Any changes may lead to unexpected behavior.</p> <h2>Function Documentation</h2> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorBinarySearch (const <b>ZyanVector</b> * vector, const void * element, ZyanUSize * found_index, <b>ZyanComparison</b> comparison)</h3>
<p>Searches for the first occurrence of element in the given vector using a binary- search algorithm.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>element</i> A pointer to the element to search for.
<br/>
<i>found_index</i> A pointer to a variable that receives the index of the found element.
<br/>
<i>comparison</i> The comparison function to use.</p>
<p><b>Returns</b></p>
<p><b>ZYAN_STATUS_TRUE</b><b> if the element was found, </b><b>ZYAN_STATUS_FALSE</b><b> if not or a generic zyan status code if an error occurred.</b></p>
<p>If found, found_index contains the zero-based index of element. If not found, found_index contains the index of the first entry larger than element.</p>

<p>This function requires all elements in the vector to be strictly ordered (sorted).</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorBinarySearchEx (const <b>ZyanVector</b> * vector, const void * element, ZyanUSize * found_index, <b>ZyanComparison</b> comparison, ZyanUSize index, ZyanUSize count)</h3>
<p>Searches for the first occurrence of element in the given vector using a binary- search algorithm.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>element</i> A pointer to the element to search for.
<br/>
<i>found_index</i> A pointer to a variable that receives the index of the found element.
<br/>
<i>comparison</i> The comparison function to use.
<br/>
<i>index</i> The start index.
<br/>
<i>count</i> The maximum number of elements to iterate, beginning from the start index.</p>
<p><b>Returns</b></p>
<p><b>ZYAN_STATUS_TRUE</b><b> if the element was found, </b><b>ZYAN_STATUS_FALSE</b><b> if not or a generic zyan status code if an error occurred.</b></p>
<p>If found, found_index contains the zero-based index of element. If not found, found_index contains the index of the first entry larger than element.</p>

<p>This function requires all elements in the vector to be strictly ordered (sorted).</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorClear (<b>ZyanVector</b> * vector)</h3>
<p>Erases all elements of the given vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorDelete (<b>ZyanVector</b> * vector, ZyanUSize index)</h3>
<p>Deletes the element at the given index of the vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The element index.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorDeleteRange (<b>ZyanVector</b> * vector, ZyanUSize index, ZyanUSize count)</h3>
<p>Deletes multiple elements from the given vector, starting at index.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The index of the first element to delete.
<br/>
<i>count</i> The number of elements to delete.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorDestroy (<b>ZyanVector</b> * vector)</h3>
<p>Destroys the given <b>ZyanVector</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance..</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZYAN_REQUIRES_LIBC</b> <b>ZyanStatus</b> ZyanVectorDuplicate (<b>ZyanVector</b> * destination, const <b>ZyanVector</b> * source, ZyanUSize capacity)</h3>
<p>Initializes a new <b>ZyanVector</b><b> instance by duplicating an existing vector.</b></p>

<p><b>Parameters</b></p>
<p><i>destination</i> A pointer to the (uninitialized) destination <b>ZyanVector</b><b> instance.</b>
<br/>
<i>source</i> A pointer to the source vector.
<br/>
<i>capacity</i> The initial capacity (number of elements).</p>
<pre>                 This value is automatically adjusted to the size of the source vector, if
                 a smaller value was passed.
</pre> <p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>The memory for the vector is dynamically allocated by the default allocator using the default growth factor and the default shrink threshold.</p>

<p>Finalization with <b>ZyanVectorDestroy</b><b> is required for all instances created by this function.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorDuplicateCustomBuffer (<b>ZyanVector</b> * destination, const <b>ZyanVector</b> * source, void * buffer, ZyanUSize capacity)</h3>
<p>Initializes a new <b>ZyanVector</b><b> instance by duplicating an existing vector and configures it to use a custom user defined buffer with a fixed size.</b></p>

<p><b>Parameters</b></p>
<p><i>destination</i> A pointer to the (uninitialized) destination <b>ZyanVector</b><b> instance.</b>
<br/>
<i>source</i> A pointer to the source vector.
<br/>
<i>buffer</i> A pointer to the buffer that is used as storage for the elements.
<br/>
<i>capacity</i> The maximum capacity (number of elements) of the buffer.</p>
<pre>                 This function will fail, if the capacity of the buffer is less than the
                 size of the source vector.
</pre> <p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>Finalization is not required for instances created by this function.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorDuplicateEx (<b>ZyanVector</b> * destination, const <b>ZyanVector</b> * source, ZyanUSize capacity, <b>ZyanAllocator</b> * allocator, ZyanU8 growth_factor, ZyanU8 shrink_threshold)</h3>
<p>Initializes a new <b>ZyanVector</b><b> instance by duplicating an existing vector and sets a custom </b>allocator<b> and memory allocation/deallocation parameters.</b></p>

<p><b>Parameters</b></p>
<p><i>destination</i> A pointer to the (uninitialized) destination <b>ZyanVector</b><b> instance.</b>
<br/>
<i>source</i> A pointer to the source vector.
<br/>
<i>capacity</i> The initial capacity (number of elements).</p>
<pre>                         This value is automatically adjusted to the size of the source
                         vector, if a smaller value was passed.
</pre>
<p><i>allocator</i> A pointer to a <b>ZyanAllocator</b><b> instance.</b> <br/> <i>growth_factor</i> The growth factor. <br/> <i>shrink_threshold</i> The shrink threshold.</p> <p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>A growth factor of 1 disables overallocation and a shrink threshold of 0 disables dynamic shrinking.</p>

<p>Finalization with <b>ZyanVectorDestroy</b><b> is required for all instances created by this function.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorEmplace (<b>ZyanVector</b> * vector, void ** element, <b>ZyanMemberFunction</b> constructor)</h3>
<p>Constructs an element in-place at the end of the vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>element</i> Receives a pointer to the new element.
<br/>
<i>constructor</i> The constructor callback or ZYAN_NULL. The new element will be in undefined state, if no constructor was passed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorEmplaceEx (<b>ZyanVector</b> * vector, ZyanUSize index, void ** element, <b>ZyanMemberFunction</b> constructor)</h3>
<p>Constructs an element in-place and inserts it at the given index of the vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The insert index.
<br/>
<i>element</i> Receives a pointer to the new element.
<br/>
<i>constructor</i> The constructor callback or ZYAN_NULL. The new element will be in undefined state, if no constructor was passed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorFind (const <b>ZyanVector</b> * vector, const void * element, ZyanISize * found_index, <b>ZyanEqualityComparison</b> comparison)</h3>
<p>Sequentially searches for the first occurrence of element in the given vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>element</i> A pointer to the element to search for.
<br/>
<i>found_index</i> A pointer to a variable that receives the index of the found element.
<br/>
<i>comparison</i> The comparison function to use.</p>
<p><b>Returns</b></p>
<p><b>ZYAN_STATUS_TRUE</b><b> if the element was found, </b><b>ZYAN_STATUS_FALSE</b><b> if not or a generic zyan status code if an error occurred.</b></p>
<p>The found_index is set to -1, if the element was not found.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorFindEx (const <b>ZyanVector</b> * vector, const void * element, ZyanISize * found_index, <b>ZyanEqualityComparison</b> comparison, ZyanUSize index, ZyanUSize count)</h3>
<p>Sequentially searches for the first occurrence of element in the given vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>element</i> A pointer to the element to search for.
<br/>
<i>found_index</i> A pointer to a variable that receives the index of the found element.
<br/>
<i>comparison</i> The comparison function to use.
<br/>
<i>index</i> The start index.
<br/>
<i>count</i> The maximum number of elements to iterate, beginning from the start index.</p>
<p><b>Returns</b></p>
<p><b>ZYAN_STATUS_TRUE</b><b> if the element was found, </b><b>ZYAN_STATUS_FALSE</b><b> if not or a generic zyan status code if an error occurred.</b></p>
<p>The found_index is set to -1, if the element was not found.</p> <h3><b>ZYCORE_EXPORT</b> const void * ZyanVectorGet (const <b>ZyanVector</b> * vector, ZyanUSize index)</h3>
<p>Returns a constant pointer to the element at the given index.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The element index.</p>
<p><b>Returns</b></p>
<p>A constant pointer to the desired element in the vector or ZYAN_NULL, if an error occurred.</p>
<p>Note that the returned pointer might get invalid when the vector is resized by either a manual call to the memory-management functions or implicitly by inserting or removing elements.</p>

<p>Take a look at <b>ZyanVectorGetPointer</b><b> instead, if you need a function that returns a zyan status code.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorGetCapacity (const <b>ZyanVector</b> * vector, ZyanUSize * capacity)</h3>
<p>Returns the current capacity of the vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>capacity</i> Receives the size of the vector.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> void * ZyanVectorGetMutable (const <b>ZyanVector</b> * vector, ZyanUSize index)</h3>
<p>Returns a mutable pointer to the element at the given index.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The element index.</p>
<p><b>Returns</b></p>
<p>A mutable pointer to the desired element in the vector or ZYAN_NULL, if an error occurred.</p>
<p>Note that the returned pointer might get invalid when the vector is resized by either a manual call to the memory-management functions or implicitly by inserting or removing elements.</p>

<p>Take a look at <b>ZyanVectorGetPointerMutable</b><b> instead, if you need a function that returns a zyan status code.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorGetPointer (const <b>ZyanVector</b> * vector, ZyanUSize index, const void ** value)</h3>
<p>Returns a constant pointer to the element at the given index.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The element index.
<br/>
<i>value</i> Receives a constant pointer to the desired element in the vector.</p>
<p>Note that the returned pointer might get invalid when the vector is resized by either a manual call to the memory-management functions or implicitly by inserting or removing elements.</p>

<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorGetPointerMutable (const <b>ZyanVector</b> * vector, ZyanUSize index, void ** value)</h3>
<p>Returns a mutable pointer to the element at the given index.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The element index.
<br/>
<i>value</i> Receives a mutable pointer to the desired element in the vector.</p>
<p>Note that the returned pointer might get invalid when the vector is resized by either a manual call to the memory-management functions or implicitly by inserting or removing elements.</p>

<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorGetSize (const <b>ZyanVector</b> * vector, ZyanUSize * size)</h3>
<p>Returns the current size of the vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>size</i> Receives the size of the vector.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZYAN_REQUIRES_LIBC</b> <b>ZyanStatus</b> ZyanVectorInit (<b>ZyanVector</b> * vector, ZyanUSize element_size, ZyanUSize capacity, <b>ZyanMemberProcedure</b> destructor)</h3>
<p>Initializes the given <b>ZyanVector</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>element_size</i> The size of a single element in bytes.
<br/>
<i>capacity</i> The initial capacity (number of elements).
<br/>
<i>destructor</i> A destructor callback that is invoked every time an item is deleted, or ZYAN_NULL if not needed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>The memory for the vector elements is dynamically allocated by the default allocator using the default growth factor and the default shrink threshold.</p>

<p>Finalization with <b>ZyanVectorDestroy</b><b> is required for all instances created by this function.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorInitCustomBuffer (<b>ZyanVector</b> * vector, ZyanUSize element_size, void * buffer, ZyanUSize capacity, <b>ZyanMemberProcedure</b> destructor)</h3>
<p>Initializes the given <b>ZyanVector</b><b> instance and configures it to use a custom user defined buffer with a fixed size.</b></p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>element_size</i> The size of a single element in bytes.
<br/>
<i>buffer</i> A pointer to the buffer that is used as storage for the elements.
<br/>
<i>capacity</i> The maximum capacity (number of elements) of the buffer.
<br/>
<i>destructor</i> A destructor callback that is invoked every time an item is deleted, or ZYAN_NULL if not needed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>Finalization is not required for instances created by this function.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorInitEx (<b>ZyanVector</b> * vector, ZyanUSize element_size, ZyanUSize capacity, <b>ZyanMemberProcedure</b> destructor, <b>ZyanAllocator</b> * allocator, ZyanU8 growth_factor, ZyanU8 shrink_threshold)</h3>
<p>Initializes the given <b>ZyanVector</b><b> instance and sets a custom </b>allocator<b> and memory allocation/deallocation parameters.</b></p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>element_size</i> The size of a single element in bytes.
<br/>
<i>capacity</i> The initial capacity (number of elements).
<br/>
<i>destructor</i> A destructor callback that is invoked every time an item is deleted, or ZYAN_NULL if not needed.
<br/>
<i>allocator</i> A pointer to a <b>ZyanAllocator</b><b> instance.</b>
<br/>
<i>growth_factor</i> The growth factor.
<br/>
<i>shrink_threshold</i> The shrink threshold.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>A growth factor of 1 disables overallocation and a shrink threshold of 0 disables dynamic shrinking.</p>

<p>Finalization with <b>ZyanVectorDestroy</b><b> is required for all instances created by this function.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorInsert (<b>ZyanVector</b> * vector, ZyanUSize index, const void * element)</h3>
<p>Inserts an element at the given index of the vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The insert index.
<br/>
<i>element</i> A pointer to the element to insert.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorInsertRange (<b>ZyanVector</b> * vector, ZyanUSize index, const void * elements, ZyanUSize count)</h3>
<p>Inserts multiple elements at the given index of the vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The insert index.
<br/>
<i>elements</i> A pointer to the first element.
<br/>
<i>count</i> The number of elements to insert.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorPopBack (<b>ZyanVector</b> * vector)</h3>
<p>Removes the last element of the vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorPushBack (<b>ZyanVector</b> * vector, const void * element)</h3>
<p>Adds a new element to the end of the vector.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>element</i> A pointer to the element to add.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorReserve (<b>ZyanVector</b> * vector, ZyanUSize capacity)</h3>
<p>Changes the capacity of the given <b>ZyanVector</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>capacity</i> The new minimum capacity of the vector.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorResize (<b>ZyanVector</b> * vector, ZyanUSize size)</h3>
<p>Resizes the given <b>ZyanVector</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>size</i> The new size of the vector.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorResizeEx (<b>ZyanVector</b> * vector, ZyanUSize size, const void * initializer)</h3>
<p>Resizes the given <b>ZyanVector</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>size</i> The new size of the vector.
<br/>
<i>initializer</i> A pointer to a value to be used as initializer for new items.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorSet (<b>ZyanVector</b> * vector, ZyanUSize index, const void * value)</h3>
<p>Assigns a new value to the element at the given index.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index</i> The value index.
<br/>
<i>value</i> The value to assign.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorShrinkToFit (<b>ZyanVector</b> * vector)</h3>
<p>Shrinks the capacity of the given vector to match it's size.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanVectorSwapElements (<b>ZyanVector</b> * vector, ZyanUSize index_first, ZyanUSize index_second)</h3>
<p>Swaps the element at index_first with the element at index_second.</p>

<p><b>Parameters</b></p>
<p><i>vector</i> A pointer to the <b>ZyanVector</b><b> instance.</b>
<br/>
<i>index_first</i> The index of the first element.
<br/>
<i>index_second</i> The index of the second element.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function requires the vector to have spare capacity for one temporary element. Call <b>ZyanVectorReserve</b><b> before this function to increase capacity, if needed.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
