---
title: "tcl_attemptrealloc(3)"
name: "tcl_attemptrealloc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_attemptrealloc/"
description: "Tcl_Alloc, Tcl_Free, Tcl_Realloc, Tcl_AttemptAlloc, Tcl_AttemptRealloc, Tcl_GetMemoryInfo, ckalloc, ckfree, ckrealloc, attemptckalloc, attemptckrealloc – allocate or free heap memory"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_Alloc, Tcl_Free, Tcl_Realloc, Tcl_AttemptAlloc, Tcl_AttemptRealloc, Tcl_GetMemoryInfo, ckalloc, ckfree, ckrealloc, attemptckalloc, attemptckrealloc - allocate or free heap memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
char *
Tcl_Alloc(size)
void
Tcl_Free(ptr)
char *
Tcl_Realloc(ptr, size)
char *
Tcl_AttemptAlloc(size)
char *
Tcl_AttemptRealloc(ptr, size)
void
Tcl_GetMemoryInfo(dsPtr)
char *
ckalloc(size)
void
ckfree(ptr)
char *
ckrealloc(ptr, size)
char *
attemptckalloc(size)
char *
attemptckrealloc(ptr, size)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>unsigned int <i>size</i> (in)</dt> 
<dd>Size in bytes of the memory block to allocate.</dd> 
<dt>char <i>*ptr</i> (in)</dt> 
<dd>Pointer to memory block to free or realloc.</dd> 
<dt>Tcl_DString <i>*dsPtr</i> (in)</dt> 
<dd>Initialized DString pointer. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures provide a platform and compiler independent interface for memory allocation. Programs that need to transfer ownership of memory blocks between Tcl and other modules should use these routines rather than the native <b>malloc()</b> and <b>free()</b> routines provided by the C run-time library.</p>
<p><b>Tcl_Alloc</b> returns a pointer to a block of at least <i>size</i> bytes suitably aligned for any use.</p>
<p><b>Tcl_Free</b> makes the space referred to by <i>ptr</i> available for further allocation.</p>
<p><b>Tcl_Realloc</b> changes the size of the block pointed to by <i>ptr</i> to <i>size</i> bytes and returns a pointer to the new block. The contents will be unchanged up to the lesser of the new and old sizes. The returned location may be different from <i>ptr</i>. If <i>ptr</i> is NULL, this is equivalent to calling <b>Tcl_Alloc</b> with just the <i>size</i> argument.</p>
<p><b>Tcl_AttemptAlloc</b> and <b>Tcl_AttemptRealloc</b> are identical in function to <b>Tcl_Alloc</b> and <b>Tcl_Realloc</b>, except that <b>Tcl_AttemptAlloc</b> and <b>Tcl_AttemptRealloc</b> will not cause the Tcl interpreter to <b>panic</b> if the memory allocation fails. If the allocation fails, these functions will return NULL. Note that on some platforms, but not all, attempting to allocate a zero-sized block of memory will also cause these functions to return NULL.</p>
<p>The procedures <b>ckalloc</b>, <b>ckfree</b>, <b>ckrealloc</b>, <b>attemptckalloc</b>, and <b>attemptckrealloc</b> are implemented as macros. Normally, they are synonyms for the corresponding procedures documented on this page. When Tcl and all modules calling Tcl are compiled with <b>TCL_MEM_DEBUG</b> defined, however, these macros are redefined to be special debugging versions of these procedures. To support Tcl's memory debugging within a module, use the macros rather than direct calls to <b>Tcl_Alloc</b>, etc.</p>
<p><b>Tcl_GetMemoryInfo</b> appends a list-of-lists of memory stats to the provided DString. This function cannot be used in stub-enabled extensions, and it is only available if Tcl is compiled with the threaded memory allocator.</p>
 <h2>KEYWORDS</h2>
<p>alloc, allocation, free, malloc, memory, realloc, TCL_MEM_DEBUG</p>
