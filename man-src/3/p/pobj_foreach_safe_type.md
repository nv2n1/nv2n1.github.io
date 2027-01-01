---
title: "pobj_foreach_safe_type(3)"
name: "pobj_foreach_safe_type"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pobj_foreach_safe_type/"
description: "pmemobj_first(), pmemobj_next(), POBJ_FIRST(), POBJ_FIRST_TYPE_NUM(), POBJ_NEXT(), POBJ_NEXT_TYPE_NUM(), POBJ_FOREACH(), POBJ_FOREACH_SAFE(), POBJ_FOREACH_TYPE(), POBJ_FOREACH_SAFE_TYPE() – pmemobj container operations"
---

<p><b>pmemobj_first</b>(), <b>pmemobj_next</b>(), <b>POBJ_FIRST</b>(), <b>POBJ_FIRST_TYPE_NUM</b>(), <b>POBJ_NEXT</b>(), <b>POBJ_NEXT_TYPE_NUM</b>(), <b>POBJ_FOREACH</b>(), <b>POBJ_FOREACH_SAFE</b>(), <b>POBJ_FOREACH_TYPE</b>(), <b>POBJ_FOREACH_SAFE_TYPE</b>() - pmemobj container operations</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
PMEMoid pmemobj_first(PMEMobjpool *pop);
PMEMoid pmemobj_next(PMEMoid oid);
POBJ_FIRST(PMEMobjpool *pop, TYPE)
POBJ_FIRST_TYPE_NUM(PMEMobjpool *pop, uint64_t type_num)
POBJ_NEXT(TOID oid)
POBJ_NEXT_TYPE_NUM(PMEMoid oid)
POBJ_FOREACH(PMEMobjpool *pop, PMEMoid varoid)
POBJ_FOREACH_SAFE(PMEMobjpool *pop, PMEMoid varoid, PMEMoid nvaroid)
POBJ_FOREACH_TYPE(PMEMobjpool *pop, TOID var)
POBJ_FOREACH_SAFE_TYPE(PMEMobjpool *pop, TOID var, TOID nvar)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>libpmemobj</b>(7) container operations provide a mechanism that allows iteration through the internal object collection, either looking for a specific object, or performing a specific operation on each object of a given type. Software should not make any assumptions about the order of the objects in the internal object containers.</p>
<p>The <b>pmemobj_first</b>() function returns the first object from the pool.</p>
<p>The <b>POBJ_FIRST</b>() macro returns the first object from the pool of the type specified by <i>TYPE</i>.</p>
<p>The <b>POBJ_FIRST_TYPE_NUM</b>() macro returns the first object from the pool of the type specified by <i>type_num</i>.</p>
<p>The <b>pmemobj_next</b>() function returns the next object from the pool.</p>
<p>The <b>POBJ_NEXT</b>() macro returns the next object of the same type as the object referenced by <i>oid</i>.</p>
<p>The <b>POBJ_NEXT_TYPE_NUM</b>() macro returns the next object of the same type number as the object referenced by <i>oid</i>.</p>
<p>The following four macros provide a more convenient way to iterate through the internal collections, performing a specific operation on each object.</p>
<p>The <b>POBJ_FOREACH</b>() macro performs a specific operation on each allocated object stored in the persistent memory pool <i>pop</i>. It traverses the internal collection of all the objects, assigning a handle to each element in turn to <i>varoid</i>.</p>
<p>The <b>POBJ_FOREACH_TYPE</b>() macro performs a specific operation on each allocated object stored in the persistent memory pool <i>pop</i> that has the same type as <i>var</i>. It traverses the internal collection of all the objects of the specified type, assigning a handle to each element in turn to <i>var</i>.</p>
<p>The macros <b>POBJ_FOREACH_SAFE</b>() and <b>POBJ_FOREACH_SAFE_TYPE</b>() work in a similar fashion as <b>POBJ_FOREACH</b>() and <b>POBJ_FOREACH_TYPE</b>(), except that prior to performing the operation on the object, they preserve a handle to the next object in the collection by assigning it to <i>nvaroid</i> or <i>nvar</i>, respectively. This allows safe deletion of selected objects while iterating through the collection.</p> <h2>RETURN VALUE</h2>
<p><b>pmemobj_first</b>() returns the first object from the pool, or, if the pool is empty, <b>OID_NULL</b>.</p>
<p><b>pmemobj_next</b>() returns the next object from the pool. If the object referenced by <i>oid</i> is the last object in the collection, or if <i>oid</i> is <i>OID_NULL</i>, <b>pmemobj_next</b>() returns <b>OID_NULL</b>.</p> <h2>SEE ALSO</h2>
<p><b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
