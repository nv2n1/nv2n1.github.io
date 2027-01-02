---
title: "libpmem2(7)"
name: "libpmem2"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpmem2/"
description: "libpmem2 – persistent memory support library"
---

<p><b>libpmem2</b> - persistent memory support library</p> <p>NOTE: Support for Windows and FreeBSD deprecated since PMDK 1.13.0 release and will be removed in the PMDK 1.14.0 release.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
cc ... -lpmem2
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>libpmem2</b> provides low-level <i>persistent memory</i> (pmem) support for applications using direct access storage (DAX), which is storage that supports load/store access without paging blocks from a block storage device. Some types of <i>non-volatile memory DIMMs</i> (NVDIMMs) provide this type of byte addressable access to storage. A <i>persistent memory aware file system</i> is typically used to expose the direct access to applications. Memory mapping a file from this type of file system results in the load/store, non-paged access to pmem.</p>
<p>This library is for applications that use persistent memory directly, without the help of any library-supplied transactions or memory allocation. Higher-level libraries that <i>currently</i> build on <b>libpmem</b> (previous variation of libpmem2) are available and are recommended for most applications, see:</p>
<dl> 
<dt>•</dt> 
<dd><b>libpmemobj</b>(7), a general use persistent memory API, providing memory allocation and transactional operations on variable-sized objects.</dd> 
<dt>•</dt> 
<dd><b>libpmemblk</b>(7), providing pmem-resident arrays of fixed-sized blocks with atomic updates.</dd> 
<dt>•</dt> 
<dd><b>libpmemlog</b>(7), providing a pmem-resident log file.</dd>
</dl>
<p>The <b>libpmem2</b> library provides a comprehensive set of functions for robust use of Persistent Memory. It relies on three core concepts: <i>struct pmem2_src source</i>, <i>struct pmem2_config config</i> and <i>struct pmem2_map map</i>:</p>
<dl> 
<dt>•</dt> 
<dd><i>source</i> - an object describing the data source for mapping. The data source can be a file descriptor, a file handle, or an anonymous mapping. APIs dedicated for creating <i>source</i> are: <b>pmem2_source_from_fd</b>(3), <b>pmem2_source_from_handle</b>(3), <b>pmem2_source_from_anon</b>(3).</dd> 
<dt>•</dt> 
<dd><i>config</i> - an object containing parameters that are used to create a mapping from a <i>source</i>. The configuration structure must always be provided to create a mapping, but the only required parameter to set in the <i>config</i> is <i>granularity</i>. The granularity should by set using dedicated <b>libpmem2</b> function <b>pmem2_config_set_required_store_granularity</b>(3) which defines a maximum permitted granularity requested by the user. For more information about the granularity concept read <b>GRANULARITY</b> section below.</dd>
</dl>
<p>In addition to the granularity setting, libpmem2 provides multiple optional functions to configure target mapping, e.g., <b>pmem2_config_set_length</b>(3) to set length which will be used for mapping, or <b>pmem2_config_set_offset</b>(3) which will be used to map the contents from the specified location of the source, <b>pmem2_config_set_sharing</b>(3) which defines the behavior and visibility of writes to the mapping’s pages.</p>
<dl> 
<dt>•</dt> 
<dd><i>map</i> - an object created by <b>pmem2_map_new</b>(3) using <i>source</i> and <i>config</i> as an input parameters. The map structure can be then used to directly operate on the created mapping through the use of its associated set of functions: <b>pmem2_map_get_address</b>(3), <b>pmem2_map_get_size</b>(3), <b>pmem2_map_get_store_granularity</b>(3) - for getting address, size and effective mapping granularity.</dd>
</dl>
<p>In addition to the basic functionality of managing the virtual address mapping, <b>libpmem2</b> also provides optimized functions for modifying the mapped data. This includes data flushing as well as memory copying.</p>
<p>To get proper function for data flushing use: <b>pmem2_get_flush_fn</b>(3), <b>pmem2_get_persist_fn</b>(3) or <b>pmem2_get_drain_fn</b>(3). To get proper function for copying to persistent memory, use <i>map</i> getters: <b>pmem2_get_memcpy_fn</b>(3), <b>pmem2_get_memset_fn</b>(3), <b>pmem2_get_memmove_fn</b>(3).</p>
<p>The <b>libpmem2</b> API also provides support for the badblock and unsafe shutdown state handling.</p>
<p>To read or clear badblocks, the following functions are provided: <b>pmem2_badblock_context_new</b>(3), <b>pmem2_badblock_context_delete</b>(3), <b>pmem2_badblock_next</b>(3) and <b>pmem2_badblock_clear</b>(3).</p>
<p>To handle unsafe shutdown in the application, the following functions are provided: <b>pmem2_source_device_id</b>(3), <b>pmem2_source_device_usc</b>(3). More detailed information about unsafe shutdown detection and unsafe shutdown count can be found in the <b>libpmem2_unsafe_shutdown</b>(7) man page.</p> <h2>GRANULARITY</h2>
<p>The <b>libpmem2</b> library introduces the concept of granularity through which you may easily distinguish between different levels of storage performance capabilities available to the application as related to <i>power-fail protected domain</i>. The way data reaches this protected domain differs based on the platform and storage device capabilities.</p>
<p>Traditional block storage devices (SSD, HDD) must use system API calls such as msync(), fsync() on Linux, or FlushFileBuffers(),FlushViewOfFile() on Windows to write data reliably. Invoking these functions flushes the data to the medium with page granularity. In the <b>libpmem2</b> library, this type of flushing behavior is called <b>PMEM2_GRANULARITY_PAGE</b>.</p>
<p>In systems with persistent memory support, a <i>power-fail protected</i> <i>domain</i> may cover different sets of resources: either the memory controller or the memory controller and CPU caches. For this reason, <b>libpmem2</b> distinguishes two types of granularity for persistent memory: <b>PMEM2_GRANULARITY_CACHE_LINE</b> and <b>PMEM2_GRANULARITY_BYTE</b>.</p>
<p>If the <i>power-fail protected domain</i> covers only the memory controller, the CPU appropriate cache lines must be flushed for the data to be considered persistent. This granularity type is called <b>PMEM2_GRANULARITY_CACHE_LINE</b>. Depending on the architecture, there are different types of machine instructions for flushing <i>cache lines</i> (e.g., <i>CLWB</i>, <i>CLFLUSHOPT</i>, <i>CLFLUSH</i> for Intel x86_64 architecture). Usually, to ensure the ordering of stores, such instructions must be followed by a barrier (e.g., <i>SFENCE</i>).</p>
<p>The third type of granularity <b>PMEM2_GRANULARITY_BYTE</b> applies to platforms where <i>power-fail protected domain</i> covers both the memory controller and CPU caches. In such cases, cache flush instructions are no longer needed, and the platform itself guarantees the persistence of data. But barriers might still be required for ordering.</p>
<p>The library declares these granularity level in <i>pmem2_granularity</i> enum, which the application must set in <i>pmem2_config</i> to the appropriate level for a mapping to succeed. The software should set this config parameter to a value that most accurately represents the target hardware characteristics and the storage patterns of the application. For example, a database storage engine that operates on large logical pages that reside either on SSDs or PMEM should set this value to <b>PMEM2_GRANULARITY_PAGE</b>. The library will create mappings where the new map granularity is lower or equal to the requested one. For example, a mapping with <b>PMEM2_GRANULARITY_CACHE_LINE</b> can be created for the required granularity <b>PMEM2_GRANULARITY_PAGE</b>, but not vice versa.</p> <h2>CAVEATS</h2>
<p><b>libpmem2</b> relies on the library destructor being called from the main thread. For this reason, all functions that might trigger destruction (e.g. <a href="/docs/linux/man/3-dlclose/">dlclose</a>(3)) should be called in the main thread. Otherwise some of the resources associated with that thread might not be cleaned up properly.</p> <h2>ENVIRONMENT</h2>
<p><b>libpmem2</b> can change its default behavior based on the following environment variables. These are primarily intended for testing and are generally not required.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_FORCE_GRANULARITY</b>=<i>val</i></dd>
</dl>
<p>Setting this environment variable to <i>val</i> forces <b>libpmem2</b> to use persist method specific for forced granularity and skip granularity autodetecting mechanism. The concept of the granularity is described in <i>GRANULARITY</i> section above. This variable is intended for use during library testing.</p>
<p>The <i>val</i> argument accepts following text values:</p>
<dl> 
<dt>•</dt> 
<dd><b>BYTE</b> - force byte granularity.</dd> 
<dt>•</dt> 
<dd><b>CACHE_LINE</b> - force cache line granularity.</dd> 
<dt>•</dt> 
<dd><b>PAGE</b> - force page granularity.</dd>
</dl>
<p>Granularity values listed above are case-insensitive.</p> <p>NOTE: The value of <b>PMEM2_FORCE_GRANULARITY</b> is not queried (and cached) at library initialization time, but read during each <b>pmem2_map_new</b>(3) call.</p> <p>This means that <b>PMEM2_FORCE_GRANULARITY</b> may still be set or modified by the program until the first attempt to map a file.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_NO_CLWB</b>=1</dd>
</dl>
<p>Setting this environment variable to 1 forces <b>libpmem2</b> to never issue the <b>CLWB</b> instruction on Intel hardware, falling back to other cache flush instructions on that hardware instead (<b>CLFLUSHOPT</b> or <b>CLFLUSH</b>). Without this setting, <b>libpmem2</b> will always use the <b>CLWB</b> instruction for flushing processor caches on platforms that support this instruction. This variable is intended for use during library testing, but may be required for some rare cases when using <b>CLWB</b> has a negative impact on performance.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_NO_CLFLUSHOPT</b>=1</dd>
</dl>
<p>Setting this environment variable to 1 forces <b>libpmem2</b> to never issue the <b>CLFLUSHOPT</b> instruction on Intel hardware, falling back to the <b>CLFLUSH</b> instructions instead. Without this environment variable, <b>libpmem2</b> will always use the <b>CLFLUSHOPT</b> instruction for flushing processor caches on platforms that support the instruction, but where <b>CLWB</b> is not available. This variable is intended for use during library testing.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_NO_MOVNT</b>=1</dd>
</dl>
<p>Setting this environment variable to 1 forces <b>libpmem2</b> to never use the <i>non-temporal</i> move instructions on Intel hardware. Without this environment variable, <b>libpmem2</b> will use the non-temporal instructions for copying larger ranges to persistent memory on platforms that support these instructions. This variable is intended for use during library testing.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM_MOVNT_THRESHOLD</b>=<i>val</i></dd>
</dl>
<p>This environment variable allows overriding the minimum length of the <i>pmem2_memmove_fn</i> operations, for which <b>libpmem2</b> uses <i>non-temporal</i> move instructions. Setting this environment variable to 0 forces <b>libpmem2</b> to always use the <i>non-temporal</i> move instructions if available. It has no effect if <b>PMEM_NO_MOVNT</b> is set to 1. This variable is intended for use during library testing.</p> <h2>DEBUGGING</h2>
<p>Two versions of <b>libpmem2</b> are typically available on a development system. The normal version, accessed when a program is linked using the <b>-lpmem2</b> option, is optimized for performance. That version skips checks that impact performance and never logs any trace information or performs any run-time assertions.</p>
<p>A second version of <b>libpmem2</b>, accessed when a program uses the libraries under <b>/usr/lib/pmdk_debug</b>, contains run-time assertions and trace points. The typical way to access the debug version is to set the environment variable <b>LD_LIBRARY_PATH</b> to <b>/usr/lib/pmdk_debug</b> or <b>/usr/lib64/pmdk_debug</b>, as appropriate. Debugging output is controlled using the following environment variables. These variables have no effect on the non-debug version of the library.</p> <p>NOTE: On Debian/Ubuntu systems, this extra debug version of the library is shipped in the respective <b>-debug</b> Debian package and placed in the <b>/usr/lib/$ARCH/pmdk_dbg/</b> directory.</p> <dl> 
<dt>•</dt> 
<dd><b>PMEM2_LOG_LEVEL</b></dd>
</dl>
<p>The value of <b>PMEM2_LOG_LEVEL</b> enables trace points in the debug version of the library, as follows:</p>
<dl> 
<dt>•</dt> 
<dd><b>0</b> - This is the default level when <b>PMEM2_LOG_LEVEL</b> is not set. No log messages are emitted at this level.</dd> 
<dt>•</dt> 
<dd><b>1</b> - Additional details on any errors detected are logged, in addition to returning the <i>errno</i>-based errors as usual. The same information may be retrieved using <b>pmem2_errormsg</b>().</dd> 
<dt>•</dt> 
<dd><b>2</b> - A trace of basic operations is logged.</dd> 
<dt>•</dt> 
<dd><b>3</b> - Enables a very verbose amount of function call tracing in the library.</dd> 
<dt>•</dt> 
<dd><b>4</b> - Enables voluminous and fairly obscure tracing information that is likely only useful to the <b>libpmem2</b> developers.</dd>
</dl>
<p>Unless <b>PMEM2_LOG_FILE</b> is set, debugging output is written to <i>stderr</i>.</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_LOG_FILE</b></dd>
</dl>
<p>Specifies the name of a file where all logging information should be written. If the last character in the name is “-”, the <i>PID</i> of the current process will be appended to the file name when the log file is created. If <b>PMEM2_LOG_FILE</b> is not set, output is written to <i>stderr</i>.</p> <h2>EXAMPLE</h2>
<p>The following example uses <b>libpmem2</b> to flush changes made to raw, memory-mapped persistent memory.</p> <p>WARNING: There is nothing transactional about the <i>persist</i> from <b>pmem2_get_persist_fn</b>(3) call in this example. Interrupting the program may result in a partial write to pmem. Use a transactional library such as <b>libpmemobj</b>(7) to avoid torn updates.</p> <p>The basic example can be found in the repository under path src/examples/libpmem2/basic/basic.c (https://github.com/pmem/pmdk/blob/master/src/examples/libpmem2/basic/basic.c). It is described in detail here (https://pmem.io/pmdk/libpmem2/).</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>libpmem2</b> builds on the persistent memory programming model recommended by the SNIA NVM Programming Technical Work Group: &lt;https://snia.org/nvmp&gt;</p> <h2>SEE ALSO</h2>
<p><b>FlushFileBuffers</b>(), <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), <b>pmem2_config_set_length</b>(3), <b>pmem2_config_set_offset</b>(3), <b>pmem2_config_set_required_store_granularity</b>(3), <b>pmem2_config_set_sharing</b>(3),<b>pmem2_get_drain_fn</b>(3), <b>pmem2_get_flush_fn</b>(3), <b>pmem2_get_memcpy_fn</b>(3), <b>pmem2_get_memmove_fn</b>(3), <b>pmem2_get_memset_fn</b>(3), <b>pmem2_get_persist_fn</b>(3),<b>pmem2_map_get_store_granularity</b>(3), <b>pmem2_map_new</b>(3), <b>pmem2_source_from_anon</b>(3), <b>pmem2_source_from_fd</b>(3), <b>pmem2_source_from_handle</b>(3), <b>libpmem2_unsafe_shutdown</b>(7), <b>libpmemblk</b>(7), <b>libpmemlog</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
