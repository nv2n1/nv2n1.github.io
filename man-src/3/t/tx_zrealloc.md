---
title: "tx_zrealloc(3)"
name: "tx_zrealloc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tx_zrealloc/"
description: "pmemobj_tx_alloc(), pmemobj_tx_zalloc(), pmemobj_tx_xalloc(), pmemobj_tx_realloc(), pmemobj_tx_zrealloc(), pmemobj_tx_strdup(), pmemobj_tx_xstrdup(), pmemobj_tx_wcsdup(), pmemobj_tx_xwcsdup(), pmemobj_tx_free()..."
---

<p><b>pmemobj_tx_alloc</b>(), <b>pmemobj_tx_zalloc</b>(), <b>pmemobj_tx_xalloc</b>(), <b>pmemobj_tx_realloc</b>(), <b>pmemobj_tx_zrealloc</b>(), <b>pmemobj_tx_strdup</b>(), <b>pmemobj_tx_xstrdup</b>(), <b>pmemobj_tx_wcsdup</b>(), <b>pmemobj_tx_xwcsdup</b>(), <b>pmemobj_tx_free</b>(), <b>pmemobj_tx_xfree</b>()</p>
<p><b>TX_NEW</b>(), <b>TX_ALLOC</b>(), <b>TX_ZNEW</b>(), <b>TX_ZALLOC</b>(), <b>TX_XALLOC</b>(), <b>TX_REALLOC</b>(), <b>TX_ZREALLOC</b>(), <b>TX_STRDUP</b>(), <b>TX_XSTRDUP</b>(), <b>TX_WCSDUP</b>(), <b>TX_XWCSDUP</b>(), <b>TX_FREE</b>(), <b>TX_XFREE</b>() - transactional object manipulation</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
PMEMoid pmemobj_tx_alloc(size_t size, uint64_t type_num);
PMEMoid pmemobj_tx_zalloc(size_t size, uint64_t type_num);
PMEMoid pmemobj_tx_xalloc(size_t size, uint64_t type_num, uint64_t flags);
PMEMoid pmemobj_tx_realloc(PMEMoid oid, size_t size, uint64_t type_num);
PMEMoid pmemobj_tx_zrealloc(PMEMoid oid, size_t size, uint64_t type_num);
PMEMoid pmemobj_tx_strdup(const char *s, uint64_t type_num);
PMEMoid pmemobj_tx_wcsdup(const wchar_t *s, uint64_t type_num);
int pmemobj_tx_free(PMEMoid oid);
int pmemobj_tx_xfree(PMEMoid oid, uint64_t flags);
TX_NEW(TYPE)
TX_ALLOC(TYPE, size_t size)
TX_ZNEW(TYPE)
TX_ZALLOC(TYPE, size_t size)
TX_XALLOC(TYPE, size_t size, uint64_t flags)
TX_REALLOC(TOID o, size_t size)
TX_ZREALLOC(TOID o, size_t size)
TX_STRDUP(const char *s, uint64_t type_num)
TX_WCSDUP(const wchar_t *s, uint64_t type_num)
TX_FREE(TOID o)
TX_XFREE(TOID o, uint64_t flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmemobj_tx_alloc</b>() function transactionally allocates a new object of given <i>size</i> and <i>type_num</i>. In contrast to the non-transactional allocations, the objects are added to the internal object containers of given <i>type_num</i> only after the transaction is committed, making the objects visible to the <b>POBJ_FOREACH_*</b>() macros. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_zalloc</b>() function transactionally allocates a new zeroed object of given <i>size</i> and <i>type_num</i>. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_xalloc</b>() function transactionally allocates a new object of given <i>size</i> and <i>type_num</i>. The <i>flags</i> argument is a bitmask of the following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>POBJ_XALLOC_ZERO</b> - zero the allocated object (equivalent of pmemobj_tx_zalloc)</dd> 
<dt>•</dt> 
<dd><b>POBJ_XALLOC_NO_FLUSH</b> - skip flush on commit (when application deals with flushing or uses pmemobj_memcpy_persist)</dd> 
<dt>•</dt> 
<dd><b>POBJ_CLASS_ID(class_id)</b> - allocate an object from the allocation class with id equal to <i>class_id</i></dd> 
<dt>•</dt> 
<dd><b>POBJ_ARENA_ID(arena_id)</b> - allocate an object from the arena specified by <i>arena_id</i>. The arena must exist, otherwise, the behavior is undefined. If <i>arena_id</i> is equal 0, then arena assigned to the current thread will be used.</dd> 
<dt>•</dt> 
<dd><b>POBJ_XALLOC_NO_ABORT</b> - if the function does not end successfully, do not abort the transaction.</dd>
</dl>
<p>This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_realloc</b>() function transactionally resizes an existing object to the given <i>size</i> and changes its type to <i>type_num</i>. If <i>oid</i> is <b>OID_NULL</b>, then the call is equivalent to <i>pmemobj_tx_alloc(pop, size, type_num)</i>. If <i>size</i> is equal to zero and <i>oid</i> is not <b>OID_NULL</b>, then the call is equivalent to <i>pmemobj_tx_free(oid)</i>. If the new size is larger than the old size, the added memory will <i>not</i> be initialized. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_zrealloc</b>() function transactionally resizes an existing object to the given <i>size</i> and changes its type to <i>type_num</i>. If the new size is larger than the old size, the extended new space is zeroed. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_strdup</b>() function transactionally allocates a new object containing a duplicate of the string <i>s</i> and assigns it a type <i>type_num</i>. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_xstrdup</b>() function behaves exactly the same as <b>pmemobj_tx_strdup</b>() when <i>flags</i> equals zero. The <i>flags</i> argument is a bitmask of values described in <b>pmemobj_tx_xalloc</b> section.</p>
<p>The <b>pmemobj_tx_wcsdup</b>() function transactionally allocates a new object containing a duplicate of the wide character string <i>s</i> and assigns it a type <i>type_num</i>. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_xwcsdup</b>() function behaves exactly the same as <b>pmemobj_tx_wcsdup</b>() when <i>flags</i> equals zero. The <i>flags</i> argument is a bitmask of values described in <b>pmemobj_tx_xalloc</b> section.</p>
<p>The <b>pmemobj_tx_free</b>() function transactionally frees an existing object referenced by <i>oid</i>. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_xfree</b>() function behaves exactly the same as <b>pmemobj_tx_free</b>() when <i>flags</i> equals zero. <i>flags</i> is a bitmask of the following value:</p>
<dl> 
<dt>•</dt> 
<dd><b>POBJ_XFREE_NO_ABORT</b> - if the function does not end successfully, do not abort the transaction.</dd>
</dl>
<p>This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>TX_NEW</b>() macro transactionally allocates a new object of given <i>TYPE</i> and assigns it a type number read from the typed <i>OID</i>. The allocation size is determined from the size of the user-defined structure <i>TYPE</i>. If successful and called during <b>TX_STAGE_WORK</b> it returns a handle to the newly allocated object. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>OID_NULL</b> is returned, and <i>errno</i> is set appropriately.</p>
<p>The <b>TX_ALLOC</b>() macro transactionally allocates a new object of given <i>TYPE</i> and assigns it a type number read from the typed <i>OID</i>. The allocation size is passed by <i>size</i> parameter. If successful and called during <b>TX_STAGE_WORK</b> it returns a handle to the newly allocated object. Otherwise, the stage is set to <b>TX_STAGE_ONABORT</b>, <b>OID_NULL</b> is returned, and <i>errno</i> is set appropriately.</p>
<p>The <b>TX_ZNEW</b>() macro transactionally allocates a new zeroed object of given <i>TYPE</i> and assigns it a type number read from the typed <i>OID</i>. The allocation size is determined from the size of the user-defined structure <i>TYPE</i>. If successful and called during <b>TX_STAGE_WORK</b> it returns a handle to the newly allocated object. Otherwise, stage changes to <b>TX_STAGE_ONABORT</b>, <b>OID_NULL</b> is returned, and <i>errno</i> is set appropriately.</p>
<p>The <b>TX_ZALLOC</b>() macro transactionally allocates a new zeroed object of given <i>TYPE</i> and assigns it a type number read from the typed <i>OID</i>. The allocation size is passed by <i>size</i> argument. If successful and called during <b>TX_STAGE_WORK</b> it returns a handle to the newly allocated object. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>OID_NULL</b> is returned, and <i>errno</i> is set appropriately.</p>
<p>The <b>TX_XALLOC</b>() macro transactionally allocates a new object of given <i>TYPE</i> and assigns it a type number read from the typed <i>OID</i>. The allocation size is passed by <i>size</i> argument. The <i>flags</i> argument is a bitmask of values described in <b>pmemobj_tx_xalloc</b> section. If successful and called during <b>TX_STAGE_WORK</b> it returns a handle to the newly allocated object. Otherwise, the <b>OID_NULL</b> is returned, <b>errno</b> is set and when flags do not contain <b>POBJ_XALLOC_NO_ABORT</b>, the transaction is aborted.</p>
<p>The <b>TX_REALLOC</b>() macro transactionally resizes an existing object referenced by a handle <i>o</i> to the given <i>size</i>. If successful and called during <b>TX_STAGE_WORK</b> it returns a handle to the reallocated object. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>OID_NULL</b> is returned, and <i>errno</i> is set appropriately.</p>
<p>The <b>TX_ZREALLOC</b>() macro transactionally resizes an existing object referenced by a handle <i>o</i> to the given <i>size</i>. If the new size is larger than the old size, the extended new space is zeroed. If successful and called during <b>TX_STAGE_WORK</b> it returns a handle to the reallocated object. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>OID_NULL</b> is returned, and <i>errno</i> is set appropriately.</p>
<p>The <b>TX_STRDUP</b>() macro transactionally allocates a new object containing a duplicate of the string <i>s</i> and assigns it type <i>type_num</i>. If successful and called during <b>TX_STAGE_WORK</b> it returns a handle to the newly allocated object. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>OID_NULL</b> is returned, and <i>errno</i> is set appropriately.</p>
<p>The <b>TX_XSTRDUP</b>() macro transactionally allocates a new object containing a duplicate of the string <i>s</i> and assigns it type <i>type_num</i>. The <i>flags</i> argument is a bitmask of values described in <b>pmemobj_tx_xalloc</b> section. If successful and called during <b>TX_STAGE_WORK</b> it returns a handle to the newly allocated object. Otherwise, the <b>OID_NULL</b> is returned, <b>errno</b> is set and when flags do not contain <b>POBJ_XALLOC_NO_ABORT</b>, the transaction is aborted.</p>
<p>The <b>TX_WCSDUP</b>() macro transactionally allocates a new object containing a duplicate of the wide character string <i>s</i> and assigns it a type <i>type_num</i>. If successful and called during <b>TX_STAGE_WORK</b>, it returns a handle to the newly allocated object. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>OID_NULL</b> is returned, and <i>errno</i> is set appropriately.</p>
<p>The <b>TX_XWCSDUP</b>() macro transactionally allocates a new object containing a duplicate of the wide character string <i>s</i> and assigns it a type <i>type_num</i>. The <i>flags</i> argument is a bitmask of values described in <b>pmemobj_tx_xalloc</b> section. If successful and called during <b>TX_STAGE_WORK</b> it returns a handle to the newly allocated object. Otherwise, the <b>OID_NULL</b> is returned, <b>errno</b> is set and when flags do not contain <b>POBJ_XALLOC_NO_ABORT</b>, the transaction is aborted.</p>
<p>The <b>TX_FREE</b>() macro transactionally frees the memory space represented by an object handle <i>o</i>. If <i>o</i> is <b>OID_NULL</b>, no operation is performed. If successful and called during <b>TX_STAGE_WORK</b>, <b>TX_FREE</b>() returns 0. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b> and <i>errno</i> is set appropriately.</p>
<p>The <b>TX_XFREE</b>() macro transactionally frees the memory space represented by an object handle <i>o</i>. If <i>o</i> is <b>OID_NULL</b>, no operation is performed. The <i>flags</i> argument is a bitmask of values described in <b>pmemobj_tx_xfree</b> section. If successful and called during <b>TX_STAGE_WORK</b>, <b>TX_FREE</b>() returns 0. Otherwise, the error number is returned, <b>errno</b> is set and when flags do not contain <b>POBJ_XFREE_NO_ABORT</b>, the transaction is aborted.</p> <h2>RETURN VALUE</h2>
<p>On success, the <b>pmemobj_tx_alloc</b>(), <b>pmemobj_tx_zalloc</b>(), <b>pmemobj_tx_strdup</b>() and <b>pmemobj_tx_wcsdup</b>() functions return a handle to the newly allocated object. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>OID_NULL</b> is returned, and <i>errno</i> is set appropriately. If <i>size</i> equals 0, <b>OID_NULL</b> is returned and <i>errno</i> is set appropriately.</p>
<p>On success, the <b>pmemobj_tx_xalloc</b>(), <b>pmemobj_tx_xstrdup</b>() and <b>pmemobj_tx_xwcsdup</b>() functions return a handle to the newly allocated object. Otherwise, the <b>OID_NULL</b> is returned, <b>errno</b> is set and when flags do not contain <b>POBJ_XALLOC_NO_ABORT</b>, the transaction is aborted.</p>
<p>On success, <b>pmemobj_tx_realloc</b>() and <b>pmemobj_tx_zrealloc</b>() return a handle to the resized object. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>OID_NULL</b> is returned, and <i>errno</i> is set appropriately. Note that the object handle value may change as a result of reallocation.</p>
<p>On success, <b>pmemobj_tx_free</b>() returns 0. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>errno</b> is set appropriately and transaction is aborted</p>
<p>On success <b>pmemobj_tx_xfree</b>() returns 0. Otherwise, the error number is returned, <b>errno</b> is set and when flags do not contain <b>POBJ_XFREE_NO_ABORT</b>, the transaction is aborted.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmemobj_tx_add_range/">pmemobj_tx_add_range</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_tx_begin/">pmemobj_tx_begin</a></b>(3), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
