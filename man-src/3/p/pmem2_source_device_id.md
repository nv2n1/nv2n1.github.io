---
title: "pmem2_source_device_id(3)"
name: "pmem2_source_device_id"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_source_device_id/"
description: "pmem2_source_device_id() – returns the unique identifier of a device"
---

<p><b>pmem2_source_device_id</b>() - returns the unique identifier of a device</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_source;
int pmem2_source_device_id(const struct pmem2_source *source, char *id, size_t *len);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_source_device_id</b>() function retrieves a unique identifier of all NVDIMMs backing the data source. This function has two operating modes:</p>
<dl> 
<dt>•</dt> 
<dd>if <i>*id</i> is NULL the function calculates a buffer length required for storing the identifier of the <i>*source</i> device and puts this length in <i>*len</i> The more hardware devices back the data source, the longer the length is.</dd> 
<dt>•</dt> 
<dd>if <i>*id</i> is not NULL it must point to a buffer of length <i>*len</i> provided by the previous call to this function. On success, <b>pmem2_source_device_id</b>() will store a unique identifier of all hardware devices backing the data source.</dd>
</dl>
<p>For details on how to use the unique identifier for detecting <i>the</i> <i>unsafe shutdown</i> please refer to <b>libpmem2_unsafe_shutdown</b>(7) manual page.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_source_device_id</b>() function returns 0 on success. If the function fails, the <i>*id</i> and <i>*len</i> variables contents are left unmodified and a negative error code is returned.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_source_device_id</b>() can fail with the following errors:</p>
<p>On all systems:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_BUFFER_TOO_SMALL</b> - the provided buffer of length <i>*len</i> is too small to store the full identifier of the backing devices.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_NOSUPP</b> - the underlying platform does not expose hardware identification.</dd>
</dl>
<p>On Windows:</p>
<dl> 
<dt>•</dt> 
<dd>-<b>errno</b> equivalent of return code set by failing <b>GetFinalPathNameByHandleW</b>(), while trying to resolve the volume path from the file handle.</dd> 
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
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b>libpmem2_unsafe_shutdown</b>(7), and <b>&lt;https://pmem.io&gt;</b></p>
