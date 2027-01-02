---
title: "tx_xadd_field_direct(3)"
name: "tx_xadd_field_direct"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tx_xadd_field_direct/"
description: "pmemobj_tx_add_range(), pmemobj_tx_add_range_direct(), pmemobj_tx_xadd_range(), pmemobj_tx_xadd_range_direct()"
---

<p><b>pmemobj_tx_add_range</b>(), <b>pmemobj_tx_add_range_direct</b>(), <b>pmemobj_tx_xadd_range</b>(), <b>pmemobj_tx_xadd_range_direct</b>()</p>
<p><b>TX_ADD</b>(), <b>TX_ADD_FIELD</b>(), <b>TX_ADD_DIRECT</b>(), <b>TX_ADD_FIELD_DIRECT</b>(),</p>
<p><b>TX_XADD</b>(), <b>TX_XADD_FIELD</b>(), <b>TX_XADD_DIRECT</b>(), <b>TX_XADD_FIELD_DIRECT</b>(),</p>
<p><b>TX_SET</b>(), <b>TX_SET_DIRECT</b>(), <b>TX_MEMCPY</b>(), <b>TX_MEMSET</b>() - transactional object manipulation</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
int pmemobj_tx_add_range(PMEMoid oid, uint64_t off, size_t size);
int pmemobj_tx_add_range_direct(const void *ptr, size_t size);
int pmemobj_tx_xadd_range(PMEMoid oid, uint64_t off, size_t size, uint64_t flags);
int pmemobj_tx_xadd_range_direct(const void *ptr, size_t size, uint64_t flags);
TX_ADD(TOID o)
TX_ADD_FIELD(TOID o, FIELD)
TX_ADD_DIRECT(TYPE *p)
TX_ADD_FIELD_DIRECT(TYPE *p, FIELD)
TX_XADD(TOID o, uint64_t flags)
TX_XADD_FIELD(TOID o, FIELD, uint64_t flags)
TX_XADD_DIRECT(TYPE *p, uint64_t flags)
TX_XADD_FIELD_DIRECT(TYPE *p, FIELD, uint64_t flags)
TX_SET(TOID o, FIELD, VALUE)
TX_SET_DIRECT(TYPE *p, FIELD, VALUE)
TX_MEMCPY(void *dest, const void *src, size_t num)
TX_MEMSET(void *dest, int c, size_t num)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>pmemobj_tx_add_range</b>() takes a “snapshot” of the memory block of given <i>size</i>, located at given offset <i>off</i> in the object specified by <i>oid</i>, and saves it to the undo log. The application is then free to directly modify the object in that memory range. In case of a failure or abort, all the changes within this range will be rolled back. The supplied block of memory has to be within the pool registered in the transaction. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_xadd_range</b>() function behaves exactly the same as <b>pmemobj_tx_add_range</b>() when <i>flags</i> equals zero. <i>flags</i> is a bitmask of the following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>POBJ_XADD_NO_FLUSH</b> - skip flush on commit (when application deals with flushing or uses pmemobj_memcpy_persist)</dd> 
<dt>•</dt> 
<dd><b>POBJ_XADD_NO_SNAPSHOT</b> - added range will not be “snapshotted”, i.e. any changes made within it during the transaction will not be rolled backed after abort</dd> 
<dt>•</dt> 
<dd><b>POBJ_XADD_ASSUME_INITIALIZED</b> - added range is assumed to be initialized. If this flag is not specified, passing uninitialized memory will result in an error when run under Valgrind memcheck.</dd> 
<dt>•</dt> 
<dd><b>POBJ_XADD_NO_ABORT</b> - if the function does not end successfully, do not abort the transaction.</dd>
</dl>
<p><b>pmemobj_tx_add_range_direct</b>() behaves the same as <b>pmemobj_tx_add_range</b>() with the exception that it operates on virtual memory addresses and not persistent memory objects. It takes a “snapshot” of a persistent memory block of given <i>size</i>, located at the given address <i>ptr</i> in the virtual memory space and saves it to the undo log. The application is then free to directly modify the object in that memory range. In case of a failure or abort, all the changes within this range will be rolled back. The supplied block of memory has to be within the pool registered in the transaction. This function must be called during <b>TX_STAGE_WORK</b>.</p>
<p>The <b>pmemobj_tx_xadd_range_direct</b>() function behaves exactly the same as <b>pmemobj_tx_add_range_direct</b>() when <i>flags</i> equals zero. <i>flags</i> is a bitmask of the following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>POBJ_XADD_NO_FLUSH</b> - skip flush on commit (when application deals with flushing or uses pmemobj_memcpy_persist)</dd> 
<dt>•</dt> 
<dd><b>POBJ_XADD_NO_SNAPSHOT</b> - added range will not be “snapshotted”, i.e. any changes made within it during the transaction will not be rolled backed after abort</dd> 
<dt>•</dt> 
<dd><b>POBJ_XADD_ASSUME_INITIALIZED</b> - added range is assumed to be initialized. If this flag is not specified, passing uninitialized memory will result in an error when run under Valgrind memcheck.</dd> 
<dt>•</dt> 
<dd><b>POBJ_XADD_NO_ABORT</b> - if the function does not end successfully, do not abort the transaction.</dd>
</dl>
<p>Similarly to the macros controlling the transaction flow, <b>libpmemobj</b> defines a set of macros that simplify the transactional operations on persistent objects. Note that those macros operate on typed object handles, thus eliminating the need to specify the size of the object, or the size and offset of the field in the user-defined structure that is to be modified.</p>
<p>The <b>TX_ADD_FIELD</b>() macro saves the current value of given <i>FIELD</i> of the object referenced by a handle <i>o</i> in the undo log. The application is then free to directly modify the specified <i>FIELD</i>. In case of a failure or abort, the saved value will be restored.</p>
<p>The <b>TX_XADD_FIELD</b>() macro works exactly like <b>TX_ADD_FIELD</b> when <i>flags</i> equals 0. The <i>flags</i> argument is a bitmask of values described in <b>pmemobj_tx_xadd_range</b>, above.</p>
<p>The <b>TX_ADD</b>() macro takes a “snapshot” of the entire object referenced by object handle <i>o</i> and saves it in the undo log. The object size is determined from its <i>TYPE</i>. The application is then free to directly modify the object. In case of a failure or abort, all the changes within the object will be rolled back.</p>
<p>The <b>TX_XADD</b>() macro works exactly like <b>TX_ADD</b> when <i>flags</i> equals 0. The <i>flags</i> argument is a bitmask of values as described in <b>pmemobj_tx_xadd_range</b>, above.</p>
<p>The <b>TX_ADD_FIELD_DIRECT</b>() macro saves the current value of the given <i>FIELD</i> of the object referenced by (direct) pointer <i>p</i> in the undo log. The application is then free to directly modify the specified <i>FIELD</i>. In case of a failure or abort, the saved value will be restored.</p>
<p>The <b>TX_XADD_FIELD_DIRECT</b>() macro works exactly like <b>TX_ADD_FIELD_DIRECT</b> when <i>flags</i> equals 0. The <i>flags</i> argument is a bitmask of values as described in <b>pmemobj_tx_xadd_range_direct</b>, above.</p>
<p>The <b>TX_ADD_DIRECT</b>() macro takes a “snapshot” of the entire object referenced by (direct) pointer <i>p</i> and saves it in the undo log. The object size is determined from its <i>TYPE</i>. The application is then free to directly modify the object. In case of a failure or abort, all the changes within the object will be rolled back.</p>
<p>The <b>TX_XADD_DIRECT</b>() macro works exactly like <b>TX_ADD_DIRECT</b> when <i>flags</i> equals 0. The <i>flags</i> argument is a bitmask of values as described in <b>pmemobj_tx_xadd_range_direct</b>, above.</p>
<p>The <b>TX_SET</b>() macro saves the current value of the given <i>FIELD</i> of the object referenced by handle <i>o</i> in the undo log, and then sets its new <i>VALUE</i>. In case of a failure or abort, the saved value will be restored.</p>
<p>The <b>TX_SET_DIRECT</b>() macro saves in the undo log the current value of given <i>FIELD</i> of the object referenced by (direct) pointer <i>p</i>, and then set its new <i>VALUE</i>. In case of a failure or abort, the saved value will be restored.</p>
<p>The <b>TX_MEMCPY</b>() macro saves in the undo log the current content of <i>dest</i> buffer and then overwrites the first <i>num</i> bytes of its memory area with the data copied from the buffer pointed by <i>src</i>. In case of a failure or abort, the saved value will be restored.</p>
<p>The <b>TX_MEMSET</b>() macro saves the current content of the <i>dest</i> buffer in the undo log and then fills the first <i>num</i> bytes of its memory area with the constant byte <i>c</i>. In case of a failure or abort, the saved value will be restored.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pmemobj_tx_add_range</b>() and <b>pmemobj_tx_add_range_direct</b>() return 0. Otherwise, the stage is changed to <b>TX_STAGE_ONABORT</b>, <b>errno</b> is set appropriately and transaction is aborted.</p>
<p>On success, <b>pmemobj_tx_xadd_range</b>() and <b>pmemobj_tx_xadd_range_direct</b>() returns 0. Otherwise, the error number is returned, <b>errno</b> is set and when flags do not contain <b>POBJ_XADD_NO_ABORT</b>, the transaction is aborted.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmemobj_tx_alloc/">pmemobj_tx_alloc</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_tx_begin/">pmemobj_tx_begin</a></b>(3), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
