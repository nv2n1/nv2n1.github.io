---
title: "libpmemobj(7)"
name: "libpmemobj"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpmemobj/"
description: "libpmemobj – persistent memory transactional object store"
---

<p><b>libpmemobj</b> - persistent memory transactional object store</p> <p>NOTE: Support for Windows and FreeBSD deprecated since PMDK 1.13.0 release and will be removed in the PMDK 1.14.0 release.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemobj.h&gt;
cc -std=gnu99 ... -lpmemobj -lpmem
    </pre> </dd>
</dl><h3>Library API versioning:</h3><dl> 
 
<dd> <pre>const char *pmemobj_check_version(
    unsigned major_required,
    unsigned minor_required);
    </pre> </dd>
</dl><h3>Managing library behavior:</h3><dl> 
 
<dd> <pre>void pmemobj_set_funcs(
    void *(*malloc_func)(size_t size),
    void (*free_func)(void *ptr),
    void *(*realloc_func)(void *ptr, size_t size),
    char *(*strdup_func)(const char *s));
    </pre> </dd>
</dl><h3>Error handling:</h3><dl> 
 
<dd> <pre>const char *pmemobj_errormsg(void);
    </pre> </dd>
</dl><h3>Other library functions:</h3><p>A description of other libpmemobj functions can be found on the following manual pages:</p><dl> 
<dt>•</dt> 
<dd>control and statistics: <b><a href="/docs/linux/man/3-pmemobj_ctl_get/">pmemobj_ctl_get</a></b>(3)</dd> 
<dt>•</dt> 
<dd>create, open, close and validate: <b><a href="/docs/linux/man/3-pmemobj_open/">pmemobj_open</a></b>(3)</dd> 
<dt>•</dt> 
<dd>low-level memory manipulation: <b><a href="/docs/linux/man/3-pmemobj_memcpy_persist/">pmemobj_memcpy_persist</a></b>(3)</dd> 
<dt>•</dt> 
<dd>locking: <b><a href="/docs/linux/man/3-pmemobj_mutex_zero/">pmemobj_mutex_zero</a></b>(3)</dd> 
<dt>•</dt> 
<dd>persistent object identifier: <b><a href="/docs/linux/man/3-oid_is_null/">OID_IS_NULL</a></b>(3)</dd> 
<dt>•</dt> 
<dd>type-safety: <b>TOID_DECLARE</b>(3)</dd> 
<dt>•</dt> 
<dd>layout declaration: <b><a href="/docs/linux/man/3-pobj_layout_begin/">POBJ_LAYOUT_BEGIN</a></b>(3)</dd> 
<dt>•</dt> 
<dd>non-transactional atomic allocations: <b><a href="/docs/linux/man/3-pmemobj_alloc/">pmemobj_alloc</a></b>(3)</dd> 
<dt>•</dt> 
<dd>root object management: <b><a href="/docs/linux/man/3-pmemobj_root/">pmemobj_root</a></b>(3)</dd> 
<dt>•</dt> 
<dd>object containers: <b><a href="/docs/linux/man/3-pmemobj_first/">pmemobj_first</a></b>(3)</dd> 
<dt>•</dt> 
<dd>non-transactional persistent atomic circular doubly-linked list: <b><a href="/docs/linux/man/3-pmemobj_list_insert/">pmemobj_list_insert</a></b>(3), <b><a href="/docs/linux/man/3-pobj_list_head/">POBJ_LIST_HEAD</a></b>(3)</dd> 
<dt>•</dt> 
<dd>transactional object manipulation: <b><a href="/docs/linux/man/3-pmemobj_tx_begin/">pmemobj_tx_begin</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_tx_add_range/">pmemobj_tx_add_range</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_tx_alloc/">pmemobj_tx_alloc</a></b>(3)</dd> 
<dt>•</dt> 
<dd>delayed atomicity actions: <b><a href="/docs/linux/man/3-pmemobj_action/">pmemobj_action</a></b>(3) (EXPERIMENTAL)</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libpmemobj</b> provides a transactional object store in <i>persistent memory</i> (pmem) for applications that require transactions and persistent memory management using direct access storage (DAX), which is storage that supports load/store access without paging blocks from a block storage device. Some types of <i>non-volatile memory DIMMs</i> (NVDIMMs) provide this type of byte addressable access to storage. A <i>persistent memory aware file system</i> is typically used to expose the direct access to applications. Memory mapping a file from this type of file system results in load/store, non-paged access to pmem. <b>libpmemobj</b> builds on this type of memory mapped file using the low-level pmem support provided by <b>libpmem</b>(7), handling the transactional updates, flushing changes to persistence, and managing recovery for the application.</p>
<p><b>libpmemobj</b> requires the <b>-std=gnu99</b> compilation flag to build properly.</p>
<p><b>libpmemobj</b> is one of a collection of persistent memory libraries available. The others are:</p>
<dl> 
<dt>•</dt> 
<dd><b>libpmemblk</b>(7), providing pmem-resident arrays of fixed-sized blocks with atomic updates.</dd> 
<dt>•</dt> 
<dd><b>libpmemlog</b>(7), providing a pmem-resident log file.</dd> 
<dt>•</dt> 
<dd><b>libpmem</b>(7), low-level persistent memory support.</dd>
</dl>
<p>Under normal usage, <b>libpmemobj</b> will never print messages or intentionally cause the process to exit. The only exception to this is the debugging information, when enabled, as described under <b>DEBUGGING AND ERROR HANDLING</b>, below.</p> <h2>LIBRARY API VERSIONING</h2>
<p>This section describes how the library API is versioned, allowing applications to work with an evolving API.</p>
<p>The <b>pmemobj_check_version</b>() function is used to see if the installed <b>libpmemobj</b> supports the version of the library API required by an application. The easiest way to do this is for the application to supply the compile-time version information, supplied by defines in <b>&lt;libpmemobj.h&gt;</b>, like this:</p>
<dl> 
 
<dd> <pre>reason = pmemobj_check_version(PMEMOBJ_MAJOR_VERSION,
                               PMEMOBJ_MINOR_VERSION);
if (reason != NULL) {
    /* version check failed, reason string tells you why */
}
    </pre> </dd>
</dl>
<p>Any mismatch in the major version number is considered a failure, but a library with a newer minor version number will pass this check since increasing minor versions imply backwards compatibility.</p>
<p>An application can also check specifically for the existence of an interface by checking for the version where that interface was introduced. These versions are documented in this man page as follows: unless otherwise specified, all interfaces described here are available in version 1.0 of the library. Interfaces added after version 1.0 will contain the text <i>introduced</i> <i>in version x.y</i> in the section of this manual describing the feature.</p>
<p>On success, <b>pmemobj_check_version</b>() returns NULL. Otherwise, the return value is a static string describing the reason the version check failed. The string returned by <b>pmemobj_check_version</b>() must not be modified or freed.</p> <h2>MANAGING LIBRARY BEHAVIOR</h2>
<p>The <b>pmemobj_set_funcs</b>() function allows an application to override memory allocation calls used internally by <b>libpmemobj</b>. Passing in NULL for any of the handlers will cause the <b>libpmemobj</b> default function to be used. The library does not make heavy use of the system malloc functions, but it does allocate approximately 4-8 kilobytes for each memory pool in use.</p>
<p>By default, <b>libpmemobj</b> supports up to 1024 parallel transactions/allocations. For debugging purposes it is possible to decrease this value by setting the <b>PMEMOBJ_NLANES</b> environment variable to the desired limit.</p> <h2>DEBUGGING AND ERROR HANDLING</h2>
<p>If an error is detected during the call to a <b>libpmemobj</b> function, the application may retrieve an error message describing the reason for the failure from <b>pmemobj_errormsg</b>(). This function returns a pointer to a static buffer containing the last error message logged for the current thread. If <i>errno</i> was set, the error message may include a description of the corresponding error code as returned by <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3). The error message buffer is thread-local; errors encountered in one thread do not affect its value in other threads. The buffer is never cleared by any library function; its content is significant only when the return value of the immediately preceding call to a <b>libpmemobj</b> function indicated an error, or if <i>errno</i> was set. The application must not modify or free the error message string, but it may be modified by subsequent calls to other library functions.</p>
<p>Two versions of <b>libpmemobj</b> are typically available on a development system. The normal version, accessed when a program is linked using the <b>-lpmemobj</b> option, is optimized for performance. That version skips checks that impact performance and never logs any trace information or performs any run-time assertions.</p>
<p>A second version of <b>libpmemobj</b>, accessed when a program uses the libraries under <b>/usr/lib/pmdk_debug</b>, contains run-time assertions and trace points. The typical way to access the debug version is to set the environment variable <b>LD_LIBRARY_PATH</b> to <b>/usr/lib/pmdk_debug</b> or <b>/usr/lib64/pmdk_debug</b>, as appropriate. Debugging output is controlled using the following environment variables. These variables have no effect on the non-debug version of the library.</p> <p>NOTE: On Debian/Ubuntu systems, this extra debug version of the library is shipped in the respective <b>-debug</b> Debian package and placed in the <b>/usr/lib/$ARCH/pmdk_dbg/</b> directory.</p> <dl> 
<dt>•</dt> 
<dd><b>PMEMOBJ_LOG_LEVEL</b></dd>
</dl>
<p>The value of <b>PMEMOBJ_LOG_LEVEL</b> enables trace points in the debug version of the library, as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>0</b> - This is the default level when <b>PMEMOBJ_LOG_LEVEL</b> is not set. No log messages are emitted at this level.</dd> 
<dt>•</dt> 
<dd><b>1</b> - Additional details on any errors detected are logged, in addition to returning the <i>errno</i>-based errors as usual. The same information may be retrieved using <b>pmemobj_errormsg</b>().</dd> 
<dt>•</dt> 
<dd><b>2</b> - A trace of basic operations is logged.</dd> 
<dt>•</dt> 
<dd><b>3</b> - Enables a very verbose amount of function call tracing in the library.</dd> 
<dt>•</dt> 
<dd><b>4</b> - Enables voluminous and fairly obscure tracing information that is likely only useful to the <b>libpmemobj</b> developers.</dd>
</dl>
<p>Unless <b>PMEMOBJ_LOG_FILE</b> is set, debugging output is written to <i>stderr</i>.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMOBJ_LOG_FILE</b></dd>
</dl>
<p>Specifies the name of a file where all logging information should be written. If the last character in the name is “-”, the <i>PID</i> of the current process will be appended to the file name when the log file is created. If <b>PMEMOBJ_LOG_FILE</b> is not set, logging output is written to <i>stderr</i>.</p>
<p>See also <b>libpmem</b>(7) to get information about other environment variables affecting <b>libpmemobj</b> behavior.</p> <h2>EXAMPLE</h2>
<p>See &lt;https://pmem.io/pmdk/libpmemobj&gt; for examples using the <b>libpmemobj</b> API.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>libpmemobj</b> builds on the persistent memory programming model recommended by the SNIA NVM Programming Technical Work Group: &lt;https://snia.org/nvmp&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-oid_is_null/">OID_IS_NULL</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_alloc/">pmemobj_alloc</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_ctl_exec/">pmemobj_ctl_exec</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_ctl_get/">pmemobj_ctl_get</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_ctl_set/">pmemobj_ctl_set</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_first/">pmemobj_first</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_list_insert/">pmemobj_list_insert</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_memcpy_persist/">pmemobj_memcpy_persist</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_mutex_zero/">pmemobj_mutex_zero</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_open/">pmemobj_open</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_root/">pmemobj_root</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_tx_add_range/">pmemobj_tx_add_range</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_tx_alloc/">pmemobj_tx_alloc</a></b>(3), <b><a href="/docs/linux/man/3-pmemobj_tx_begin/">pmemobj_tx_begin</a></b>(3), <b><a href="/docs/linux/man/3-pobj_layout_begin/">POBJ_LAYOUT_BEGIN</a></b>(3), <b><a href="/docs/linux/man/3-pobj_list_head/">POBJ_LIST_HEAD</a></b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3), <b>TOID_DECLARE</b>(3), <b>libpmem</b>(7), <b>libpmemblk</b>(7), <b>libpmemlog</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
