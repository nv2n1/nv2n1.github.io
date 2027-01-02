---
title: "List.h(3)"
name: "list-h"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-h/"
description: "include/Zycore/List.h"
---

<p>include/Zycore/List.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Allocator.h&gt;
#include &lt;Zycore/Object.h&gt;
#include &lt;Zycore/Status.h&gt;
#include &lt;Zycore/Types.h&gt;</code></pre><h3>Classes</h3><p>struct ZyanListNode_ struct ZyanList_</p><h3>Macros</h3><pre><code>#define ZYAN_LIST_INITIALIZER
#define ZYAN_LIST_GET(type, node)</code></pre><h3>Typedefs</h3><pre><code>typedef struct ZyanListNode_ ZyanListNode
typedef struct ZyanList_ ZyanList</code></pre><h3>Functions</h3><pre><code>ZYCORE_EXPORT ZYAN_REQUIRES_LIBC ZyanStatus ZyanListInit (ZyanList *list, ZyanUSize element_size, ZyanMemberProcedure destructor)
ZYCORE_EXPORT ZyanStatus ZyanListInitEx (ZyanList *list, ZyanUSize element_size, ZyanMemberProcedure destructor, ZyanAllocator *allocator)
ZYCORE_EXPORT ZyanStatus ZyanListInitCustomBuffer (ZyanList *list, ZyanUSize element_size, ZyanMemberProcedure destructor, void *buffer, ZyanUSize capacity)
ZYCORE_EXPORT ZyanStatus ZyanListDestroy (ZyanList *list)
ZYCORE_EXPORT ZYAN_REQUIRES_LIBC ZyanStatus ZyanListDuplicate (ZyanList *destination, const ZyanList *source)
ZYCORE_EXPORT ZyanStatus ZyanListDuplicateEx (ZyanList *destination, const ZyanList *source, ZyanAllocator *allocator)
ZYCORE_EXPORT ZyanStatus ZyanListDuplicateCustomBuffer (ZyanList *destination, const ZyanList *source, void *buffer, ZyanUSize capacity)
ZYCORE_EXPORT ZyanStatus ZyanListGetHeadNode (const ZyanList *list, const ZyanListNode **node)
ZYCORE_EXPORT ZyanStatus ZyanListGetTailNode (const ZyanList *list, const ZyanListNode **node)
ZYCORE_EXPORT ZyanStatus ZyanListGetPrevNode (const ZyanListNode **node)
ZYCORE_EXPORT ZyanStatus ZyanListGetNextNode (const ZyanListNode **node)
ZYCORE_EXPORT const void * ZyanListGetNodeData (const ZyanListNode *node)
ZYCORE_EXPORT ZyanStatus ZyanListGetNodeDataEx (const ZyanListNode *node, const void **value)
ZYCORE_EXPORT void * ZyanListGetNodeDataMutable (const ZyanListNode *node)
ZYCORE_EXPORT ZyanStatus ZyanListGetNodeDataMutableEx (const ZyanListNode *node, void **value)
ZYCORE_EXPORT ZyanStatus ZyanListSetNodeData (const ZyanList *list, const ZyanListNode *node, const void *value)
ZYCORE_EXPORT ZyanStatus ZyanListPushBack (ZyanList *list, const void *item)
ZYCORE_EXPORT ZyanStatus ZyanListPushFront (ZyanList *list, const void *item)
ZYCORE_EXPORT ZyanStatus ZyanListEmplaceBack (ZyanList *list, void **item, ZyanMemberFunction constructor)
ZYCORE_EXPORT ZyanStatus ZyanListEmplaceFront (ZyanList *list, void **item, ZyanMemberFunction constructor)
ZYCORE_EXPORT ZyanStatus ZyanListPopBack (ZyanList *list)
ZYCORE_EXPORT ZyanStatus ZyanListPopFront (ZyanList *list)
ZYCORE_EXPORT ZyanStatus ZyanListRemove (ZyanList *list, const ZyanListNode *node)
ZYCORE_EXPORT ZyanStatus ZyanListRemoveRange (ZyanList *list, const ZyanListNode *first, const ZyanListNode *last)
ZYCORE_EXPORT ZyanStatus ZyanListClear (ZyanList *list)
ZYCORE_EXPORT ZyanStatus ZyanListResize (ZyanList *list, ZyanUSize size)
ZYCORE_EXPORT ZyanStatus ZyanListResizeEx (ZyanList *list, ZyanUSize size, const void *initializer)
ZYCORE_EXPORT ZyanStatus ZyanListGetSize (const ZyanList *list, ZyanUSize *size)</code></pre><h2>Detailed Description</h2>
<p>Implements a doubly linked list.</p> <h2>Macro Definition Documentation</h2> <h3>#define ZYAN_LIST_GET( type, node)</h3>
<p><b>Value:</b></p>
<pre>    (*(const type*)ZyanListGetNodeData(node))</pre>

<p>Returns the data value of the given node.</p>

<p><b>Parameters</b></p>
<p><i>type</i> The desired value type.
<br/>
<i>node</i> A pointer to the <b>ZyanListNode</b><b> struct.</b></p>
<p><b>Returns</b></p>
<p>The data value of the given node.</p>
<p>Note that this function is unsafe and might dereference a null-pointer.</p> <h3>#define ZYAN_LIST_INITIALIZER</h3>
<p><b>Value:</b></p>
<pre>    { \
        /* allocator        */ ZYAN_NULL, \
        /* size             */ 0, \
        /* element_size     */ 0, \
        /* head             */ ZYAN_NULL, \
        /* destructor       */ ZYAN_NULL, \
        /* tail             */ ZYAN_NULL, \
        /* buffer           */ ZYAN_NULL, \
        /* capacity         */ 0, \
        /* first_unused     */ ZYAN_NULL \
    }</pre>

<p>Defines an uninitialized <b>ZyanList</b><b> instance.</b></p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>ZyanList_</b> <b>ZyanList</b></h3>
<p>Defines the <b>ZyanList</b><b> struct.</b></p>

<p>All fields in this struct should be considered as &quot;private&quot;. Any changes may lead to unexpected behavior.</p> <h3>typedef struct <b>ZyanListNode_</b> <b>ZyanListNode</b></h3>
<p>Defines the <b>ZyanListNode</b><b> struct.</b></p>

<p>All fields in this struct should be considered as &quot;private&quot;. Any changes may lead to unexpected behavior.</p> <h2>Function Documentation</h2> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListClear (<b>ZyanList</b> * list)</h3>
<p>Erases all elements of the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListDestroy (<b>ZyanList</b> * list)</h3>
<p>Destroys the given <b>ZyanList</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZYAN_REQUIRES_LIBC</b> <b>ZyanStatus</b> ZyanListDuplicate (<b>ZyanList</b> * destination, const <b>ZyanList</b> * source)</h3>
<p>Initializes a new <b>ZyanList</b><b> instance by duplicating an existing list.</b></p>

<p><b>Parameters</b></p>
<p><i>destination</i> A pointer to the (uninitialized) destination <b>ZyanList</b><b> instance.</b>
<br/>
<i>source</i> A pointer to the source list.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>The memory for the list is dynamically allocated by the default allocator.</p>

<p>Finalization with <b>ZyanListDestroy</b><b> is required for all instances created by this function.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListDuplicateCustomBuffer (<b>ZyanList</b> * destination, const <b>ZyanList</b> * source, void * buffer, ZyanUSize capacity)</h3>
<p>Initializes a new <b>ZyanList</b><b> instance by duplicating an existing list and configures it to use a custom user defined buffer with a fixed size.</b></p>

<p><b>Parameters</b></p>
<p><i>destination</i> A pointer to the (uninitialized) destination <b>ZyanList</b><b> instance.</b>
<br/>
<i>source</i> A pointer to the source list.
<br/>
<i>buffer</i> A pointer to the buffer that is used as storage for the elements.
<br/>
<i>capacity</i> The maximum capacity (number of bytes) of the buffer including the space required for the list-nodes.</p>
<p>This function will fail, if the capacity of the buffer is not sufficient to store all elements of the source list.</p>

<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>The buffer capacity required to store n elements of type T is be calculated by: size = n * sizeof(ZyanListNode) + n * sizeof(T)</p>

<p>Finalization is not required for instances created by this function.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListDuplicateEx (<b>ZyanList</b> * destination, const <b>ZyanList</b> * source, <b>ZyanAllocator</b> * allocator)</h3>
<p>Initializes a new <b>ZyanList</b><b> instance by duplicating an existing list and sets a custom </b>allocator<b>.</b></p>

<p><b>Parameters</b></p>
<p><i>destination</i> A pointer to the (uninitialized) destination <b>ZyanList</b><b> instance.</b>
<br/>
<i>source</i> A pointer to the source list.
<br/>
<i>allocator</i> A pointer to a <b>ZyanAllocator</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>Finalization with <b>ZyanListDestroy</b><b> is required for all instances created by this function.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListEmplaceBack (<b>ZyanList</b> * list, void ** item, <b>ZyanMemberFunction</b> constructor)</h3>
<p>Constructs an item in-place at the end of the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>item</i> Receives a pointer to the new item.
<br/>
<i>constructor</i> The constructor callback or ZYAN_NULL. The new item will be in undefined state, if no constructor was passed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListEmplaceFront (<b>ZyanList</b> * list, void ** item, <b>ZyanMemberFunction</b> constructor)</h3>
<p>Constructs an item in-place at the beginning of the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>item</i> Receives a pointer to the new item.
<br/>
<i>constructor</i> The constructor callback or ZYAN_NULL. The new item will be in undefined state, if no constructor was passed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListGetHeadNode (const <b>ZyanList</b> * list, const <b>ZyanListNode</b> ** node)</h3>
<p>Returns a pointer to the first <b>ZyanListNode</b><b> struct of the given list.</b></p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>node</i> Receives a pointer to the first <b>ZyanListNode</b><b> struct of the list.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListGetNextNode (const <b>ZyanListNode</b> ** node)</h3>
<p>Receives a pointer to the next <b>ZyanListNode</b><b> struct linked to the passed one.</b></p>

<p><b>Parameters</b></p>
<p><i>node</i> Receives a pointer to the next <b>ZyanListNode</b><b> struct linked to the passed one.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> const void * ZyanListGetNodeData (const <b>ZyanListNode</b> * node)</h3>
<p>Returns a constant pointer to the data of the given node.</p>

<p><b>Parameters</b></p>
<p><i>node</i> A pointer to the <b>ZyanListNode</b><b> struct.</b></p>
<p><b>Returns</b></p>
<p>A constant pointer to the the data of the given node or ZYAN_NULL, if an error occured.</p>
<p>Take a look at <b>ZyanListGetNodeDataEx</b><b>, if you need a function that returns a zyan status code.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListGetNodeDataEx (const <b>ZyanListNode</b> * node, const void ** value)</h3>
<p>Returns a constant pointer to the data of the given node..</p>

<p><b>Parameters</b></p>
<p><i>node</i> A pointer to the <b>ZyanListNode</b><b> struct.</b>
<br/>
<i>value</i> Receives a constant pointer to the data of the given node.</p>
<p>Take a look at <b>ZyanListGetNodeData</b><b>, if you need a function that directly returns a pointer.</b></p>

<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> void * ZyanListGetNodeDataMutable (const <b>ZyanListNode</b> * node)</h3>
<p>Returns a mutable pointer to the data of the given node.</p>

<p><b>Parameters</b></p>
<p><i>node</i> A pointer to the <b>ZyanListNode</b><b> struct.</b></p>
<p><b>Returns</b></p>
<p>A mutable pointer to the the data of the given node or ZYAN_NULL, if an error occured.</p>
<p>Take a look at ZyanListGetPointerMutableEx instead, if you need a function that returns a zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListGetNodeDataMutableEx (const <b>ZyanListNode</b> * node, void ** value)</h3>
<p>Returns a mutable pointer to the data of the given node..</p>

<p><b>Parameters</b></p>
<p><i>node</i> A pointer to the <b>ZyanListNode</b><b> struct.</b>
<br/>
<i>value</i> Receives a mutable pointer to the data of the given node.</p>
<p>Take a look at <b>ZyanListGetNodeDataMutable</b><b>, if you need a function that directly returns a pointer.</b></p>

<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListGetPrevNode (const <b>ZyanListNode</b> ** node)</h3>
<p>Receives a pointer to the previous <b>ZyanListNode</b><b> struct linked to the passed one.</b></p>

<p><b>Parameters</b></p>
<p><i>node</i> Receives a pointer to the previous <b>ZyanListNode</b><b> struct linked to the passed one.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListGetSize (const <b>ZyanList</b> * list, ZyanUSize * size)</h3>
<p>Returns the current size of the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>size</i> Receives the size of the list.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListGetTailNode (const <b>ZyanList</b> * list, const <b>ZyanListNode</b> ** node)</h3>
<p>Returns a pointer to the last <b>ZyanListNode</b><b> struct of the given list.</b></p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>node</i> Receives a pointer to the last <b>ZyanListNode</b><b> struct of the list.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZYAN_REQUIRES_LIBC</b> <b>ZyanStatus</b> ZyanListInit (<b>ZyanList</b> * list, ZyanUSize element_size, <b>ZyanMemberProcedure</b> destructor)</h3>
<p>Initializes the given <b>ZyanList</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>element_size</i> The size of a single element in bytes.
<br/>
<i>destructor</i> A destructor callback that is invoked every time an item is deleted, or ZYAN_NULL if not needed.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>The memory for the list elements is dynamically allocated by the default allocator.</p>

<p>Finalization with <b>ZyanListDestroy</b><b> is required for all instances created by this function.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListInitCustomBuffer (<b>ZyanList</b> * list, ZyanUSize element_size, <b>ZyanMemberProcedure</b> destructor, void * buffer, ZyanUSize capacity)</h3>
<p>Initializes the given <b>ZyanList</b><b> instance and configures it to use a custom user defined buffer with a fixed size.</b></p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>element_size</i> The size of a single element in bytes.
<br/>
<i>destructor</i> A destructor callback that is invoked every time an item is deleted, or ZYAN_NULL if not needed.
<br/>
<i>buffer</i> A pointer to the buffer that is used as storage for the elements.
<br/>
<i>capacity</i> The maximum capacity (number of bytes) of the buffer including the space required for the list-nodes.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>The buffer capacity required to store n elements of type T is be calculated by: size = n * sizeof(ZyanListNode) + n * sizeof(T)</p>

<p>Finalization is not required for instances created by this function.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListInitEx (<b>ZyanList</b> * list, ZyanUSize element_size, <b>ZyanMemberProcedure</b> destructor, <b>ZyanAllocator</b> * allocator)</h3>
<p>Initializes the given <b>ZyanList</b><b> instance and sets a custom </b>allocator<b>.</b></p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>element_size</i> The size of a single element in bytes.
<br/>
<i>destructor</i> A destructor callback that is invoked every time an item is deleted, or ZYAN_NULL if not needed.
<br/>
<i>allocator</i> A pointer to a <b>ZyanAllocator</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>Finalization with <b>ZyanListDestroy</b><b> is required for all instances created by this function.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListPopBack (<b>ZyanList</b> * list)</h3>
<p>Removes the last element of the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListPopFront (<b>ZyanList</b> * list)</h3>
<p>Removes the firstelement of the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListPushBack (<b>ZyanList</b> * list, const void * item)</h3>
<p>Adds a new item to the end of the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>item</i> A pointer to the item to add.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListPushFront (<b>ZyanList</b> * list, const void * item)</h3>
<p>Adds a new item to the beginning of the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>item</i> A pointer to the item to add.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListRemove (<b>ZyanList</b> * list, const <b>ZyanListNode</b> * node)</h3>
<p>Removes the given node from the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>node</i> A pointer to the <b>ZyanListNode</b><b> struct.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListRemoveRange (<b>ZyanList</b> * list, const <b>ZyanListNode</b> * first, const <b>ZyanListNode</b> * last)</h3>
<p>Removes multiple nodes from the list.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>first</i> A pointer to the first node.
<br/>
<i>last</i> A pointer to the last node.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListResize (<b>ZyanList</b> * list, ZyanUSize size)</h3>
<p>Resizes the given <b>ZyanList</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>size</i> The new size of the list.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListResizeEx (<b>ZyanList</b> * list, ZyanUSize size, const void * initializer)</h3>
<p>Resizes the given <b>ZyanList</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>size</i> The new size of the list.
<br/>
<i>initializer</i> A pointer to a value to be used as initializer for new items.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanListSetNodeData (const <b>ZyanList</b> * list, const <b>ZyanListNode</b> * node, const void * value)</h3>
<p>Assigns a new data value to the given node.</p>

<p><b>Parameters</b></p>
<p><i>list</i> A pointer to the <b>ZyanList</b><b> instance.</b>
<br/>
<i>node</i> A pointer to the <b>ZyanListNode</b><b> struct.</b>
<br/>
<i>value</i> The value to assign.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
