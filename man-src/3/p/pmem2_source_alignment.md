---
title: "pmem2_source_alignment(3)"
name: "pmem2_source_alignment"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_source_alignment/"
description: "pmem2_source_alignment() – returns data source alignment"
---

<p><b>pmem2_source_alignment</b>() - returns data source alignment</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_source;
int pmem2_source_alignment(const struct pmem2_source *source, size_t *alignment);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_source_alignment</b>() function retrieves the alignment of offset and length needed for <b>pmem2_map_new</b>(3) to succeed. The alignment is stored in <i>*alignment</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_source_alignment</b>() function returns 0 on success. If the function fails, the <i>*alignment</i> variable is left unmodified and a negative error code is returned.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_source_alignment</b>() can fail with the following errors:</p>
<p>On all systems:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_ALIGNMENT_VALUE</b> - operating system returned unexpected alignment value (eg. it is not a power of two).</dd>
</dl>
<p>on Linux:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - file descriptor points to a character device other than Device DAX.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_ALIGNMENT_FORMAT</b> - kernel query for Device DAX alignment returned data in invalid format.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), while trying to validate the file descriptor.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3), while trying to determine whether fd points to a Device DAX.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/2-read/">read</a></b>(2), while trying to determine Device DAX’s alignment.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/3-strtoull/">strtoull</a></b>(3), while trying to determine Device DAX’s alignment.</dd>
</dl>
<p>On FreeBSD:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - file descriptor points to a directory, block device, pipe, socket, or character device.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), while trying to validate the file descriptor.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/3-strtoull/">strtoull</a></b>(3), <b>pmem2_config_new</b>(3), <b>pmem2_source_from_handle</b>(3), <b>pmem2_source_from_fd</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
