---
title: "pmem2_source_device_usc(3)"
name: "pmem2_source_device_usc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_source_device_usc/"
description: "pmem2_source_device_usc() – returns the unsafe shutdown counter value of a device"
---

<p><b>pmem2_source_device_usc</b>() - returns the <i>unsafe shutdown</i> <i>counter</i> value of a device</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_source;
int pmem2_source_device_usc(const struct pmem2_source *source, uint64_t *usc);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_source_device_usc</b>() function retrieves the sum of the <i>unsafe shutdown count</i>(<b>USC</b>) values of all hardware devices backing the data source and stores it in <i>*usc</i>.</p>
<p>Please refer to <b>libpmem2_unsafe_shutdown</b>(7) for detailed description on how to properly consume this information.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_source_device_usc</b>() function returns 0 on success. If the function fails, the <i>*usc</i> variable content is left unmodified and a negative error code is returned.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_source_device_usc</b>() can fail with the following errors:</p>
<p>On all systems:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_NOSUPP</b> - the underlying platform does not expose unsafe shutdown count information.</dd>
</dl>
<p>On Windows:</p>
<dl> 
<dt>•</dt> 
<dd>-<b>errno</b> equivalent of return code set by failing <b>GetFinalPathNameByHandleW</b>(), while trying to resolve volume path from the file handle.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), while trying to allocate a buffer for storing volume path.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> equivalent of return code set by failing <b>CreateFileW</b>(), while trying to obtain a handle to the volume.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> equivalent of return code set by failing <b>DeviceIoControl</b>(), while trying to obtain volume <b>USC</b> value.</dd>
</dl>
<p>On Linux:</p>
<dl> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), while trying to validate the file descriptor.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b>ndctl_new</b>(), while trying to initiate a new NDCTL library context.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b>ndctl_dimm_get_dirty_shutdown</b>(), while trying to obtain DIMM <b>USC</b> value.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b>libpmem2_unsafe_shutdown</b>(7), and <b>&lt;https://pmem.io&gt;</b></p>
