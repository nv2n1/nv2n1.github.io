---
title: "pmem2_badblock_context_delete(3)"
name: "pmem2_badblock_context_delete"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_badblock_context_delete/"
description: "pmem2_badblock_context_new(), pmem2_badblock_context_delete() – allocate and free a context for pmem2_badblock_next() and pmem2_badblock_clear() operations"
---

<p><b>pmem2_badblock_context_new</b>(), <b>pmem2_badblock_context_delete</b>() - allocate and free a context for <b>pmem2_badblock_next</b>() and <b>pmem2_badblock_clear</b>() operations</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_source;
struct pmem2_badblock_context;
int pmem2_badblock_context_new(
        struct pmem2_badblock_context **bbctx,
        const struct pmem2_source *src);
void pmem2_badblock_context_delete(
        struct pmem2_badblock_context **bbctx);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_badblock_context_new</b>() function instantiates a new (opaque) bad block context structure, <i>pmem2_badblock_context</i>, which is used to read and clear bad blocks (by <b>pmem2_badblock_next</b>() and <b>pmem2_badblock_clear</b>()). The function returns the bad block context through the pointer in <i>*bbctx</i>.</p>
<p>New bad block context structure is initialized with values read from the source given as the first argument (<i>src</i>).</p>
<p>A bad block is an uncorrectable media error - a part of a storage media that is either inaccessible or unwritable due to permanent physical damage. In case of memory-mapped I/O, if a process tries to access (read or write) the corrupted block, it will be terminated by the SIGBUS signal.</p>
<p>The <b>pmem2_badblock_context_delete</b>() function frees <i>*bbctx</i> returned by <b>pmem2_badblock_context_new</b>() and sets <i>*bbctx</i> to NULL. If <i>*bbctx</i> is NULL, no operation is performed.</p>
<p>It is not supported on Windows.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_badblock_context_new</b>() function returns 0 on success or a negative error code on failure.</p>
<p>The <b>pmem2_badblock_context_new</b>() sets <i>*bbctx</i> to NULL on failure.</p>
<p>The <b>pmem2_badblock_context_delete</b>() does not return any value.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_badblock_context_new</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - <i>src</i> is not a regular file nor a character device.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_DAX_REGION_NOT_FOUND</b> - cannot find a DAX region for the given <i>src</i>.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_CANNOT_READ_BOUNDS</b> - cannot read offset or size of the namespace of the given <i>src</i>.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_NOSUPP</b> - on Windows or when the OS does not support this functionality</dd> 
<dt>•</dt> 
<dd><b>-ENOMEM</b> - out of memory</dd> 
<dt>•</dt> 
<dd><b>-errno</b> - set by failing <b>ndctl_new</b>, while trying to create a new ndctl context.</dd> 
<dt>•</dt> 
<dd><b>-errno</b> - set by failing <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), while trying to validate the file descriptor of <i>src</i>.</dd> 
<dt>•</dt> 
<dd><b>-errno</b> - set by failing <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3), while trying to get the canonicalized absolute sysfs pathname of DAX device given in <i>src</i>.</dd> 
<dt>•</dt> 
<dd><b>-errno</b> - set by failing <b><a href="/docs/linux/man/2-open/">open</a></b>(2), while trying to open the FSDAX device matching with the <i>src</i>.</dd> 
<dt>•</dt> 
<dd><b>-errno</b> - set by failing <b><a href="/docs/linux/man/2-read/">read</a></b>(2), while trying to read from the FSDAX device matching with the <i>src</i>.</dd> 
<dt>•</dt> 
<dd><b>-errno</b> - set by failing <b>ndctl_region_get_resource</b>, while reading an offset of the region of the given <i>src</i>.</dd> 
<dt>•</dt> 
<dd><b>-errno</b> - set by failing <b>fiemap <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2)</b>, while reading file extents of the given <i>src</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pmem2_badblock_next</b>(3), <b>pmem2_badblock_clear</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
