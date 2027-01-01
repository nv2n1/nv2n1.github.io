---
title: "pmemobj_root_construct(3)"
name: "pmemobj_root_construct"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemobj_root_construct/"
description: "pmemobj_root(), pmemobj_root_construct() POBJ_ROOT(), pmemobj_root_size() – root object management"
---

<p><b>pmemobj_root</b>(), <b>pmemobj_root_construct</b>() <b>POBJ_ROOT</b>(), <b>pmemobj_root_size</b>() - root object management</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
PMEMoid pmemobj_root(PMEMobjpool *pop, size_t size);
PMEMoid pmemobj_root_construct(PMEMobjpool *pop, size_t size,
    pmemobj_constr constructor, void *arg);
POBJ_ROOT(PMEMobjpool *pop, TYPE)
size_t pmemobj_root_size(PMEMobjpool *pop);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The root object of a persistent memory pool is an entry point for all other persistent objects allocated using the <b>libpmemobj</b> API. In other words, every object stored in the persistent memory pool has the root object at the end of its reference path. It may be assumed that for each persistent memory pool the root object always exists, and there is exactly one root object in each pool.</p>
<p>The <b>pmemobj_root</b>() function creates or resizes the root object for the persistent memory pool <i>pop</i>. If this is the first call to <b>pmemobj_root</b>(), the requested <i>size</i> is greater than zero and the root object does not exist, it is implicitly allocated in a thread-safe manner, so the function may be called by more than one thread simultaneously (as long as all threads use the identical <i>size</i> value). The size of the root object is guaranteed to be not less than the requested <i>size</i>. If the requested size is larger than the current size, the root object is automatically resized. In such case, the old data is preserved and the extra space is zeroed. If the requested size is equal to or smaller than the current size, the root object remains unchanged. If the requested <i>size</i> is equal to zero, the root object is not allocated.</p>
<p><b>pmemobj_root_construct</b>() performs the same actions as <b>pmemobj_root</b>(), but instead of zeroing the newly allocated object a <i>constructor</i> function is called to initialize the object. The constructor is also called on reallocations.</p>
<p>The <b>POBJ_ROOT</b>() macro works the same way as the <b>pmemobj_root</b>() function except it returns a typed <i>OID</i> value.</p>
<p>The <b>pmemobj_root_size</b>() function returns the current size of the root object associated with the persistent memory pool <i>pop</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon success, <b>pmemobj_root</b>() returns a handle to the root object associated with the persistent memory pool <i>pop</i>. The same root object handle is returned in all the threads. If the requested object size is larger than the maximum allocation size supported for the pool, or if there is not enough free space in the pool to satisfy a reallocation request, <b>pmemobj_root</b>() returns <b>OID_NULL</b> and sets <i>errno</i> to ENOMEM. If the <i>size</i> was equal to zero and the root object has not been allocated, <b>pmemobj_root</b>() returns <b>OID_NULL</b> and sets <i>errno</i> to EINVAL.</p>
<p>If the <b>pmemobj_root_construct</b>() constructor fails, the allocation is canceled, <b>pmemobj_root_construct</b>() returns <i>OID_NULL</i>, and <i>errno</i> is set to <b>ECANCELED</b>. <b>pmemobj_root_size</b>() can be used in the constructor to check whether this is the first call to the constructor.</p>
<p><b>POBJ_ROOT</b>() returns a typed <i>OID</i> of type <i>TYPE</i> instead of the <i>PMEMoid</i> returned by <b>pmemobj_root</b>().</p>
<p>The <b>pmemobj_root_size</b>() function returns the current size of the root object associated with the persistent memory pool <i>pop</i>. The returned size is the largest value requested by any of the earlier <b>pmemobj_root</b>() calls. If the root object has not been allocated yet, <b>pmemobj_root_size</b>() returns 0.</p> <h2>SEE ALSO</h2>
<p><b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
