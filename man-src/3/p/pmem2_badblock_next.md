---
title: "pmem2_badblock_next(3)"
name: "pmem2_badblock_next"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_badblock_next/"
description: "pmem2_badblock_next() – read the next bad block for the given bad block context *bbctx."
---

<p><b>pmem2_badblock_next</b>() - read the next bad block for the given bad block context <i>*bbctx</i>.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_badblock;
struct pmem2_badblock_context;
int pmem2_badblock_next(
        struct pmem2_badblock_context *bbctx,
        struct pmem2_badblock *bb);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_badblock_next</b>() function reads the next bad block for the given bad block context <i>*bbctx</i>.</p>
<p>It is not supported on Windows.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_badblock_next</b>() function returns 0 and stores the next bad block in <i>*bb</i> on success or it returns a negative error code when there are no more bad blocks for the given bad block context <i>*bbctx</i>.</p> <h2>ERRORS</h2>
<p><b>pmem2_badblock_next</b>() can fail with the following error:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_NO_BAD_BLOCK_FOUND</b> - there are no more bad blocks for the given bad block context <i>*bbctx</i>, <i>*bb</i> is undefined in this case.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_NOSUPP</b> - on Windows or when the OS does not support this functionality</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pmem2_badblock_context_new</b>(3), <b>pmem2_badblock_clear</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
