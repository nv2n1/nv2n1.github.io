---
title: "pmem2_source_pwrite_mcsafe(3)"
name: "pmem2_source_pwrite_mcsafe"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_source_pwrite_mcsafe/"
description: "pmem2_source_pread_mcsafe(), pmem2_source_pwrite_mcsafe() – read source contents or write to the source in a safe manner"
---

<p><b>pmem2_source_pread_mcsafe</b>(), <b>pmem2_source_pwrite_mcsafe</b>() - read source contents or write to the source in a safe manner</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_source;
int pmem2_source_pread_mcsafe(struct pmem2_source *src, void *buf, size_t size,
        size_t offset);
int pmem2_source_pwrite_mcsafe(struct pmem2_source *src, void *buf, size_t size,
        size_t offset);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_source_pread_mcsafe</b>() function reads <i>size</i> bytes from the source <i>src</i> starting at offset <i>offset</i> into the buffer <i>buf</i>. The <b>pmem2_source_pwrite_mcsafe</b>() function writes <i>size</i> bytes from the buffer <i>buf</i> to the source <i>src</i> starting at the offset <i>offset</i>.</p>
<p>Above functions are capable of detecting bad blocks and handling the <i>SIGBUS</i> signal thrown when accessing a bad block. When a bad block is encountered, <b>pmem2_source_pread_mcsafe</b>() and <b>pmem2_source_pwrite_mcsafe</b>() functions return corresponding error. A signal handler for <i>SIGBUS</i> signal is registered using <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) for the running time of those operations. This capability is limited to POSIX systems.</p>
<p>For bad block detection and clearing, see <b>pmem2_badblock_context_new</b>(3), <b>pmem2_badblock_next</b>(3) and <b>pmem2_badblock_clear</b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_source_pread_mcsafe</b>() and <b>pmem2_source_pwrite_mcsafe</b>() functions return 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_source_pread_mcsafe</b>() and <b>pmem2_source_pwrite_mcsafe</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_IO_FAIL</b> - a physical I/O error occurred during the read/write operation, a possible bad block encountered.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_LENGTH_OUT_OF_RANGE</b> - read/write operation size <i>size</i> from offset <i>offset</i> goes beyond the file length.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_SOURCE_TYPE_NOT_SUPPORTED</b> - read/write operation doesn’t support provided source, only sources created with <b>pmem2_source_from_fd</b>(3) and <b>pmem2_source_from_handle</b>(3) are supported.</dd>
</dl>
<p>Those operations can also return all errors from the underlying <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2), <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) functions on POSIX systems and <b>ReadFile</b>(), <b>WriteFile</b>() functions on Windows.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-pread/">pread</a></b>(2), <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2), <b>ReadFile</b>(), <b>WriteFile</b>(), <b>pmem2_badblock_clear</b>(3), <b>pmem2_badblock_context_new</b>(3), <b>pmem2_badblock_next</b>(3), <b>pmem2_source_from_fd</b>(3), <b>pmem2_source_from_handle</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
