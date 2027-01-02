---
title: "pmem2_source_size(3)"
name: "pmem2_source_size"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_source_size/"
description: "pmem2_source_size() – returns the size of the data source"
---

<p><b>pmem2_source_size</b>() - returns the size of the data source</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_source;
int pmem2_source_size(const struct pmem2_source *source, size_t *size);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_source_size</b>() function retrieves the size of the file in bytes pointed by file descriptor or handle stored in the <i>source</i> and puts it in <i>*size</i>.</p>
<p>This function is a portable replacement for OS-specific APIs. On Linux, it hides the quirkiness of Device DAX size detection.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_source_size</b>() function returns 0 on success. If the function fails, the <i>*size</i> variable is left unmodified and a negative error code is returned.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_source_size</b>() can fail with the following errors:</p>
<p>On all systems:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_HANDLE</b> - source contains an invalid file handle.</dd>
</dl>
<p>On Windows:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - handle points to a resource that is not a regular file.</dd>
</dl>
<p>On Linux:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - file descriptor points to a directory, block device, pipe, or socket.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - file descriptor points to a character device other than Device DAX.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_SIZE_FORMAT</b> - kernel query for Device DAX size returned data in invalid format.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), while trying to validate the file descriptor.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3), while trying to determine whether fd points to a Device DAX.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/2-open/">open</a></b>(2), while trying to determine Device DAX’s size.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/2-read/">read</a></b>(2), while trying to determine Device DAX’s size.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/3-strtoull/">strtoull</a></b>(3), while trying to determine Device DAX’s size.</dd>
</dl>
<p>On FreeBSD:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - file descriptor points to a directory, block device, pipe, socket, or character device.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), while trying to validate the file descriptor.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3), <b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/3-strtoull/">strtoull</a></b>(3), <b>pmem2_config_new</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
