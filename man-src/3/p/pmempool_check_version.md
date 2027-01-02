---
title: "pmempool_check_version(3)"
name: "pmempool_check_version"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmempool_check_version/"
description: "libpmempool – persistent memory pool management library"
---

<p><b>libpmempool</b> - persistent memory pool management library</p> <p>NOTE: Support for Windows and FreeBSD deprecated since PMDK 1.13.0 release and will be removed in the PMDK 1.14.0 release.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmempool.h&gt;
cc -std=gnu99 ... -lpmempool -lpmem
    </pre> </dd>
</dl><h3>Library API versioning:</h3><dl> 
 
<dd> <pre>const char *pmempool_check_version(
    unsigned major_required,
    unsigned minor_required);
    </pre> </dd>
</dl><h3>Error handling:</h3><dl> 
 
<dd> <pre>const char *pmempool_errormsg(void);
    </pre> </dd>
</dl><h3>Other library functions:</h3><p>A description of other libpmempool functions can be found on the following manual pages:</p><dl> 
<dt>•</dt> 
<dd>health check functions: <b>pmempool_check_init</b>(3)</dd> 
<dt>•</dt> 
<dd>pool set synchronization and transformation: <b>pmempool_sync</b>(3)</dd> 
<dt>•</dt> 
<dd>pool set management functions: <b>pmempool_rm</b>(3)</dd> 
<dt>•</dt> 
<dd>toggle or query pool set features: <b>pmempool_feature_query</b>(3)</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libpmempool</b> provides a set of utilities for off-line analysis and manipulation of a <i>pool</i>. A <i>pool</i> in this manpage means a pmemobj pool, pmemblk pool, pmemlog pool or BTT layout, independent of the underlying storage. Some <b>libpmempool</b> functions are required to work without any impact on the <i>pool</i> but some may create a new or modify an existing <i>pool</i>.</p>
<p><b>libpmempool</b> is for applications that need high reliability or built-in troubleshooting. It may be useful for testing and debugging purposes also.</p>
<p><b>libpmempool</b> introduces functionality of pool set health check, synchronization, transformation and removal.</p> <h2>CAVEATS</h2>
<p><b>libpmempool</b> relies on the library destructor being called from the main thread. For this reason, all functions that might trigger destruction (e.g. <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3)) should be called in the main thread. Otherwise some of the resources associated with that thread might not be cleaned up properly.</p>
<p><b>libpmempool</b> requires the <b>-std=gnu99</b> compilation flag to build properly.</p> <h2>LIBRARY API VERSIONING</h2>
<p>This section describes how the library API is versioned, allowing applications to work with an evolving API.</p>
<p>The <b>pmempool_check_version</b>() function is used to see if the installed <b>libpmempool</b> supports the version of the library API required by an application. The easiest way to do this for the application is to supply the compile-time version information, supplied by defines in <b>&lt;libpmempool.h&gt;</b>, like this:</p>
<dl> 
 
<dd> <pre>reason = pmempool_check_version(PMEMPOOL_MAJOR_VERSION,
                                PMEMPOOL_MINOR_VERSION);
if (reason != NULL) {
    /* version check failed, reason string tells you why */
}
    </pre> </dd>
</dl>
<p>Any mismatch in the major version number is considered a failure, but a library with a newer minor version number will pass this check since increasing minor versions imply backwards compatibility.</p>
<p>An application can also check specifically for the existence of an interface by checking for the version where that interface was introduced. These versions are documented in this man page as follows: unless otherwise specified, all interfaces described here are available in version 1.0 of the library. Interfaces added after version 1.0 will contain the text <i>introduced</i> <i>in version x.y</i> in the section of this manual describing the feature.</p>
<p>When the version check performed by <b>pmempool_check_version</b>() is successful, the return value is NULL. Otherwise the return value is a static string describing the reason for failing the version check. The string returned by <b>pmempool_check_version</b>() must not be modified or freed.</p> <h2>DEBUGGING AND ERROR HANDLING</h2>
<p>If an error is detected during the call to a <b>libpmempool</b> function, the application may retrieve an error message describing the reason for the failure from <b>pmempool_errormsg</b>(). This function returns a pointer to a static buffer containing the last error message logged for the current thread. If <i>errno</i> was set, the error message may include a description of the corresponding error code as returned by <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3). The error message buffer is thread-local; errors encountered in one thread do not affect its value in other threads. The buffer is never cleared by any library function; its content is significant only when the return value of the immediately preceding call to a <b>libpmempool</b> function indicated an error, or if <i>errno</i> was set. The application must not modify or free the error message string, but it may be modified by subsequent calls to other library functions.</p>
<p>Two versions of <b>libpmempool</b> are typically available on a development system. The normal version, accessed when a program is linked using the <b>-lpmempool</b> option, is optimized for performance. That version skips checks that impact performance and never logs any trace information or performs any run-time assertions.</p>
<p>A second version of <b>libpmempool</b>, accessed when a program uses the libraries under <b>/usr/lib/pmdk_debug</b>, contains run-time assertions and trace points. The typical way to access the debug version is to set the environment variable <b>LD_LIBRARY_PATH</b> to <b>/usr/lib/pmdk_debug</b> or <b>/usr/lib64/pmdk_debug</b>, as appropriate. Debugging output is controlled using the following environment variables. These variables have no effect on the non-debug version of the library.</p> <p>NOTE: On Debian/Ubuntu systems, this extra debug version of the library is shipped in the respective <b>-debug</b> Debian package and placed in the <b>/usr/lib/$ARCH/pmdk_dbg/</b> directory.</p> <dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_LOG_LEVEL</b></dd>
</dl>
<p>The value of <b>PMEMPOOL_LOG_LEVEL</b> enables trace points in the debug version of the library, as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>0</b> - This is the default level when <b>PMEMPOOL_LOG_LEVEL</b> is not set. No log messages are emitted at this level.</dd> 
<dt>•</dt> 
<dd><b>1</b> - Additional details on any errors detected are logged (in addition to returning the <i>errno</i>-based errors as usual). The same information may be retrieved using <b>pmempool_errormsg</b>().</dd> 
<dt>•</dt> 
<dd><b>2</b> - A trace of basic operations is logged.</dd> 
<dt>•</dt> 
<dd><b>3</b> - Enables a very verbose amount of function call tracing in the library.</dd> 
<dt>•</dt> 
<dd><b>4</b> - Enables voluminous and fairly obscure tracing information that is likely only useful to the <b>libpmempool</b> developers.</dd>
</dl>
<p>Unless <b>PMEMPOOL_LOG_FILE</b> is set, debugging output is written to <i>stderr</i>.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_LOG_FILE</b></dd>
</dl>
<p>Specifies the name of a file where all logging information should be written. If the last character in the name is “-”, the <i>PID</i> of the current process will be appended to the file name when the log file is created. If <b>PMEMPOOL_LOG_FILE</b> is not set, output is written to <i>stderr</i>.</p> <h2>EXAMPLE</h2>
<p>The following example illustrates how the <b>libpmempool</b> API is used. The program detects the type and checks consistency of given pool. If there are any issues detected, the pool is automatically repaired.</p>
<dl> 
 
<dd> <pre>#include &lt;stddef.h&gt;
#include &lt;unistd.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;libpmempool.h&gt;
#define PATH &quot;./pmem-fs/myfile&quot;
#define CHECK_FLAGS (PMEMPOOL_CHECK_FORMAT_STR|PMEMPOOL_CHECK_REPAIR|\
                     PMEMPOOL_CHECK_VERBOSE)
int
main(int argc, char *argv[])
{
    PMEMpoolcheck *ppc;
    struct pmempool_check_status *status;
    enum pmempool_check_result ret;
    /* arguments for check */
    struct pmempool_check_args args = {
        .path       = PATH,
        .backup_path    = NULL,
        .pool_type  = PMEMPOOL_POOL_TYPE_DETECT,
        .flags      = CHECK_FLAGS
    };
    /* initialize check context */
    if ((ppc = pmempool_check_init(&amp;args, sizeof(args))) == NULL) {
        perror(&quot;pmempool_check_init&quot;);
        exit(EXIT_FAILURE);
    }
    /* perform check and repair, answer 'yes' for each question */
    while ((status = pmempool_check(ppc)) != NULL) {
        switch (status-&gt;type) {
        case PMEMPOOL_CHECK_MSG_TYPE_ERROR:
            printf(&quot;%s\n&quot;, status-&gt;str.msg);
            break;
        case PMEMPOOL_CHECK_MSG_TYPE_INFO:
            printf(&quot;%s\n&quot;, status-&gt;str.msg);
            break;
        case PMEMPOOL_CHECK_MSG_TYPE_QUESTION:
            printf(&quot;%s\n&quot;, status-&gt;str.msg);
            status-&gt;str.answer = &quot;yes&quot;;
            break;
        default:
            pmempool_check_end(ppc);
            exit(EXIT_FAILURE);
        }
    }
    /* finalize the check and get the result */
    ret = pmempool_check_end(ppc);
    switch (ret) {
        case PMEMPOOL_CHECK_RESULT_CONSISTENT:
        case PMEMPOOL_CHECK_RESULT_REPAIRED:
            return 0;
        default:
            return 1;
    }
}
    </pre> </dd>
</dl>
<p>See &lt;https://pmem.io/pmdk/libpmempool&gt; for more examples using the <b>libpmempool</b> API.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>libpmempool</b> builds on the persistent memory programming model recommended by the SNIA NVM Programming Technical Work Group: &lt;https://snia.org/nvmp&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3), <b>pmempool_check_init</b>(3), <b>pmempool_feature_query</b>(3), <b>pmempool_rm</b>(3), <b>pmempool_sync</b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3), <b>libpmem</b>(7), <b>libpmemblk</b>(7), <b>libpmemlog</b>(7), <b>libpmemobj</b>(7)<b> and </b>&lt;https://pmem.io&gt;**</p>
