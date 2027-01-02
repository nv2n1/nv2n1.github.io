---
title: "pmem2_badblock_clear(3)"
name: "pmem2_badblock_clear"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_badblock_clear/"
description: "pmem2_badblock_clear() – clear the given bad block"
---

<p><b>pmem2_badblock_clear</b>() - clear the given bad block</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_badblock;
struct pmem2_badblock_context;
int pmem2_badblock_clear(
        struct pmem2_badblock_context *bbctx,
        struct pmem2_badblock *bb);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_badblock_clear</b>() function clears the given <i>*bb</i> bad block.</p>
<p>It means that the <b>pmem2_badblock_clear</b>() function unmaps bad blocks and maps new, healthy, blocks in place of the bad ones. The new blocks are zeroed. The content of the bad blocks is lost.</p>
<p>It is not supported on Windows.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_badblock_clear</b>() function clears the given <i>*bb</i> bad block and returns 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p><b>pmem2_badblock_clear</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_OFFSET_OUT_OF_RANGE</b> - bad block’s offset is greater than INT64_MAX</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_LENGTH_OUT_OF_RANGE</b> - bad block’s length is greater than INT64_MAX</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_NOSUPP</b> - on Windows or when the OS does not support this functionality</dd> 
<dt>•</dt> 
<dd><b>-errno</b> - set by failing <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2), while deallocating bad blocks or allocating new blocks</dd> 
<dt>•</dt> 
<dd><b>-errno</b> - set by failing ndctl functions: <b>ndctl_bus_cmd_new_ars_cap</b>, <b>ndctl_cmd_submit</b>, <b>ndctl_cmd_ars_cap_get_range</b> or <b>ndctl_bus_cmd_new_clear_error</b> while trying to clear a bad block in a DAX device</dd> 
<dt>•</dt> 
<dd><b>-ENXIO</b> - <b>ndctl_bus_cmd_new_clear_error</b> did not manage to clear all bad blocks</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pmem2_badblock_context_new</b>(3), <b>pmem2_badblock_next</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
