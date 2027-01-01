---
title: "pmemobj_pool_by_ptr(3)"
name: "pmemobj_pool_by_ptr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemobj_pool_by_ptr/"
description: "pmemobj_pool_by_ptr – functions that allow mapping operations between object addresses, object handles, oids or type numbers"
---

<p><b>OID_IS_NULL</b>(), <b>OID_EQUALS</b>(), <b>pmemobj_direct</b>(), <b>pmemobj_oid</b>(), <b>pmemobj_type_num</b>(), <b>pmemobj_pool_by_oid</b>(), <b>pmemobj_pool_by_ptr</b>() - functions that allow mapping operations between object addresses, object handles, oids or type numbers</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
OID_IS_NULL(PMEMoid oid)
OID_EQUALS(PMEMoid lhs, PMEMoid rhs)
void *pmemobj_direct(PMEMoid oid);
PMEMoid pmemobj_oid(const void *addr);
uint64_t pmemobj_type_num(PMEMoid oid);
PMEMobjpool *pmemobj_pool_by_oid(PMEMoid oid);
PMEMobjpool *pmemobj_pool_by_ptr(const void *addr);
void *pmemobj_volatile(PMEMobjpool *pop, struct pmemvlt *vlt,
    size_t size, void *ptr,
    int (*constr)(void *ptr, void *arg), void *arg); (EXPERIMENTAL)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Each object stored in a persistent memory pool is represented by an object handle of type <i>PMEMoid</i>. In practice, such a handle is a unique Object IDentifier (<i>OID</i>) of global scope, which means that two objects from different pools will never have the same <i>OID</i>. The special <b>OID_NULL</b> macro defines a NULL-like handle that does not represent any object. The size of a single object is limited by <b>PMEMOBJ_MAX_ALLOC_SIZE</b>. Thus an allocation with a requested size greater than this value will fail.</p>
<p>An <i>OID</i> cannot be used as a direct pointer to an object. Each time the program attempts to read or write object data, it must obtain the current memory address of the object by converting its <i>OID</i> into a pointer.</p>
<p>In contrast to the memory address, the <i>OID</i> value for given object does not change during the life of an object (except for <i>realloc</i>), and remains valid after closing and reopening the pool. For this reason, if an object contains a reference to another persistent object, for example, to build some kind of a linked data structure, the reference must be an <i>OID</i> and not a memory address.</p>
<p><b>pmemobj_direct</b>() returns a pointer to the <i>PMEMoid</i> object with handle <i>oid</i>.</p>
<p><b>pmemobj_oid</b>() returns a <i>PMEMoid</i> handle to the object pointed to by <i>addr</i>.</p>
<p><b>pmemobj_type_num</b>() returns the type number of the <i>PMEMoid</i> object with handle <i>oid</i>.</p>
<p><b>pmemobj_pool_by_oid</b>() returns a <i>PMEMobjpool</i>* handle to the pool containing the <i>PMEMoid</i> object with handle <i>oid</i>.</p>
<p><b>pmemobj_pool_by_ptr</b>() returns a <i>PMEMobjpool</i>* handle to the pool containing the address <i>addr</i>.</p>
<p>At the time of allocation (or reallocation), each object may be assigned a number representing its type. Such a <i>type number</i> may be used to arrange the persistent objects based on their actual user-defined structure type, thus facilitating implementation of a simple run-time type safety mechanism. This also allows iterating through all the objects of a given type that are stored in the persistent memory pool. See <b>pmemobj_first</b>(3) for more information.</p>
<p>The <b>OID_IS_NULL</b>() macro checks if <i>PMEMoid</i> represents a NULL object.</p>
<p>The <b>OID_EQUALS</b>() macro compares two <i>PMEMoid</i> objects.</p>
<p>For special cases where volatile (transient) variables need to be stored on persistent memory, there’s a mechanism composed of <i>struct</i> <i>pmemvlt</i> type and <b>pmemobj_volatile()</b> function. To use it, the <i>struct pmemvlt</i> needs to be placed in the neighborhood of transient data region. The <i>PMEMvlt</i> macro can be used to construct such a region. The <i>struct pmemvlt</i> must be zeroed prior to use. This can be easily done in object constructor or in a transaction directly after an allocation. When the <b>pmemobj_volatile()</b> function is called on a <i>struct pmemvlt</i>, it will return the pointer to the data and it will ensure that the provided constructor function is called exactly once in the current instance of the pmemobj pool. The constructor is called with the <i>ptr</i> pointer to the data, and this function will return the same pointer if the constructor returns <i>0</i>, otherwise NULL is returned. The <i>size</i> argument must accurately describe the total size of the volatile memory region that will be accessed. Calling <b>pmemobj_volatile()</b> on the same region with different sizes is undefined behavior. For this mechanism to be effective, all accesses to transient variables must go through it, otherwise there’s a risk of the constructor not being called on the first load. Maintaining transient state on persistent memory is challenging due to difficulties with dynamic resources acquisition and subsequent resource release. For example, one needs to consider what happens with volatile state of an object which is being freed inside of a transaction, especially with regards to the possibility of an abort. It’s generally recommended to entirely separate the persistent and transient states, and when it’s not possible, to only store types which do not require lifecycle management (i.e., primitive types) inside of volatile regions.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmemobj_direct</b>() function returns a pointer to the object represented by <i>oid</i>. If <i>oid</i> is <b>OID_NULL</b>, <b>pmemobj_direct</b>() returns NULL.</p>
<p>The <b>pmemobj_oid</b>() function returns a <i>PMEMoid</i> handle to the object pointed to by <i>addr</i>. If <i>addr</i> is not from within a pmemobj pool, <b>OID_NULL</b> is returned. If <i>addr</i> is not the start of an object (does not point to the beginning of a valid allocation), the resulting <i>PMEMoid</i> can be safely used only with:</p>
<dl> 
<dt>•</dt> 
<dd><b>pmemobj_pool_by_oid</b>()</dd> 
<dt>•</dt> 
<dd><b>pmemobj_direct</b>()</dd> 
<dt>•</dt> 
<dd><b>pmemobj_tx_add_range</b>(3)</dd>
</dl>
<p>The <b>pmemobj_type_num</b>() function returns the type number of the object represented by <i>oid</i>.</p>
<p>The <b>pmemobj_pool_by_oid</b>() function returns a handle to the pool that contains the object represented by <i>oid</i>. If the pool is not open or <i>oid</i> is <b>OID_NULL</b>, <b>pmemobj_pool_by_oid</b>() returns NULL.</p>
<p>The <b>pmemobj_pool_by_ptr</b>() function returns a handle to the pool that contains the address, or NULL if the address does not belong to any open pool.</p> <h2>NOTES</h2>
<p>For performance reasons, on Linux and FreeBSD the <b>pmemobj_direct</b>() function is inlined by default. To use the non-inlined variant of <b>pmemobj_direct</b>(), define <b>PMEMOBJ_DIRECT_NON_INLINE</b> prior to the <i>#include</i> of <b>&lt;libpmemobj.h&gt;</b>, either with <i>#define</i> or with the <i>-D</i> option to the compiler.</p> <h2>EXAMPLES</h2>
<p>The following code shows how to store transient variables on persistent memory.</p>
<dl> 
 
<dd> <pre>struct my_data {
    PMEMvlt(uint64_t) foo;
    uint64_t bar;
};
int
my_data_constructor(void *ptr, void *arg)
{
    uint64_t *foo = ptr;
    *foo = 0;
    return 0;
}
PMEMobjpool *pop = ...;
struct my_data *data = D_RW(...);
uint64_t *foo = pmemobj_volatile(pop, &amp;data-&gt;foo.vlt, &amp;data-&gt;foo.value,
    my_data_constructor, NULL);
assert(*foo == 0);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
