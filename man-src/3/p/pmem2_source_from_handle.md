---
title: "pmem2_source_from_handle(3)"
name: "pmem2_source_from_handle"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_source_from_handle/"
description: "pmem2_source_from_fd(), pmem2_source_from_handle(), pmem2_source_delete() – creates or deletes an instance of persistent memory data source"
---

<p><b>pmem2_source_from_fd</b>(), <b>pmem2_source_from_handle</b>(), <b>pmem2_source_delete</b>() - creates or deletes an instance of persistent memory data source</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
int pmem2_source_from_fd(struct pmem2_source *src, int fd);
int pmem2_source_from_handle(struct pmem2_source *src, HANDLE handle); /* Windows only */
int pmem2_source_delete(struct pmem2_source **src);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>On Linux the <b>pmem2_source_from_fd</b>() function validates the file descriptor and instantiates a new *struct pmem2_source** object describing the data source.</p>
<p>On Windows the <b>pmem2_source_from_fd</b>() function converts a file descriptor to a file handle (using **_get_osfhandle<b>()), and passes</b> <b>it to </b>pmem2_source_from_handle<b>(). By default</b> <b></b>_get_osfhandle<b>() calls abort() in case of invalid file</b> <b>descriptor, but this behavior can be suppressed by</b> <b></b>_set_abort_behavior<b>() and </b>SetErrorMode**() functions. Please check MSDN documentation for more information about Windows CRT error handling.</p>
<p><i>fd</i> must be opened with <i>O_RDONLY</i> or <i>O_RDWR</i> mode, but on Windows it is not validated.</p>
<p>If <i>fd</i> is invalid, then the function fails.</p>
<p>The <b>pmem2_source_from_handle</b>() function validates the handle and instantiates a new *struct pmem2_source<b> object describing the</b> <b>data source. If </b><b><i>handle</i></b><b> is </b><b><i>INVALID_HANDLE_VALUE</i></b><b>,</b> <b>then the function fails. The handle has to be created with an access</b> <b>mode of </b><b><i>GENERIC_READ</i></b><b> or </b><b><i>(GENERIC_READ |</i></b> <b><i>GENERIC_WRITE)</i></b><b>. For details please see the </b>CreateFile**() documentation.</p>
<p>The <b>pmem2_source_delete</b>() function frees <i>*src</i> returned by <b>pmem2_source_from_fd</b>() or <b>pmem2_source_from_handle</b>() and sets <i>*src</i> to NULL. If <i>*src</i> is NULL, no operation is performed.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_source_from_fd</b>() and <b>pmem2_source_from_handle</b>() functions return 0 on success or a negative error code on failure.</p>
<p>The <b>pmem2_source_delete</b>() function always returns 0.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_source_from_fd</b>()/<b>pmem2_source_from_handle</b>() functions can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_HANDLE</b> - <i>fd</i> is not an open and valid file descriptor. On Windows the function can <b>abort</b>() on this failure based on CRT’s abort() behavior.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_HANDLE</b> - <i>fd</i> is opened in O_WRONLY mode.</dd>
</dl>
<p>On Linux:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - <i>fd</i> points to a directory, block device, pipe, or socket.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - <i>fd</i> points to a character device other than Device DAX.</dd>
</dl>
<p>On Windows:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - <i>handle</i> points to a resource that is not a regular file.</dd>
</dl>
<p>On Windows <b>pmem2_source_from_fd</b>() can return all errors from the underlying <b>pmem2_source_from_handle</b>() function.</p>
<p>The <b>pmem2_source_from_handle</b>() can return the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_HANDLE</b> - <i>handle</i> points to a resource that is not a file.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - <i>handle</i> points to a directory.</dd>
</dl>
<p>The <b>pmem2_source_from_fd</b>() and <b>pmem2_source_from_handle</b>() functions can also return <b>-ENOMEM</b> in case of insufficient memory to allocate an instance of <i>struct pmem2_source</i>.</p> <h2>CAVEATS</h2>
<p>On non-DAX Windows volumes, <i>fd</i>/<i>handle</i> must remain open while the mapping is in use.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b>pmem2_map_new</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
