---
title: "pobj_list_move_element_before(3)"
name: "pobj_list_move_element_before"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pobj_list_move_element_before/"
description: "POBJ_LIST_HEAD(), POBJ_LIST_ENTRY(), POBJ_LIST_FIRST(), POBJ_LIST_LAST(), POBJ_LIST_EMPTY(), POBJ_LIST_NEXT(), POBJ_LIST_PREV(),"
---

<p><b>POBJ_LIST_HEAD</b>(), <b>POBJ_LIST_ENTRY</b>(), <b>POBJ_LIST_FIRST</b>(), <b>POBJ_LIST_LAST</b>(), <b>POBJ_LIST_EMPTY</b>(), <b>POBJ_LIST_NEXT</b>(), <b>POBJ_LIST_PREV</b>(),</p>
<p><b>POBJ_LIST_FOREACH</b>(), <b>POBJ_LIST_FOREACH_REVERSE</b>(),</p>
<p><b>POBJ_LIST_INSERT_HEAD</b>(), <b>POBJ_LIST_INSERT_TAIL</b>(), <b>POBJ_LIST_INSERT_AFTER</b>(), <b>POBJ_LIST_INSERT_BEFORE</b>(), <b>POBJ_LIST_INSERT_NEW_HEAD</b>(), <b>POBJ_LIST_INSERT_NEW_TAIL</b>(), <b>POBJ_LIST_INSERT_NEW_AFTER</b>(), <b>POBJ_LIST_INSERT_NEW_BEFORE</b>(),</p>
<p><b>POBJ_LIST_REMOVE</b>(), <b>POBJ_LIST_REMOVE_FREE</b>(),</p>
<p><b>POBJ_LIST_MOVE_ELEMENT_HEAD</b>(), <b>POBJ_LIST_MOVE_ELEMENT_TAIL</b>(), <b>POBJ_LIST_MOVE_ELEMENT_AFTER</b>(), <b>POBJ_LIST_MOVE_ELEMENT_BEFORE</b>() - type-safe non-transactional persistent atomic lists</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
POBJ_LIST_HEAD(HEADNAME, TYPE)
POBJ_LIST_ENTRY(TYPE)
POBJ_LIST_FIRST(POBJ_LIST_HEAD *head)
POBJ_LIST_LAST(POBJ_LIST_HEAD *head, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_EMPTY(POBJ_LIST_HEAD *head)
POBJ_LIST_NEXT(TOID elm, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_PREV(TOID elm, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_FOREACH(TOID var, POBJ_LIST_HEAD *head, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_FOREACH_REVERSE(TOID var, POBJ_LIST_HEAD *head, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_INSERT_HEAD(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    TOID elm, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_INSERT_TAIL(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    TOID elm, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_INSERT_AFTER(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    TOID listelm, TOID elm, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_INSERT_BEFORE(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    TOID listelm, TOID elm, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_INSERT_NEW_HEAD(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    POBJ_LIST_ENTRY FIELD, size_t size,
    pmemobj_constr constructor, void *arg)
POBJ_LIST_INSERT_NEW_TAIL(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    POBJ_LIST_ENTRY FIELD, size_t size,
    pmemobj_constr constructor, void *arg)
POBJ_LIST_INSERT_NEW_AFTER(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    TOID listelm, POBJ_LIST_ENTRY FIELD, size_t size,
    pmemobj_constr constructor, void *arg)
POBJ_LIST_INSERT_NEW_BEFORE(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    TOID listelm, POBJ_LIST_ENTRY FIELD, size_t size,
    pmemobj_constr constructor, void *arg)
POBJ_LIST_REMOVE(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    TOID elm, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_REMOVE_FREE(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    TOID elm, POBJ_LIST_ENTRY FIELD)
POBJ_LIST_MOVE_ELEMENT_HEAD(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    POBJ_LIST_HEAD *head_new, TOID elm, POBJ_LIST_ENTRY FIELD,
    POBJ_LIST_ENTRY field_new)
POBJ_LIST_MOVE_ELEMENT_TAIL(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    POBJ_LIST_HEAD *head_new, TOID elm, POBJ_LIST_ENTRY FIELD,
    POBJ_LIST_ENTRY field_new)
POBJ_LIST_MOVE_ELEMENT_AFTER(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    POBJ_LIST_HEAD *head_new, TOID listelm, TOID elm,
    POBJ_LIST_ENTRY FIELD, POBJ_LIST_ENTRY field_new)
POBJ_LIST_MOVE_ELEMENT_BEFORE(PMEMobjpool *pop, POBJ_LIST_HEAD *head,
    POBJ_LIST_HEAD *head_new, TOID listelm, TOID elm,
    POBJ_LIST_ENTRY FIELD, POBJ_LIST_ENTRY field_new)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The following macros define and operate on a type-safe persistent atomic circular doubly linked list data structure that consist of a set of persistent objects of a well-known type. Unlike the functions described in the previous section, these macros provide type enforcement by requiring declaration of type of the objects stored in given list, and not allowing mixing objects of different types in a single list.</p>
<p>The functionality and semantics of those macros is similar to circular queues defined in <b><a href="/docs/linux/man/3-queue/">queue</a></b>(3).</p>
<p>The majority of the macros must specify the handle to the memory pool <i>pop</i> and the name of the <i>field</i> in the user-defined structure, which must be of type <i>POBJ_LIST_ENTRY</i> and is used to connect the elements in the list.</p>
<p>A list is headed by a structure defined by the <b>POBJ_LIST_HEAD</b>() macro. This structure contains an object handle of the first element on the list. The elements are doubly linked so that an arbitrary element can be removed without a need to traverse the list. New elements can be added to the list before or after an existing element, at the head of the list, or at the end of the list. A list may be traversed in either direction. A <i>POBJ_LIST_HEAD</i> structure is declared as follows:</p>
<dl> 
 
<dd> <pre>#define POBJ_LIST_HEAD(HEADNAME, TYPE)
struct HEADNAME
{
    TOID(TYPE) pe_first;
    PMEMmutex lock;
};
    </pre> </dd>
</dl>
<p>In the macro definitions, <i>TYPE</i> is the name of a user-defined structure, that must contain a field of type <i>POBJ_LIST_ENTRY</i>. The argument <i>HEADNAME</i> is the name of a user-defined structure that must be declared using the macro <i>POBJ_LIST_HEAD</i>. See the examples below for further explanation of how these macros are used.</p>
<p>The macro <i>POBJ_LIST_ENTRY</i> declares a structure that connects the elements in the list.</p>
<dl> 
 
<dd> <pre>#define POBJ_LIST_ENTRY(TYPE)
struct
{
    TOID(TYPE) pe_next;
    TOID(TYPE) pe_prev;
};
    </pre> </dd>
</dl>
<p>The macro <b>POBJ_LIST_FIRST</b>() returns the first element on the list referenced by <i>head</i>. If the list is empty <b>OID_NULL</b> is returned.</p>
<p>The macro <b>POBJ_LIST_LAST</b>() returns the last element on the list referenced by <i>head</i>. If the list is empty <b>OID_NULL</b> is returned.</p>
<p>The macro <b>POBJ_LIST_EMPTY</b>() evaluates to 1 if the list referenced by <i>head</i> is empty. Otherwise, 0 is returned.</p>
<p>The macro <b>POBJ_LIST_NEXT</b>() returns the element next to the element <i>elm</i>.</p>
<p>The macro <b>POBJ_LIST_PREV</b>() returns the element preceding the element <i>elm</i>.</p>
<p>The macro <b>POBJ_LIST_FOREACH</b>() traverses the list referenced by <i>head</i> assigning a handle to each element in turn to <i>var</i> variable.</p>
<p>The macro <b>POBJ_LIST_FOREACH_REVERSE</b>() traverses the list referenced by <i>head</i> in reverse order, assigning a handle to each element in turn to <i>var</i> variable. The <i>field</i> argument is the name of the field of type <i>POBJ_LIST_ENTRY</i> in the element structure.</p>
<p>The macro <b>POBJ_LIST_INSERT_HEAD</b>() inserts the element <i>elm</i> at the head of the list referenced by <i>head</i>.</p>
<p>The macro <b>POBJ_LIST_INSERT_TAIL</b>() inserts the element <i>elm</i> at the end of the list referenced by <i>head</i>.</p>
<p>The macro <b>POBJ_LIST_INSERT_AFTER</b>() inserts the element <i>elm</i> into the list referenced by <i>head</i> after the element <i>listelm</i>. If <i>listelm</i> value is <b>TOID_NULL</b>, the object is inserted at the end of the list.</p>
<p>The macro <b>POBJ_LIST_INSERT_BEFORE</b>() inserts the element <i>elm</i> into the list referenced by <i>head</i> before the element <i>listelm</i>. If <i>listelm</i> value is <b>TOID_NULL</b>, the object is inserted at the head of the list.</p>
<p>The macro <b>POBJ_LIST_INSERT_NEW_HEAD</b>() atomically allocates a new object of size <i>size</i> and inserts it at the head of the list referenced by <i>head</i>. The newly allocated object is also added to the internal object container associated with a type number which is retrieved from the typed <i>OID</i> of the first element on list.</p>
<p>The macro <b>POBJ_LIST_INSERT_NEW_TAIL</b>() atomically allocates a new object of size <i>size</i> and inserts it at the tail of the list referenced by <i>head</i>. The newly allocated object is also added to the internal object container associated with a type number which is retrieved from the typed <i>OID</i> of the first element on list.</p>
<p>The macro <b>POBJ_LIST_INSERT_NEW_AFTER</b>() atomically allocates a new object of size <i>size</i> and inserts it into the list referenced by <i>head</i> after the element <i>listelm</i>. If <i>listelm</i> value is <b>TOID_NULL</b>, the object is inserted at the end of the list. The newly allocated object is also added to the internal object container associated with with a type number which is retrieved from the typed <i>OID</i> of the first element on list.</p>
<p>The macro <b>POBJ_LIST_INSERT_NEW_BEFORE</b>() atomically allocates a new object of size <i>size</i> and inserts it into the list referenced by <i>head</i> before the element <i>listelm</i>. If <i>listelm</i> value is <b>TOID_NULL</b>, the object is inserted at the head of the list. The newly allocated object is also added to the internal object container associated with with a type number which is retrieved from the typed <i>OID</i> of the first element on list.</p>
<p>The macro <b>POBJ_LIST_REMOVE</b>() removes the element <i>elm</i> from the list referenced by <i>head</i>.</p>
<p>The macro <b>POBJ_LIST_REMOVE_FREE</b>() removes the element <i>elm</i> from the list referenced by <i>head</i> and frees the memory space represented by this element.</p>
<p>The macro <b>POBJ_LIST_MOVE_ELEMENT_HEAD</b>() moves the element <i>elm</i> from the list referenced by <i>head</i> to the head of the list <i>head_new</i>. The <i>field</i> and <i>field_new</i> arguments are the names of the fields of type <i>POBJ_LIST_ENTRY</i> in the element structure that are used to connect the elements in both lists.</p>
<p>The macro <b>POBJ_LIST_MOVE_ELEMENT_TAIL</b>() moves the element <i>elm</i> from the list referenced by <i>head</i> to the end of the list <i>head_new</i>. The <i>field</i> and <i>field_new</i> arguments are the names of the fields of type <i>POBJ_LIST_ENTRY</i> in the element structure that are used to connect the elements in both lists.</p>
<p>The macro <b>POBJ_LIST_MOVE_ELEMENT_AFTER</b>() atomically removes the element <i>elm</i> from the list referenced by <i>head</i> and inserts it into the list referenced by <i>head_new</i> after the element <i>listelm</i>. If <i>listelm</i> value is <i>TOID_NULL</i>, the object is inserted at the end of the list. The <i>field</i> and <i>field_new</i> arguments are the names of the fields of type <i>POBJ_LIST_ENTRY</i> in the element structure that are used to connect the elements in both lists.</p>
<p>The macro <b>POBJ_LIST_MOVE_ELEMENT_BEFORE</b>() atomically removes the element <i>elm</i> from the list referenced by <i>head</i> and inserts it into the list referenced by <i>head_new</i> before the element <i>listelm</i>. If <i>listelm</i> value is <b>TOID_NULL</b>, the object is inserted at the head of the list. The <i>field</i> and <i>field_new</i> arguments are the names of the fields of type <i>POBJ_LIST_ENTRY</i> in the element structure that are used to connect the elements in both lists.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-queue/">queue</a></b>(3), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
