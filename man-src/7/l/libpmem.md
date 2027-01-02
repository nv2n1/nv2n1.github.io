---
title: "libpmem(7)"
name: "libpmem"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpmem/"
description: "libpmem – persistent memory support library"
---

<p><b>libpmem</b> - persistent memory support library</p> <p>NOTE: Support for Windows and FreeBSD are deprecated since PMDK 1.13.0 release and will be removed in the PMDK 1.14.0 release.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem.h&gt;
cc ... -lpmem
    </pre> </dd>
</dl><h3>Library API versioning:</h3><dl> 
 
<dd> <pre>const char *pmem_check_version(
    unsigned major_required,
    unsigned minor_required);
    </pre> </dd>
</dl><h3>Error handling:</h3><dl> 
 
<dd> <pre>const char *pmem_errormsg(void);
    </pre> </dd>
</dl><h3>Other library functions:</h3><p>A description of other libpmem functions can be found on the following manual pages:</p><dl> 
<dt>•</dt> 
<dd>most commonly used functions: <b><a href="/docs/linux/man/3-pmem_is_pmem/">pmem_is_pmem</a></b>(3)</dd> 
<dt>•</dt> 
<dd>partial flushing operations: <b><a href="/docs/linux/man/3-pmem_flush/">pmem_flush</a></b>(3)</dd> 
<dt>•</dt> 
<dd>copying to persistent memory: <b><a href="/docs/linux/man/3-pmem_memmove_persist/">pmem_memmove_persist</a></b>(3)</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libpmem</b> provides low-level <i>persistent memory</i> (pmem) support for applications using direct access storage (DAX), which is storage that supports load/store access without paging blocks from a block storage device. Some types of <i>non-volatile memory DIMMs</i> (NVDIMMs) provide this type of byte addressable access to storage. A <i>persistent memory aware file system</i> is typically used to expose the direct access to applications. Memory mapping a file from this type of file system results in the load/store, non-paged access to pmem.</p>
<p>This library is for applications that use persistent memory directly, without the help of any library-supplied transactions or memory allocation. Higher-level libraries that build on <b>libpmem</b> are available and are recommended for most applications, see:</p>
<dl> 
<dt>•</dt> 
<dd><b>libpmemobj</b>(7), a general use persistent memory API, providing memory allocation and transactional operations on variable-sized objects.</dd> 
<dt>•</dt> 
<dd><b>libpmemblk</b>(7), providing pmem-resident arrays of fixed-sized blocks with atomic updates.</dd> 
<dt>•</dt> 
<dd><b>libpmemlog</b>(7), providing a pmem-resident log file.</dd>
</dl>
<p>Under normal usage, <b>libpmem</b> will never print messages or intentionally cause the process to exit. The only exception to this is the debugging information, when enabled, as described under <b>DEBUGGING AND ERROR HANDLING</b> below.</p> <h2>CAVEATS</h2>
<p><b>libpmem</b> relies on the library destructor being called from the main thread. For this reason, all functions that might trigger destruction (e.g. <b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3)) should be called in the main thread. Otherwise some of the resources associated with that thread might not be cleaned up properly.</p> <h2>LIBRARY API VERSIONING</h2>
<p>This section describes how the library API is versioned, allowing applications to work with an evolving API.</p>
<p>The <b>pmem_check_version</b>() function is used to determine whether the installed <b>libpmem</b> supports the version of the library API required by an application. The easiest way to do this is for the application to supply the compile-time version information, supplied by defines in <b>&lt;libpmem.h&gt;</b>, like this:</p>
<dl> 
 
<dd> <pre>reason = pmem_check_version(PMEM_MAJOR_VERSION,
                            PMEM_MINOR_VERSION);
if (reason != NULL) {
    /* version check failed, reason string tells you why */
}
    </pre> </dd>
</dl>
<p>Any mismatch in the major version number is considered a failure, but a library with a newer minor version number will pass this check since increasing minor versions imply backwards compatibility.</p>
<p>An application can also check specifically for the existence of an interface by checking for the version where that interface was introduced. These versions are documented in this man page as follows: unless otherwise specified, all interfaces described here are available in version 1.0 of the library. Interfaces added after version 1.0 will contain the text <i>introduced</i> <i>in version x.y</i> in the section of this manual describing the feature.</p>
<p>When the version check performed by <b>pmem_check_version</b>() is successful, the return value is NULL. Otherwise the return value is a static string describing the reason for failing the version check. The string returned by <b>pmem_check_version</b>() must not be modified or freed.</p> <h2>ENVIRONMENT</h2>
<p><b>libpmem</b> can change its default behavior based on the following environment variables. These are largely intended for testing and are not normally required.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_IS_PMEM_FORCE</b>=<i>val</i></dd>
</dl>
<p>If <i>val</i> is 0 (zero), then <b><a href="/docs/linux/man/3-pmem_is_pmem/">pmem_is_pmem</a></b>(3) will always return false. Setting <i>val</i> to 1 causes <b><a href="/docs/linux/man/3-pmem_is_pmem/">pmem_is_pmem</a></b>(3) to always return true. This variable is mostly used for testing but can be used to force pmem behavior on a system where a range of pmem is not detectable as pmem for some reason.</p> <p>NOTE: Unlike the other variables, the value of <b>PMEM_IS_PMEM_FORCE</b> is not queried (and cached) at library initialization time, but on the first call to <b><a href="/docs/linux/man/3-pmem_is_pmem/">pmem_is_pmem</a></b>(3). This means that in case of <b>libpmemlog</b>(7), <b>libpmemblk</b>(7), and <b>libpmemobj</b>(7), <b>PMEM_IS_PMEM_FORCE</b> may still be set or modified by the program until the first attempt to create or open the persistent memory pool.</p> <dl> 
<dt>•</dt> 
<dd><b>PMEM_NO_CLWB</b>=1</dd>
</dl>
<p>Setting this environment variable to 1 forces <b>libpmem</b> to never issue the <b>CLWB</b> instruction on Intel hardware, falling back to other cache flush instructions instead (<b>CLFLUSHOPT</b> or <b>CLFLUSH</b> on Intel hardware). Without this environment variable, <b>libpmem</b> will always use the <b>CLWB</b> instruction for flushing processor caches on platforms that support the instruction. This variable is intended for use during library testing but may be required for some rare cases where using <b>CLWB</b> has a negative impact on performance.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_NO_CLFLUSHOPT</b>=1</dd>
</dl>
<p>Setting this environment variable to 1 forces <b>libpmem</b> to never issue the <b>CLFLUSHOPT</b> instruction on Intel hardware, falling back to the <b>CLFLUSH</b> instructions instead. Without this environment variable, <b>libpmem</b> will always use the <b>CLFLUSHOPT</b> instruction for flushing processor caches on platforms that support the instruction, but where <b>CLWB</b> is not available. This variable is intended for use during library testing.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_NO_FLUSH</b>=1</dd>
</dl>
<p>Setting this environment variable to 1 forces most <b>libpmem</b> functions to never issue any of <b>CLFLUSH</b>, <b>CLFLUSHOPT</b> or <b>CLWB</b> instructions on Intel hardware. The only exceptions are <b><a href="/docs/linux/man/3-pmem_deep_flush/">pmem_deep_flush</a></b>(3) and <b><a href="/docs/linux/man/3-pmem_deep_persist/">pmem_deep_persist</a></b>(3) functions.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_NO_FLUSH</b>=0</dd>
</dl>
<p>Setting this environment variable to 0 forces to always flush CPU caches using one of <b>CLFLUSH</b>, <b>CLFLUSHOPT</b> or <b>CLWB</b> instructions even if <b><a href="/docs/linux/man/3-pmem_has_auto_flush/">pmem_has_auto_flush</a></b>(3) function returns true and the platform supports flushing the processor caches on power loss or system crash.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_NO_MOVNT</b>=1</dd>
</dl>
<p>Setting this environment variable to 1 forces <b>libpmem</b> to never use the <i>non-temporal</i> move instructions on Intel hardware. Without this environment variable, <b>libpmem</b> will use the non-temporal instructions for copying larger ranges to persistent memory on platforms that support the instructions. This variable is intended for use during library testing.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_MOVNT_THRESHOLD</b>=<i>val</i></dd>
</dl>
<p>This environment variable allows overriding the minimum length of the <b><a href="/docs/linux/man/3-pmem_memmove_persist/">pmem_memmove_persist</a></b>(3) operations, for which <b>libpmem</b> uses <i>non-temporal</i> move instructions. Setting this environment variable to 0 forces <b>libpmem</b> to always use the <i>non-temporal</i> move instructions if available. It has no effect if <b>PMEM_NO_MOVNT</b> is set to 1. This variable is intended for use during library testing.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_MMAP_HINT</b>=<i>val</i></dd>
</dl>
<p>This environment variable allows overriding the hint address used by <b>pmem_map_file</b>(). If set, it also disables mapping address randomization. This variable is intended for use during library testing and debugging. Setting it to some fairly large value (i.e. 0x10000000000) will very likely result in mapping the file at the specified address (if not used) or at the first unused region above given address, without adding any random offset. When debugging, this makes it easier to calculate the actual address of the persistent memory block, based on its offset in the file. In case of <b>libpmemobj</b> it simplifies conversion of a persistent object identifier (OID) into a direct pointer to the object.</p> <p>NOTE: <b>Setting this environment variable affects all the PMDK</b> <b>libraries,</b> disabling mapping address randomization and causing the specified address to be used as a hint about where to place the mapping.</p> <h2>DEBUGGING AND ERROR HANDLING</h2>
<p>If an error is detected during the call to a <b>libpmem</b> function, the application may retrieve an error message describing the reason of the failure from <b>pmem_errormsg</b>(). This function returns a pointer to a static buffer containing the last error message logged for the current thread. If <i>errno</i> was set, the error message may include a description of the corresponding error code as returned by <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3). The error message buffer is thread-local; errors encountered in one thread do not affect its value in other threads. The buffer is never cleared by any library function; its content is significant only when the return value of the immediately preceding call to a <b>libpmem</b> function indicated an error. The application must not modify or free the error message string. Subsequent calls to other library functions may modify the previous message.</p>
<p>Two versions of <b>libpmem</b> are typically available on a development system. The normal version, accessed when a program is linked using the <b>-lpmem</b> option, is optimized for performance. That version skips checks that impact performance and never logs any trace information or performs any run-time assertions.</p>
<p>A second version of <b>libpmem</b>, accessed when a program uses the libraries under <b>/usr/lib/pmdk_debug</b>, contains run-time assertions and trace points. The typical way to access the debug version is to set the environment variable <b>LD_LIBRARY_PATH</b> to <b>/usr/lib/pmdk_debug</b> or <b>/usr/lib64/pmdk_debug</b>, as appropriate. Debugging output is controlled using the following environment variables. These variables have no effect on the non-debug version of the library.</p> <p>NOTE: On Debian/Ubuntu systems, this extra debug version of the library is shipped in the respective <b>-debug</b> Debian package and placed in the <b>/usr/lib/$ARCH/pmdk_dbg/</b> directory.</p> <dl> 
<dt>•</dt> 
<dd><b>PMEM_LOG_LEVEL</b></dd>
</dl>
<p>The value of <b>PMEM_LOG_LEVEL</b> enables trace points in the debug version of the library, as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>0</b> - This is the default level when <b>PMEM_LOG_LEVEL</b> is not set. No log messages are emitted at this level.</dd> 
<dt>•</dt> 
<dd><b>1</b> - Additional details on any errors detected are logged, in addition to returning the <i>errno</i>-based errors as usual. The same information may be retrieved using <b>pmem_errormsg</b>().</dd> 
<dt>•</dt> 
<dd><b>2</b> - A trace of basic operations is logged.</dd> 
<dt>•</dt> 
<dd><b>3</b> - Enables a very verbose amount of function call tracing in the library.</dd> 
<dt>•</dt> 
<dd><b>4</b> - Enables voluminous and fairly obscure tracing information that is likely only useful to the <b>libpmem</b> developers.</dd>
</dl>
<p>Unless <b>PMEM_LOG_FILE</b> is set, debugging output is written to <i>stderr</i>.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_LOG_FILE</b></dd>
</dl>
<p>Specifies the name of a file where all logging information should be written. If the last character in the name is “-”, the <i>PID</i> of the current process will be appended to the file name when the log file is created. If <b>PMEM_LOG_FILE</b> is not set, output is written to <i>stderr</i>.</p> <h2>EXAMPLE</h2>
<p>The following example uses <b>libpmem</b> to flush changes made to raw, memory-mapped persistent memory.</p> <p>WARNING: There is nothing transactional about the <b><a href="/docs/linux/man/3-pmem_persist/">pmem_persist</a></b>(3) or <b><a href="/docs/linux/man/3-pmem_msync/">pmem_msync</a></b>(3) calls in this example. Interrupting the program may result in a partial write to pmem. Use a transactional library such as <b>libpmemobj</b>(7) to avoid torn updates.</p> <dl> 
 
<dd> <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdio.h&gt;
#include &lt;errno.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
#include &lt;string.h&gt;
#include &lt;libpmem.h&gt;
/* using 4k of pmem for this example */
#define PMEM_LEN 4096
#define PATH &quot;/pmem-fs/myfile&quot;
int
main(int argc, char *argv[])
{
    char *pmemaddr;
    size_t mapped_len;
    int is_pmem;
    /* create a pmem file and memory map it */
    if ((pmemaddr = pmem_map_file(PATH, PMEM_LEN, PMEM_FILE_CREATE,
            0666, &amp;mapped_len, &amp;is_pmem)) == NULL) {
        perror(&quot;pmem_map_file&quot;);
        exit(1);
    }
    /* store a string to the persistent memory */
    strcpy(pmemaddr, &quot;hello, persistent memory&quot;);
    /* flush above strcpy to persistence */
    if (is_pmem)
        pmem_persist(pmemaddr, mapped_len);
    else
        pmem_msync(pmemaddr, mapped_len);
    /*
     * Delete the mappings. The region is also
     * automatically unmapped when the process is
     * terminated.
     */
    pmem_unmap(pmemaddr, mapped_len);
}
    </pre> </dd>
</dl>
<p>See &lt;https://pmem.io/pmdk/libpmem&gt; for more examples using the <b>libpmem</b> API.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>libpmem</b> builds on the persistent memory programming model recommended by the SNIA NVM Programming Technical Work Group: &lt;https://snia.org/nvmp&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dlclose/">dlclose</a></b>(3), <b><a href="/docs/linux/man/3-pmem_flush/">pmem_flush</a></b>(3), <b><a href="/docs/linux/man/3-pmem_is_pmem/">pmem_is_pmem</a></b>(3), <b><a href="/docs/linux/man/3-pmem_memmove_persist/">pmem_memmove_persist</a></b>(3), <b><a href="/docs/linux/man/3-pmem_msync/">pmem_msync</a></b>(3), <b><a href="/docs/linux/man/3-pmem_persist/">pmem_persist</a></b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3), <b>libpmemblk</b>(7), <b>libpmemlog</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
