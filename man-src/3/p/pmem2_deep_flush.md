---
title: "pmem2_deep_flush(3)"
name: "pmem2_deep_flush"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_deep_flush/"
description: "pmem2_deep_flush() – highly reliable persistent memory synchronization"
---

<p><b>pmem2_deep_flush</b>() - highly reliable persistent memory synchronization</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
int pmem2_deep_flush(struct pmem2_map *map, void *ptr, size_t size)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_deep_flush</b>() function forces any changes in the range [<i>ptr</i>, <i>ptr</i>+<i>len</i>) from the <i>map</i> to be stored durably in the most reliable persistence domain available to software. In particular, on supported platforms, this enables the code not to rely on automatic cache or WPQ (write pending queue) flush on power failure (ADR/eADR).</p>
<p>Since this operation is usually much more expensive than regular persist, it should be used sparingly. Typically, the application should only ever use this function as a precaution against hardware failures, e.g., in code that detects silent data corruption caused by unsafe shutdown (see more in <b>libpmem2_unsafe_shutdown</b>(7)).</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_deep_flush</b>() function returns 0 on success or an error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_deep_flush</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_DEEP_FLUSH_RANGE</b> - the provided flush range is not a subset of the map’s address space.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_DAX_REGION_NOT_FOUND</b> - the underlying device region id cannot be detected.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), while trying to perform a deep flush on a regular DAX volume.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), <b>pmem2_get_drain_fn</b>(3), <b>pmem2_get_persist_fn</b>(3) <b>pmem2_map</b>(3), <b>libpmem2</b>(7) and <b>&lt;http://pmem.io&gt;</b></p>
