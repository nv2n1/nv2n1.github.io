---
title: "pmemobj_tx_xpublish(3)"
name: "pmemobj_tx_xpublish"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemobj_tx_xpublish/"
description: "pmemobj_tx_xpublish – Delayed atomicity actions (EXPERIMENTAL)"
---

<p><b>pmemobj_reserve</b>(), <b>pmemobj_xreserve</b>(), <b>pmemobj_defer_free</b>(), <b>pmemobj_set_value</b>(), <b>pmemobj_publish</b>(), <b>pmemobj_tx_publish</b>(), <b>pmemobj_tx_xpublish</b>(), <b>pmemobj_cancel</b>(), <b>POBJ_RESERVE_NEW</b>(), <b>POBJ_RESERVE_ALLOC</b>(), <b>POBJ_XRESERVE_NEW</b>(),<b>POBJ_XRESERVE_ALLOC</b>() - Delayed atomicity actions (EXPERIMENTAL)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
PMEMoid pmemobj_reserve(PMEMobjpool *pop, struct pobj_action *act,
    size_t size, uint64_t type_num); (EXPERIMENTAL)
PMEMoid pmemobj_xreserve(PMEMobjpool *pop, struct pobj_action *act,
    size_t size, uint64_t type_num, uint64_t flags); (EXPERIMENTAL)
void pmemobj_defer_free(PMEMobjpool *pop, PMEMoid oid, struct pobj_action *act);
void pmemobj_set_value(PMEMobjpool *pop, struct pobj_action *act,
    uint64_t *ptr, uint64_t value); (EXPERIMENTAL)
int pmemobj_publish(PMEMobjpool *pop, struct pobj_action *actv,
    size_t actvcnt); (EXPERIMENTAL)
int pmemobj_tx_publish(struct pobj_action *actv, size_t actvcnt); (EXPERIMENTAL)
int pmemobj_tx_xpublish(struct pobj_action *actv, size_t actvcnt, uint64_t flags); (EXPERIMENTAL)
void pmemobj_cancel(PMEMobjpool *pop, struct pobj_action *actv,
    size_t actvcnt); (EXPERIMENTAL)
POBJ_RESERVE_NEW(pop, t, act) (EXPERIMENTAL)
POBJ_RESERVE_ALLOC(pop, t, size, act) (EXPERIMENTAL)
POBJ_XRESERVE_NEW(pop, t, act, flags) (EXPERIMENTAL)
POBJ_XRESERVE_ALLOC(pop, t, size, act, flags) (EXPERIMENTAL)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>All of the functions described so far have an immediate effect on the persistent state of the pool, and as such, the cost of maintaining fail-safety is paid outright and, most importantly, in the calling thread. This behavior makes implementing algorithms involving relaxed consistency guarantees difficult, if not outright impossible.</p>
<p>The following set of functions introduce a mechanism that allows one to delay the persistent publication of a set of prepared actions to an arbitrary moment in time of the execution of a program.</p>
<p>The publication is fail-safe atomic in the scope of the entire collection of actions. If a program exits without publishing the actions, or the actions are canceled, any resources reserved by those actions are released and placed back in the pool.</p>
<p>A single action is represented by a single struct pobj_action. Functions that create actions take that structure by pointer, whereas functions that publish actions take array of actions and the size of the array. The actions can be created, and published, from different threads. When creating actions, the <i>act</i> argument must be non-NULL and point to a struct pobj_action, the structure will be populated by the function and must not be modified or deallocated until after publishing.</p>
<p>The <b>pmemobj_reserve</b>() functions performs a transient reservation of an object. Behaves similarly to <b>pmemobj_alloc</b>(3), but performs no modification to the persistent state. The object returned by this function can be freely modified without worrying about fail-safe atomicity until the object has been published. Any modifications of the object must be manually persisted, just like in the case of the atomic API.</p>
<p><b>pmemobj_xreserve</b>() is equivalent to <b>pmemobj_reserve</b>(), but with an additional <i>flags</i> argument that is a bitmask of the following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>POBJ_XALLOC_ZERO</b> - zero the allocated object (and persist it)</dd> 
<dt>•</dt> 
<dd><b>POBJ_CLASS_ID(class_id)</b> - allocate an object from the allocation class <i>class_id</i>. The class id cannot be 0.</dd> 
<dt>•</dt> 
<dd><b>POBJ_ARENA_ID(arena_id)</b> - allocate an object from the arena specified by <i>arena_id</i>. The arena must exist, otherwise, the behavior is undefined. If <i>arena_id</i> is equal 0, then arena assigned to the current thread will be used.</dd>
</dl>
<p><b>pmemobj_defer_free</b>() function creates a deferred free action, meaning that the provided object will be freed when the action is published. Calling this function with a NULL OID is invalid and causes undefined behavior.</p>
<p>The <b>pmemobj_set_value</b> function prepares an action that, once published, will modify the memory location pointed to by <i>ptr</i> to <i>value</i>.</p>
<p>The <b>pmemobj_publish</b> function publishes the provided set of actions. The publication is fail-safe atomic. Once done, the persistent state will reflect the changes contained in the actions.</p>
<p>The <b>pmemobj_tx_publish</b> function moves the provided actions to the scope of the transaction in which it is called. Only object reservations are supported in transactional publish. Once done, the reserved objects will follow normal transactional semantics. Can only be called during <i>TX_STAGE_WORK</i>.</p>
<p>The <b>pmemobj_tx_xpublish</b>() function behaves exactly the same as <b>pmemobj_tx_publish</b>() when <i>flags</i> equals zero. <i>flags</i> is a bitmask of the following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>POBJ_XPUBLISH_NO_ABORT</b> - if the function does not end successfully, do not abort the transaction.</dd>
</dl>
<p>The <b>pmemobj_cancel</b> function releases any resources held by the provided set of actions and invalidates all actions.</p>
<p>The <b>POBJ_RESERVE_NEW</b> macro is a typed variant of <b>pmemobj_reserve</b>. The size of the reservation is determined from the provided type <i>t</i>.</p>
<p>The <b>POBJ_RESERVE_ALLOC</b> macro is a typed variant of <b>pmemobj_reserve</b>. The <i>size</i> of the reservation is user-provided.</p>
<p>The <b>POBJ_XRESERVE_NEW</b> and the <b>POBJ_XRESERVE_ALLOC</b> macros are equivalent to <b>POBJ_RESERVE_NEW</b> and the <b>POBJ_RESERVE_ALLOC</b>, but with an additional <i>flags</i> argument defined for <b>pmemobj_xreserve</b>().</p> <h2>EXAMPLES</h2>
<p>The following code shows atomic append of two objects into a singly linked list.</p>
<dl> 
 
<dd> <pre>struct list_node {
    int value;
    PMEMoid next;
};
/* statically allocate the array of actions */
struct pobj_action actv[4];
/* reserve, populate and persist the first object */
PMEMoid tail = pmemobj_reserve(pop, &amp;actv[0], sizeof(struct list_node), 0);
if (TOID_IS_NULL(tail))
    return -1;
D_RW(tail)-&gt;value = 1;
D_RW(tail)-&gt;next = OID_NULL;
pmemobj_persist(pop, D_RW(tail), sizeof(struct list_node));
/* reserve, populate and persist the second object */
PMEMoid head = pmemobj_reserve(pop, &amp;actv[1], sizeof(struct list_node), 0);
if (TOID_IS_NULL(head))
    return -1;
D_RW(head)-&gt;value = 2;
D_RW(head)-&gt;next = tail;
pmemobj_persist(pop, D_RW(head), sizeof(struct list_node));
/* create actions to set the PMEMoid to the new values */
pmemobj_set_value(pop, &amp;actv[2], &amp;D_RO(root)-&gt;head.pool_uuid_lo, head.pool_uuid_lo);
pmemobj_set_value(pop, &amp;actv[3], &amp;D_RO(root)-&gt;head.off, head.off);
/* atomically publish the above actions */
pmemobj_publish(pop, actv, 4);
    </pre> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>pmemobj_reserve</b>() functions return a handle to the newly reserved object. Otherwise an <i>OID_NULL</i> is returned.</p>
<p>On success, <b>pmemobj_tx_publish</b>() returns 0. Otherwise, the transaction is aborted, the stage is changed to <i>TX_STAGE_ONABORT</i> and <i>errno</i> is set appropriately.</p>
<p>On success, <b>pmemobj_tx_xpublish</b>() returns 0. Otherwise, the error number is returned, <b>errno</b> is set and when flags do not contain <b>POBJ_XPUBLISH_NO_ABORT</b>, the transaction is aborted.</p>
<p>On success, <b>pmemobj_publish</b>() returns 0. Otherwise, returns -1 and <i>errno</i> is set appropriately.</p> <h2>SEE ALSO</h2>
<p><b>pmemobj_alloc</b>(3), <b>pmemobj_tx_alloc</b>(3), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
