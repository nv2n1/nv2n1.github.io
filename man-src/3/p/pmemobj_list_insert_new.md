---
title: "pmemobj_list_insert_new(3)"
name: "pmemobj_list_insert_new"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemobj_list_insert_new/"
description: "pmemobj_list_insert(), pmemobj_list_insert_new(), pmemobj_list_move(), pmemobj_list_remove() – non-transactional persistent atomic lists functions"
---

<p><b>pmemobj_list_insert</b>(), <b>pmemobj_list_insert_new</b>(), <b>pmemobj_list_move</b>(), <b>pmemobj_list_remove</b>() - non-transactional persistent atomic lists functions</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
int pmemobj_list_insert(PMEMobjpool *pop, size_t pe_offset, void *head,
    PMEMoid dest, int before, PMEMoid oid);
PMEMoid pmemobj_list_insert_new(PMEMobjpool *pop, size_t pe_offset,
    void *head, PMEMoid dest, int before, size_t size,
    uint64_t type_num, pmemobj_constr constructor, void arg);
int pmemobj_list_move(PMEMobjpool *pop,
    size_t pe_old_offset, void *head_old,
    size_t pe_new_offset, void *head_new,
    PMEMoid dest, int before, PMEMoid oid);
int pmemobj_list_remove(PMEMobjpool *pop, size_t pe_offset,
    void *head, PMEMoid oid, int free);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>In addition to the container operations on internal object collections described in <b>pmemobj_first</b>(3), <b>libpmemobj</b>(7) provides a mechanism for organizing persistent objects in user-defined, persistent, atomic, circular, doubly-linked lists. All the routines and macros operating on the persistent lists provide atomicity with respect to any power-fail interruptions. If any of those operations is torn by program failure or system crash, on recovery they are guaranteed to be entirely completed or discarded, leaving the lists, persistent memory heap and internal object containers in a consistent state.</p>
<p>The persistent atomic circular doubly linked lists support the following functionality:</p>
<dl> 
<dt>•</dt> 
<dd>Insertion of an object at the head of the list, or at the end of the list.</dd> 
<dt>•</dt> 
<dd>Insertion of an object before or after any element in the list.</dd> 
<dt>•</dt> 
<dd>Atomic allocation and insertion of a new object at the head of the list, or at the end of the list.</dd> 
<dt>•</dt> 
<dd>Atomic allocation and insertion of a new object before or after any element in the list.</dd> 
<dt>•</dt> 
<dd>Atomic moving of an element from one list to the specific location on another list.</dd> 
<dt>•</dt> 
<dd>Removal of any object in the list.</dd> 
<dt>•</dt> 
<dd>Atomic removal and freeing of any object in the list.</dd> 
<dt>•</dt> 
<dd>Forward or backward traversal through the list.</dd>
</dl>
<p>A list is headed by a <i>list_head</i> structure containing the object handle of the first element on the list. The elements are doubly linked so that an arbitrary element can be removed without the need to traverse the list. New elements can be added to the list before or after an existing element, at the head of the list, or at the tail of the list. A list may be traversed in either direction.</p>
<p>The user-defined structure of each element must contain a field of type <i>list_entry</i> that holds the object handles to the previous and next element on the list. Both the <i>list_head</i> and the <i>list_entry</i> structures are declared in <b>&lt;libpmemobj.h&gt;</b>.</p>
<p>The functions below are intended to be used outside transactions - transactional variants are described in manpages to functions mentioned at <b>TRANSACTIONAL OBJECT MANIPULATION</b> in <b>libpmemobj</b>(7). Note that operations performed using this non-transactional API are independent from their transactional counterparts. If any non-transactional allocations or list manipulations are performed within an open transaction, the changes will not be rolled back if such a transaction is aborted or interrupted.</p>
<p>The list insertion and move functions use a common set of arguments to define where an object will be inserted into the list. <i>dest</i> identifies the element before or after which the object will be inserted, or, if <i>dest</i> is <b>OID_NULL</b>, indicates that the object should be inserted at the head or tail of the list. <i>before</i> determines where the object will be inserted:</p>
<dl> 
<dt>•</dt> 
<dd><b>POBJ_LIST_DEST_BEFORE</b> - insert the element before the existing element <i>dest</i></dd> 
<dt>•</dt> 
<dd><b>POBJ_LIST_DEST_AFTER</b> - insert the element after the existing element <i>dest</i></dd> 
<dt>•</dt> 
<dd><b>POBJ_LIST_DEST_HEAD</b> - when <i>dest</i> is <b>OID_NULL</b>, insert the element at the head of the list</dd> 
<dt>•</dt> 
<dd><b>POBJ_LIST_DEST_TAIL</b> - when <i>dest</i> is <b>OID_NULL</b>, insert the element at the tail of the list</dd>
</dl> <p>NOTE: Earlier versions of <b>libpmemobj</b>(7) do not define <b>POBJ_LIST_DEST_BEFORE</b> and <b>POBJ_LIST_DEST_AFTER</b>. Use 1 for before, and 0 for after.</p> <p>The <b>pmemobj_list_insert</b>() function inserts the element represented by object handle <i>oid</i> into the list referenced by <i>head</i>, at the location specified by <i>dest</i> and <i>before</i> as described above. <i>pe_offset</i> specifies the offset of the structure that connects the elements in the list. All the handles <i>head</i>, <i>dest</i> and <i>oid</i> must point to objects allocated from memory pool <i>pop</i>. <i>head</i> and <i>oid</i> cannot be <b>OID_NULL</b>.</p>
<p>The <b>pmemobj_list_insert_new</b>() function atomically allocates a new object of given <i>size</i> and type <i>type_num</i> and inserts it into the list referenced by <i>head</i> at the location specified by <i>dest</i> and <i>before</i> as described above. <i>pe_offset</i> specifies the offset of the structure that connects the elements in the list. The handles <i>head</i> and <i>dest</i> must point to objects allocated from memory pool <i>pop</i>. Before returning, <b>pmemobj_list_insert_new</b>() calls the <i>constructor</i> function, passing the pool handle <i>pop</i>, the pointer to the newly allocated object <i>ptr</i>, and the <i>arg</i> argument. It is guaranteed that the allocated object is either properly initialized or, if the allocation is interrupted before the constructor completes, the memory space reserved for the object is reclaimed. <i>head</i> cannot be <b>OID_NULL</b>. The allocated object is also added to the internal container associated with <i>type_num</i>, as described in <b>POBJ_FOREACH</b>(3).</p>
<p>The <b>pmemobj_list_move</b>() function moves the object represented by object handle <i>oid</i> from the list referenced by <i>head_old</i> to the list referenced by <i>head_new</i>, inserting it at the location specified by <i>dest</i> and <i>before</i> as described above. <i>pe_old_offset</i> and <i>pe_new_offset</i> specify the offsets of the structures that connect the elements in the old and new lists, respectively. All the handles <i>head_old</i>, <i>head_new</i>, <i>dest</i> and <i>oid</i> must point to objects allocated from memory pool <i>pop</i>. <i>head_old</i>, <i>head_new</i> and <i>oid</i> cannot be <b>OID_NULL</b>.</p>
<p>The <b>pmemobj_list_remove</b>() function removes the object represented by object handle <i>oid</i> from the list referenced by <i>head</i>. If <i>free</i> is set, it also removes the object from the internal object container and frees the associated memory space. <i>pe_offset</i> specifies the offset of the structure that connects the elements in the list. Both <i>head</i> and <i>oid</i> must point to objects allocated from memory pool <i>pop</i> and cannot be <b>OID_NULL</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pmemobj_list_insert</b>(), <b>pmemobj_list_remove</b>() and <b>pmemobj_list_move</b>() return 0. On error, they return -1 and set <i>errno</i> appropriately.</p>
<p>On success, <b>pmemobj_list_insert_new</b>() returns a handle to the newly allocated object. If the constructor returns a non-zero value, the allocation is canceled, -1 is returned, and <i>errno</i> is set to <b>ECANCELED</b>. On other errors, <b>OID_NULL</b> is returned and <i>errno</i> is set appropriately.</p> <h2>SEE ALSO</h2>
<p><b>pmemobj_first</b>(3), <b>POBJ_FOREACH</b>(3), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
