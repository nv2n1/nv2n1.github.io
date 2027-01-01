---
title: "pmemobj_alloc_usable_size(3)"
name: "pmemobj_alloc_usable_size"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemobj_alloc_usable_size/"
description: "pmemobj_alloc_usable_size – non-transactional atomic allocations"
---

<p><b>pmemobj_alloc</b>(), <b>pmemobj_xalloc</b>(), <b>pmemobj_zalloc</b>(), <b>pmemobj_realloc</b>(), <b>pmemobj_zrealloc</b>(), <b>pmemobj_strdup</b>(), <b>pmemobj_wcsdup</b>(), <b>pmemobj_alloc_usable_size</b>(), <b>pmemobj_defrag</b>(), <b>POBJ_NEW</b>(), <b>POBJ_ALLOC</b>(), <b>POBJ_ZNEW</b>(), <b>POBJ_ZALLOC</b>(), <b>POBJ_REALLOC</b>(), <b>POBJ_ZREALLOC</b>(), <b>POBJ_FREE</b>() - non-transactional atomic allocations</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
typedef int (*pmemobj_constr)(**PMEMobjpool *pop, void *ptr, void *arg);
int pmemobj_alloc(PMEMobjpool *pop, PMEMoid *oidp, size_t size,
    uint64_t type_num, pmemobj_constr constructor, void *arg);
int pmemobj_xalloc(PMEMobjpool *pop, PMEMoid *oidp, size_t size,
    uint64_t type_num, uint64_t flags, pmemobj_constr constructor,
    void *arg); (EXPERIMENTAL)
int pmemobj_zalloc(PMEMobjpool *pop, PMEMoid *oidp, size_t size,
    uint64_t type_num);
void pmemobj_free(PMEMoid *oidp);
int pmemobj_realloc(PMEMobjpool *pop, PMEMoid *oidp, size_t size,
    uint64_t type_num);
int pmemobj_zrealloc(PMEMobjpool *pop, PMEMoid *oidp, size_t size,
    uint64_t type_num);
int pmemobj_strdup(PMEMobjpool *pop, PMEMoid *oidp, const char *s,
    uint64_t type_num);
int pmemobj_wcsdup(PMEMobjpool *pop, PMEMoid *oidp, const wchar_t *s,
    uint64_t type_num);
size_t pmemobj_alloc_usable_size(PMEMoid oid);
int pmemobj_defrag(PMEMobjpool *pop, PMEMoid **oidv, size_t oidcnt,
    struct pobj_defrag_result *result);
POBJ_NEW(PMEMobjpool *pop, TOID *oidp, TYPE, pmemobj_constr constructor,
    void *arg)
POBJ_ALLOC(PMEMobjpool *pop, TOID *oidp, TYPE, size_t size,
    pmemobj_constr constructor, void *arg)
POBJ_ZNEW(PMEMobjpool *pop, TOID *oidp, TYPE)
POBJ_ZALLOC(PMEMobjpool *pop, TOID *oidp, TYPE, size_t size)
POBJ_REALLOC(PMEMobjpool *pop, TOID *oidp, TYPE, size_t size)
POBJ_ZREALLOC(PMEMobjpool *pop, TOID *oidp, TYPE, size_t size)
POBJ_FREE(TOID *oidp)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Functions described in this document provide the mechanism to allocate, resize and free objects from the persistent memory pool in a thread-safe and fail-safe manner. All the routines are atomic with respect to other threads and any power-fail interruptions. If any of these operations is torn by program failure or system crash, on recovery they are guaranteed to be entirely completed or discarded, leaving the persistent memory heap and internal object containers in a consistent state.</p>
<p>All these functions should be used outside transactions. If executed within an open transaction they are considered durable immediately after completion. Changes made with these functions will not be rolled back if the transaction is aborted or interrupted. They have no information about other changes made by transactional API, so if the same data is modified in a single transaction using transactional and then non-transactional API, transaction abort will likely corrupt the data.</p>
<p>The allocations are always aligned to a cache-line boundary.</p>
<p>The <i>pmemobj_constr</i> type represents a constructor for atomic allocation from the persistent memory heap associated with memory pool <i>pop</i>. <i>ptr</i> is a pointer to the allocated memory area and <i>arg</i> is a user-defined argument passed to the constructor.</p>
<p>The <b>pmemobj_alloc</b>() function allocates a new object from the persistent memory heap associated with memory pool <i>pop</i>. The <i>PMEMoid</i> of the allocated object is stored in <i>oidp</i>. If <i>oidp</i> is NULL, then the newly allocated object may be accessed only by iterating objects in the object container associated with the type number <i>type_num</i>, as described in <b>POBJ_FOREACH</b>(3). If <i>oidp</i> points to a memory location from the <b>pmemobj</b> heap, <i>oidp</i> is modified atomically. Before returning, <b>pmemobj_alloc</b>() calls the <i>constructor</i> function, passing the pool handle <i>pop</i>, the pointer to the newly allocated object in <i>ptr</i>, and the <i>arg</i> argument. It is guaranteed that the allocated object is either properly initialized, or if the allocation is interrupted before the constructor completes, the memory space reserved for the object is reclaimed. <i>size</i> can be any non-zero value; however, due to internal padding and object metadata, the actual size of the allocation will differ from the requested size by at least 64 bytes. For this reason, making allocations of a size less than 64 bytes is extremely inefficient and discouraged. The allocated object is added to the internal container associated with <i>type_num</i>.</p>
<p><b>pmemobj_xalloc</b>() is equivalent to <b>pmemobj_alloc</b>(), but with an additional <i>flags</i> argument that is a bitmask of the following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>POBJ_XALLOC_ZERO</b> - zero the allocated object (equivalent of <b>pmemobj_zalloc</b>())</dd> 
<dt>•</dt> 
<dd><b>POBJ_CLASS_ID(class_id)</b> - allocate an object from the allocation class <i>class_id</i>. The class id cannot be 0.</dd> 
<dt>•</dt> 
<dd><b>POBJ_ARENA_ID(arena_id)</b> - allocate an object from the arena specified by <i>arena_id</i>. The arena must exist, otherwise, the behavior is undefined. If <i>arena_id</i> is equal 0, then arena assigned to the current thread will be used.</dd>
</dl>
<p>The <b>pmemobj_zalloc</b>() function allocates a new zeroed object from the persistent memory heap associated with memory pool <i>pop</i>. The <i>PMEMoid</i> of the allocated object is stored in <i>oidp</i>. If <i>oidp</i> is NULL, then the newly allocated object may be accessed only by iterating objects in the object container associated with the type number <i>type_num</i>, as described in <b>POBJ_FOREACH</b>(3). If <i>oidp</i> points to a memory location from the <b>pmemobj</b> heap, <i>oidp</i> is modified atomically. <i>size</i> can be any non-zero value; however, due to internal padding and object metadata, the actual size of the allocation will differ from the requested one by at least 64 bytes. For this reason, making allocations of a size less than 64 bytes is extremely inefficient and discouraged. The allocated object is added to the internal container associated with <i>type_num</i>.</p>
<p>The <b>pmemobj_free</b>() function frees the memory space represented by <i>oidp</i>, which must have been allocated by a previous call to <b>pmemobj_alloc</b>(), <b>pmemobj_xalloc</b>(), <b>pmemobj_zalloc</b>(), <b>pmemobj_realloc</b>(), or <b>pmemobj_zrealloc</b>(). <b>pmemobj_free</b>() provides the same semantics as <b><a href="/docs/linux/man/3-free/">free</a></b>(3), but instead of operating on the process heap supplied by the system, it operates on the persistent memory heap. If <i>oidp</i> is <b>OID_NULL</b>, no operation is performed. If <i>oidp</i> is NULL or if it points to the root object’s <i>OID</i>, the behavior of <b>pmemobj_free</b>() is undefined. <i>oidp</i> is set to <b>OID_NULL</b> after the memory is freed. If <i>oidp</i> points to a memory location from the <b>pmemobj</b> heap, <i>oidp</i> is modified atomically.</p>
<p>The <b>pmemobj_realloc</b>() function changes the size of the object represented by <i>oidp</i> to <i>size</i> bytes. <b>pmemobj_realloc</b>() provides similar semantics to <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3), but operates on the persistent memory heap associated with memory pool <i>pop</i>. The resized object is also added or moved to the internal container associated with type number <i>type_num</i>. The contents will be unchanged in the range from the start of the region up to the minimum of the old and new sizes. If the new size is larger than the old size, the added memory will <i>not</i> be initialized. If <i>oidp</i> is <i>OID_NULL</i>, then the call is equivalent to <i>pmemobj_alloc(pop, size, type_num)</i>. If <i>size</i> is equal to zero, and <i>oidp</i> is not <b>OID_NULL</b>, then the call is equivalent to <i>pmemobj_free(oid)</i>. Unless <i>oidp</i> is <b>OID_NULL</b>, it must have been allocated by an earlier call to <b>pmemobj_alloc</b>(), <b>pmemobj_xalloc</b>(), <b>pmemobj_zalloc</b>(), <b>pmemobj_realloc</b>(), or <b>pmemobj_zrealloc</b>(). Note that the object handle value may change as a result of reallocation. If the object was moved, the memory space represented by <i>oid</i> is reclaimed. If <i>oidp</i> points to a memory location from the <b>pmemobj</b> heap, <i>oidp</i> is modified atomically. If <i>oidp</i> is NULL or if it points to the root object’s <i>OID</i>, the behavior of <b>pmemobj_realloc</b>() is undefined.</p>
<p><b>pmemobj_zrealloc</b>() is equivalent to <b>pmemobj_realloc</b>(), except that if the new size is larger than the old size, the added memory will be zeroed.</p>
<p>The <b>pmemobj_strdup</b>() function stores a handle to a new object in <i>oidp</i> which is a duplicate of the string <i>s</i>. <b>pmemobj_strdup</b>() provides the same semantics as <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3), but operates on the persistent memory heap associated with memory pool <i>pop</i>. If <i>oidp</i> is NULL, then the newly allocated object may be accessed only by iterating objects in the object container associated with type number <i>type_num</i>, as described in <b>POBJ_FOREACH</b>(3). If <i>oidp</i> points to a memory location from the <b>pmemobj</b> heap, <i>oidp</i> is modified atomically. The allocated string object is also added to the internal container associated with type number <i>type_num</i>. Memory for the new string is obtained with <b>pmemobj_alloc</b>(), on the given memory pool, and can be freed with <b>pmemobj_free</b>() on the same memory pool.</p>
<p><b>pmemobj_wcsdup</b>() is equivalent to <b>pmemobj_strdup</b>(), but operates on a wide character string (wchar_t) rather than a standard character string.</p>
<p>The <b>pmemobj_alloc_usable_size</b>() function provides the same semantics as <b><a href="/docs/linux/man/3-malloc_usable_size/">malloc_usable_size</a></b>(3), but instead of the process heap supplied by the system, it operates on the persistent memory heap.</p>
<p>The <b>POBJ_NEW</b>() macro is a wrapper around the <b>pmemobj_alloc</b>() function. Instead of taking a pointer to <i>PMEMoid</i>, it takes a pointer to the typed <i>OID</i> of type name <i>TYPE</i>, and passes the size and type number from the typed <i>OID</i> to <b>pmemobj_alloc</b>().</p>
<p>The <b>POBJ_ALLOC</b>() macro is equivalent to <b>POBJ_NEW</b>, except that instead of using the size of the typed <i>OID</i>, passes <i>size</i> to <b>pmemobj_alloc</b>().</p>
<p>The <b>POBJ_ZNEW</b>() macro is a wrapper around the <b>pmemobj_zalloc</b>() function. Instead of taking a pointer to <i>PMEMoid</i>, it takes a pointer to the typed <i>OID</i> of type name <i>TYPE</i>, and passes the size and type number from the typed <i>OID</i> to <b>pmemobj_zalloc</b>().</p>
<p>The <b>POBJ_ZALLOC</b>() macro is equivalent to <b>POBJ_ZNEW</b>, except that instead of using the size of the typed <i>OID</i>, passes <i>size</i> to <b>pmemobj_zalloc</b>().</p>
<p>The <b>POBJ_REALLOC</b>() macro is a wrapper around the <b>pmemobj_realloc</b>() function. Instead of taking a pointer to <i>PMEMoid</i>, it takes a pointer to the typed <i>OID</i> of type name <i>TYPE</i>, and passes the type number from the typed <i>OID</i> to <b>pmemobj_realloc</b>().</p>
<p>The <b>POBJ_ZREALLOC</b>() macro is a wrapper around the <b>pmemobj_zrealloc</b>() function. Instead of taking a pointer to <i>PMEMoid</i>, it takes a pointer to the typed <i>OID</i> of type name <i>TYPE</i>, and passes the type number from the typed <i>OID</i> to <b>pmemobj_zrealloc</b>().</p>
<p>The <b>POBJ_FREE</b>() macro is a wrapper around the <b>pmemobj_free</b>() function which takes a pointer to the typed <i>OID</i> instead of to <i>PMEMoid</i>.</p>
<p>The <b>pmemobj_defrag</b>() function performs defragmentation on the objects provided through the array of pointers to PMEMoids <i>oidv</i> with size <i>oidcnt</i>. If an object from the provided array is selected to be moved to a new location in the heap, it is reallocated and all provided pointers to that object are atomically updated. To maintain data structure consistency, applications should always provide all pointers for an object to <b>pmemobj_defrag</b> method. This ensures that, even in the presence of failures, all pointers to the object will either point to the old or a new location. All objects and pointers to objects should belong to the pool <i>pop</i> or, in case of pointers, can also reside in volatile memory. Defragmentation across pools is not supported. Objects in the array that are <i>OID_NULL</i> are skipped over and no operation is performed on them. All other objects must have been allocated by an earlier call to <b>pmemobj_alloc</b>(), <b>pmemobj_xalloc</b>(), <b>pmemobj_zalloc</b>(), <b>pmemobj_realloc</b>(), <b>pmemobj_zrealloc</b>(), <b>pmemobj_strdup</b>() or <b>pmemobj_wcsdup</b>(). The <i>result</i> variable is an instance of <i>struct</i> <i>pobj_defrag_result</i> and, if not NULL, can be used to read <i>total</i>, the number of objects found that were processed, and <i>relocated</i>, the number of objects that were relocated during defragmentation. These variables are always initialized and can be non-zero, even if the return value of <b>pmemobj_defrag</b>() indicated a failure. This is because the failure might have occurred after some objects were already processed.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pmemobj_alloc</b>() and <b>pmemobj_xalloc</b> return 0. If <i>oidp</i> is not NULL, the <i>PMEMoid</i> of the newly allocated object is stored in <i>oidp</i>. If the allocation fails, -1 is returned and <i>errno</i> is set appropriately. If the constructor returns a non-zero value, the allocation is canceled, -1 is returned, and <i>errno</i> is set to <b>ECANCELED</b>. If <i>size</i> equals 0, or the <i>flags</i> for <b>pmemobj_xalloc</b> are invalid, -1 is returned, <i>errno</i> is set to <b>EINVAL</b>, and <i>oidp</i> is left untouched.</p>
<p>On success, <b>pmemobj_zalloc</b>() returns 0. If <i>oidp</i> is not NULL, the <i>PMEMoid</i> of the newly allocated object is stored in <i>oidp</i>. If the allocation fails, it returns -1 and sets <i>errno</i> appropriately. If <i>size</i> equals 0, it returns -1, sets <i>errno</i> to <b>EINVAL</b>, and leaves <i>oidp</i> untouched.</p>
<p>The <b>pmemobj_free</b>() function returns no value.</p>
<p>On success, <b>pmemobj_realloc</b>() and <b>pmemobj_zrealloc</b>() return 0 and update <i>oidp</i> if necessary. On error, they return -1 and set <i>errno</i> appropriately.</p>
<p>On success, <b>pmemobj_strdup</b>() and <b>pmemobj_wcsdup</b>() return 0. If <i>oidp</i> is not NULL, the <i>PMEMoid</i> of the duplicated string object is stored in <i>oidp</i>. If <i>s</i> is NULL, they return -1, set <i>errno</i> to <b>EINVAL</b>, and leave <i>oidp</i> untouched. On other errors, they return -1 and set <i>errno</i> appropriately.</p>
<p>The <b>pmemobj_alloc_usable_size</b>() function returns the number of usable bytes in the object represented by <i>oid</i>. If <i>oid</i> is <b>OID_NULL</b>, it returns 0.</p>
<p>On success, <b>pmemobj_defrag</b>() returns 0. If defragmentation was unsuccessful or only partially successful (i.e. if it was aborted halfway through due to lack of resources), -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b>POBJ_FOREACH</b>(3), <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3), <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3), <b><a href="/docs/linux/man/3-wcsdup/">wcsdup</a></b>(3), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
