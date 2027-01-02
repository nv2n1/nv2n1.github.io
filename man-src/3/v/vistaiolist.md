---
title: "VistaIOList(3)"
name: "vistaiolist"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiolist/"
description: "VistaIOList – representation of a list of opaque items"
---

<p>VistaIOList – representation of a list of opaque items</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOList vlist;
VistaIOList VistaIOListCreate (void);
int VistaIOListCount (VistaIOList vlist);
VistaIOPointer VistaIOListFirst (VistaIOList vlist);
VistaIOPointer VistaIOListLast (VistaIOList vlist);
VistaIOPointer VistaIOListNext (VistaIOList vlist);
VistaIOPointer VistaIOListPrev (VistaIOList vlist);
VistaIOPointer VistaIOListCurr (VistaIOList vlist);
void VistaIOListAdd (VistaIOList vlist, VistaIOPointer item);
void VistaIOListInsert (VistaIOList vlist, VistaIOPointer item);
void VistaIOListAppend (VistaIOList vlist, VistaIOPointer item);
void VistaIOListPrepend (VistaIOList vlist, VistaIOPointer item);
VistaIOPointer VistaIOListRemove (VistaIOList vlist);
void VistaIOListConcat (VistaIOList vlist1, VistaIOList vlist2);
void VistaIOListDestroy (VistaIOList vlist, void (*item_free)());
VistaIOPointer VistaIOListTrim (VistaIOList vlist);
VistaIOPointer VistaIOListSearch (VistaIOList vlist, int (*comp)(), VistaIOPointer comp_arg);
VistaIOPointer VistaIOListGetCurr (VistaIOList vlist);
void VistaIOListSetCurr (VistaIOList vlist, VistaIOPointer curr);</code></pre><h2>DESCRIPTION</h2> <h3>Introduction</h3>
<p>The <b>VistaIOList</b> data type and its associated routines allow programmers to create and manipulate lists of opaque items. A <b>VistaIOList</b> is an ordered list whose elements are pointers to opaque data structures.</p>
<p>The elements of a <b>VistaIOList</b> are arranged in a sequential order so that it is meaningful to say that an element is before (or after) another element. A <b>VistaIOList</b> has two pseudo-elements: BEFORE-ALL and AFTER-ALL. BEFORE-ALL is located before all other elements of the list. The element before BEFORE-ALL is still BEFORE-ALL itself; the element after BEFORE-ALL is the first element of the list (or AFTER-ALL if the list is empty). Similarly, AFTER-ALL is located after all other elements of the list. The element after AFTER-ALL is still AFTER-ALL itself; the element before AFTER-ALL is the last element of the list (or BEFORE-ALL if the list is empty).</p>
<p>A <b>VistaIOList</b> also has the notion of a <i>current item</i>. The current item of a <b>VistaIOList</b> may be a particular element of the list, the pseudo-element BEFORE-ALL, or the pseudo-element AFTER-ALL. The value of the current item is simply the value of the element it represents, or <b>NULL</b> if it is the pseudo-element BEFORE-ALL or AFTER-ALL.</p> <h3>Routines and Macros</h3>
<p><b>VistaIOListCreate</b> creates an empty <b>VistaIOList</b>, makes BEFORE-ALL the current item, and returns the new <b>VistaIOList</b>.</p>
<p><b>VistaIOListCount</b> returns the number of elements in <i>vlist</i>.</p>
<p><b>VistaIOListFirst</b> makes the first element of <i>vlist</i> the current item if <i>vlist</i> is not empty, and makes BEFORE-ALL the current item otherwise. It returns the value of the new current item.</p>
<p><b>VistaIOListLast</b> makes the last element of <i>vlist</i> the current item if <i>vlist</i> is not empty, and makes AFTER-ALL the current item otherwise. It returns the value of the new current item.</p>
<p><b>VistaIOListNext</b> makes the element after the current item of <i>vlist</i> the new current item, and returns the value of the new current item.</p>
<p><b>VistaIOListPrev</b> makes the element before the current item of <i>vlist</i> the new current item, and returns the value of the new current item.</p>
<p><b>VistaIOListCurr</b> returns the value of the current item of <i>vlist</i>.</p>
<p><b>VistaIOListAdd</b> adds <i>item</i> to <i>vlist</i> immediately after the current item if the current item is not AFTER-ALL. Otherwise, <i>item</i> is added to <i>vlist</i> immediately before AFTER-ALL. <b>VistaIOListAdd</b> makes <i>item</i> the new current item.</p>
<p><b>VistaIOListInsert</b> adds <i>item</i> to <i>vlist</i> immediately before the current item if the current item is not BEFORE-ALL. Otherwise, <i>item</i> is added to <i>vlist</i> immediately after BEFORE-ALL. <b>VistaIOListInsert</b> makes <i>item</i> the new current item.</p>
<p><b>VistaIOListAppend</b> adds <i>item</i> to <i>vlist</i> immediately before AFTER-ALL, and makes <i>item</i> the new current item.</p>
<p><b>VistaIOListPrepend</b> adds <i>item</i> to <i>vlist</i> immediately after BEFORE-ALL, and makes <i>item</i> the new current item.</p>
<p><b>VistaIOListRemove</b> returns <b>NULL</b> if the current item of <i>vlist</i> is either BEFORE-ALL or AFTER-ALL. Otherwise, <b>VistaIOListRemove</b> removes the current item from <i>vlist</i>, returns the value of the element being removed, and makes the element after the original current item the new current item.</p>
<p><b>VistaIOListConcat</b> concatenates <i>vlist2</i> to the end of <i>vlist1</i>. If the current item of <i>vlist1</i> is AFTER-ALL, then <b>VistaIOListConcat</b> will make the element after BEFORE-ALL of <i>vlist2</i> the current item of the concatenated list; otherwise, the current item of <i>vlist1</i> will become the current item of the concatenated list. The concatenated list will be stored in <i>vlist1</i>, and <i>vlist2</i> will cease to exist after the concatenation.</p>
<p><b>VistaIOListDestroy</b> frees all the storage area occupied by <i>vlist</i>, including the storage area occupied by the opaque data objects pointed to by the elements of <i>vlist</i>. <i>item_free</i> is a pointer to a function that knows how to free an opaque data object. <i>item_free</i> must have the following prototype:</p>
<p><b>void </b><i>item_free</i><b> (VistaIOPointer </b><i>opaque_object</i><b>)</b><i></i></p><p><i></i>where <i>opaque_object</i> is the object to be freed.</p><p><b>VistaIOListTrim</b> removes the last element of <i>vlist</i>, returns the value of the element being removed, and makes the new last element the current item (by calling <b>VistaIOListLast</b>) if <i>vlist</i> is not empty. Otherwise, <b>VistaIOListTrim</b> makes AFTER-ALL the current item and returns <b>NULL</b>.</p>
<p><b>VistaIOListSearch</b> searches for the first occurrence (starting from the current item) of an element <i>e</i> in <i>vlist</i> such that a call to (*<i>comp</i>)(<i>e</i>, <i>comp_arg</i>) returns a non-zero value. If such an element exists, <b>VistaIOListSearch</b> makes that element the current item and returns the value of that element. Otherwise, <b>VistaIOListSearch</b> makes AFTER-ALL the current item and returns <b>NULL</b>.</p>
<p><b>VistaIOListGetCurr</b> returns an opaque pointer denoting the current item. This pointer is only intended for use in a subsequent invocation of <b>VistaIOListSetCurr</b>.</p>
<p><b>VistaIOListSetCurr</b> sets the identity of the current item using a value previously supplied by <b>VistaIOListGetCurr</b>. Care must be taken to ensure that this isn't an item that has been removed from the list since <b>VistaIOListGetCurr</b> was used.</p>  <h2>AUTHOR</h2>
<p>Daniel Ko &lt;ko@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p>
