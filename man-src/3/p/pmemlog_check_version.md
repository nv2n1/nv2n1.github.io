---
title: "pmemlog_check_version(3)"
name: "pmemlog_check_version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemlog_check_version/"
description: "libpmemlog – persistent memory resident log file (DEPRECATED)"
---

<p><b>libpmemlog</b> - persistent memory resident log file (DEPRECATED)</p> <p>NOTE: Support for Windows and FreeBSD deprecated since PMDK 1.13.0 release and will be removed in the PMDK 1.14.0 release.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemlog.h&gt;
cc ... -lpmemlog -lpmem
    </pre> </dd>
</dl><h3>Library API versioning:</h3><dl> 
 
<dd> <pre>const char *pmemlog_check_version(
    unsigned major_required,
    unsigned minor_required);
    </pre> </dd>
</dl><h3>Managing library behavior:</h3><dl> 
 
<dd> <pre>void pmemlog_set_funcs(
    void *(*malloc_func)(size_t size),
    void (*free_func)(void *ptr),
    void *(*realloc_func)(void *ptr, size_t size),
    char *(*strdup_func)(const char *s));
    </pre> </dd>
</dl><h3>Error handling:</h3><dl> 
 
<dd> <pre>int pmemlog_check(const char *path);
    </pre> </dd>
</dl><h3>Other library functions:</h3><p>A description of other libpmemlog functions can be found on the following manual pages:</p><pre><code>pmemlog_append(3), pmemlog_create(3), pmemlog_ctl_exec(3), pmemlog_ctl_get(3), pmemlog_ctl_set(3), pmemlog_nbyte(3), pmemlog_tell(3)</code></pre><h2>DESCRIPTION</h2>
<p><b>libpmemlog</b> provides a log file in <i>persistent memory</i> (pmem) such that additions to the log are appended atomically. This library is intended for applications using direct access storage (DAX), which is storage that supports load/store access without paging blocks from a block storage device. Some types of <i>non-volatile memory DIMMs</i> (NVDIMMs) provide this type of byte addressable access to storage. A <i>persistent memory aware file system</i> is typically used to expose the direct access to applications. Memory mapping a file from this type of file system results in the load/store, non-paged access to pmem. <b>libpmemlog</b> builds on thistype of memory mapped file.</p>
<p>This library is for applications that need a persistent log file updated atomically (the updates cannot be <i>torn</i> by program interruption such as power failures). This library builds on the low-level pmem support provided by <b>libpmem</b>(7), handling the transactional update of the log, flushing to persistence, and recovery for the application.</p>
<p><b>libpmemlog</b> is one of a collection of persistent memory libraries available. The others are:</p>
<dl> 
<dt>•</dt> 
<dd><b>libpmemobj</b>(7), a general use persistent memory API, providing memory allocation and transactional operations on variable-sized objects.</dd> 
<dt>•</dt> 
<dd><b>libpmemblk</b>(7), providing pmem-resident arrays of fixed-sized blocks with atomic updates.</dd> 
<dt>•</dt> 
<dd><b>libpmem</b>(7), low-level persistent memory support.</dd>
</dl>
<p>Under normal usage, <b>libpmemlog</b> will never print messages or intentionally cause the process to exit. The only exception to this is the debugging information, when enabled, as described under <b>DEBUGGING AND ERROR HANDLING</b> below.</p>
<p>To use the pmem-resident log file provided by <b>libpmemlog</b>, a <i>memory pool</i> is first created. This is done with the <b>pmemlog_create</b>(3) function. The other functions mentioned above in SYNOPSIS section then operate on the resulting log memory pool.</p>
<p>Once created, the memory pool is represented by an opaque handle, of type <i>PMEMlogpool*</i>, which is passed to most of the other functions from <b>libpmemlog</b>. Internally, <b>libpmemlog</b> will use either <b><a href="/docs/linux/man/3-pmem_persist/">pmem_persist</a></b>(3) or <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2) when it needs to flush changes, depending on whether the memory pool appears to be persistent memory or a regular file (see the <b><a href="/docs/linux/man/3-pmem_is_pmem/">pmem_is_pmem</a></b>(3) function in <b>libpmem</b>(7) for more information). There is no need for applications to flush changes directly when using the log memory API provided by <b>libpmemlog</b>.</p> <h2>CAVEATS</h2>
<p><b>libpmemlog</b> relies on the library destructor being called from the main thread. For this reason, all functions that might trigger destruction (e.g. <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3)) should be called in the main thread. Otherwise some of the resources associated with that thread might not be cleaned up properly.</p> <h2>LIBRARY API VERSIONING</h2>
<p>This section describes how the library API is versioned, allowing applications to work with an evolving API.</p>
<p>The <b>pmemlog_check_version</b>() function is used to determine whether the installed <b>libpmemlog</b> supports the version of the library API required by an application. The easiest way to do this is for the application to supply the compile-time version information provided by defines in <b>&lt;libpmemlog.h&gt;</b>, like this:</p>
<dl> 
 
<dd> <pre>reason = pmemlog_check_version(PMEMLOG_MAJOR_VERSION,
                               PMEMLOG_MINOR_VERSION);
if (reason != NULL) {
    /* version check failed, reason string tells you why */
}
    </pre> </dd>
</dl>
<p>Any mismatch in the major version number is considered a failure, but a library with a newer minor version number will pass this check since increasing minor versions imply backwards compatibility.</p>
<p>An application can also check specifically for the existence of an interface by checking for the version where that interface was introduced. These versions are documented in this man page as follows: unless otherwise specified, all interfaces described here are available in version 1.0 of the library. Interfaces added after version 1.0 will contain the text <i>introduced</i> <i>in version x.y</i> in the section of this manual describing the feature.</p>
<p>On success, <b>pmemlog_check_version</b>() returns NULL. Otherwise, the return value is a static string describing the reason the version check failed. The string returned by <b>pmemlog_check_version</b>() must not be modified or freed.</p> <h2>MANAGING LIBRARY BEHAVIOR</h2>
<p>The <b>pmemlog_set_funcs</b>() function allows an application to override memory allocation calls used internally by <b>libpmemlog</b>. Passing in NULL for any of the handlers will cause the <b>libpmemlog</b> default function to be used. The library does not make heavy use of the system malloc functions, but it does allocate approximately 4-8 kilobytes for each memory pool in use.</p> <h2>DEBUGGING AND ERROR HANDLING</h2>
<p>The <b>pmemlog_errormsg</b>() function returns a pointer to a static buffer containing the last error message logged for the current thread. If <i>errno</i> was set, the error message may include a description of the corresponding error code as returned by <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3). The error message buffer is thread-local; errors encountered in one thread do not affect its value in other threads. The buffer is never cleared by any library function; its content is significant only when the return value of the immediately preceding call to a <b>libpmemlog</b> function indicated an error, or if <i>errno</i> was set. The application must not modify or free the error message string, but it may be modified by subsequent calls to other library functions.</p>
<p>Two versions of <b>libpmemlog</b> are typically available on a development system. The normal version, accessed when a program is linked using the <b>-lpmemlog</b> option, is optimized for performance. That version skips checks that impact performance and never logs any trace information or performs any run-time assertions.</p>
<p>A second version of <b>libpmemlog</b>, accessed when a program uses the libraries under <b>/usr/lib/pmdk_debug</b>, contains run-time assertions and trace points. The typical way to access the debug version is to set the environment variable <b>LD_LIBRARY_PATH</b> to <b>/usr/lib/pmdk_debug</b> or <b>/usr/lib64/pmdk_debug</b>, as appropriate. Debugging output is controlled using the following environment variables. These variables have no effect on the non-debug version of the library.</p> <p>NOTE: On Debian/Ubuntu systems, this extra debug version of the library is shipped in the respective <b>-debug</b> Debian package and placed in the <b>/usr/lib/$ARCH/pmdk_dbg/</b> directory.</p> <dl> 
<dt>•</dt> 
<dd><b>PMEMLOG_LOG_LEVEL</b></dd>
</dl>
<p>The value of <b>PMEMLOG_LOG_LEVEL</b> enables trace points in the debug version of the library, as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>0</b> - This is the default level when <b>PMEMLOG_LOG_LEVEL</b> is not set. No log messages are emitted at this level.</dd> 
<dt>•</dt> 
<dd><b>1</b> - Additional details on any errors detected are logged, in addition to returning the <i>errno</i>-based errors as usual. The same information may be retrieved using <b>pmemlog_errormsg</b>().</dd> 
<dt>•</dt> 
<dd><b>2</b> - A trace of basic operations is logged.</dd> 
<dt>•</dt> 
<dd><b>3</b> - Enables a very verbose amount of function call tracing in the library.</dd> 
<dt>•</dt> 
<dd><b>4</b> - Enables voluminous and fairly obscure tracing information that is likely only useful to the <b>libpmemlog</b> developers.</dd>
</dl>
<p>Unless <b>PMEMLOG_LOG_FILE</b> is set, debugging output is written to <i>stderr</i>.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMLOG_LOG_FILE</b></dd>
</dl>
<p>Specifies the name of a file name where all logging information should be written. If the last character in the name is “-”, the <i>PID</i> of the current process will be appended to the file name when the log file is created. If <b>PMEMLOG_LOG_FILE</b> is not set, logging output is written to <i>stderr</i>.</p>
<p>See also <b>libpmem</b>(7) for information about other environment variables affecting <b>libpmemlog</b> behavior.</p> <h2>EXAMPLE</h2>
<p>The following example illustrates how the <b>libpmemlog</b> API is used.</p>
<dl> 
 
<dd> <pre>#include &lt;stdio.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;errno.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;string.h&gt;
#include &lt;libpmemlog.h&gt;
/* size of the pmemlog pool -- 1 GB */
#define POOL_SIZE ((size_t)(1 &lt;&lt; 30))
/*
 * printit -- log processing callback for use with pmemlog_walk()
 */
int
printit(const void *buf, size_t len, void *arg)
{
    fwrite(buf, len, 1, stdout);
    return 0;
}
int
main(int argc, char *argv[])
{
    const char path[] = &quot;/pmem-fs/myfile&quot;;
    PMEMlogpool *plp;
    size_t nbyte;
    char *str;
    /* create the pmemlog pool or open it if it already exists */
    plp = pmemlog_create(path, POOL_SIZE, 0666);
    if (plp == NULL)
        plp = pmemlog_open(path);
    if (plp == NULL) {
        perror(path);
        exit(1);
    }
    /* how many bytes does the log hold? */
    nbyte = pmemlog_nbyte(plp);
    printf(&quot;log holds %zu bytes&quot;, nbyte);
    /* append to the log... */
    str = &quot;This is the first string appended&quot;;
    if (pmemlog_append(plp, str, strlen(str)) &lt; 0) {
        perror(&quot;pmemlog_append&quot;);
        exit(1);
    }
    str = &quot;This is the second string appended&quot;;
    if (pmemlog_append(plp, str, strlen(str)) &lt; 0) {
        perror(&quot;pmemlog_append&quot;);
        exit(1);
    }
    /* print the log contents */
    printf(&quot;log contains:&quot;);
    pmemlog_walk(plp, 0, printit, NULL);
    pmemlog_close(plp);
}
    </pre> </dd>
</dl>
<p>See &lt;https://pmem.io/pmdk/libpmemlog&gt; for more examples using the <b>libpmemlog</b> API.</p> <h2>BUGS</h2>
<p>Unlike <b>libpmemobj</b>(7), data replication is not supported in <b>libpmemlog</b>. Thus, specifying replica sections in pool set files is not allowed.</p> <h2>NOTE</h2> <p>NOTICE: The <b>libpmemlog</b> library is deprecated since PMDK 1.13.0 release and will be removed in the PMDK 1.14.0 release.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>libpmemlog</b> builds on the persistent memory programming model recommended by the SNIA NVM Programming Technical Work Group: &lt;https://snia.org/nvmp&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), <b>pmemlog_append</b>(3), <b>pmemlog_create</b>(3), <b>pmemlog_ctl_exec</b>(3), <b>pmemlog_ctl_get</b>(3), <b>pmemlog_ctl_set</b>(3), <b>pmemlog_nbyte</b>(3), <b>pmemlog_tell</b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3), <b>libpmem</b>(7), <b>libpmemblk</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
