---
title: "pmempool_rm(3)"
name: "pmempool_rm"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmempool_rm/"
description: "pmempool_rm() – remove persistent memory pool"
---

<p><b>pmempool_rm</b>() - remove persistent memory pool</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmempool.h&gt;
int pmempool_rm(const char *path, int flags);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmempool_rm</b>() function removes the pool pointed to by <i>path</i>. The <i>path</i> can point to a regular file, device dax or pool set file. If <i>path</i> is a pool set file, <b>pmempool_rm</b>() will remove all part files from replicas using <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2) before removing the pool set file itself.</p>
<p>The <i>flags</i> argument determines the behavior of <b>pmempool_rm</b>(). It is either 0 or the bitwise OR of one or more of the following flags:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEMPOOL_RM_FORCE</b> - Ignore all errors when removing part files from replicas.</dd> 
<dt>•</dt> 
<dd><b>PMEMPOOL_RM_POOLSET_LOCAL</b> - Also remove local pool set file.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>pmempool_rm</b>() returns 0. On error, it returns -1 and sets <i>errno</i> accordingly.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-unlink/">unlink</a></b>(3), <b>libpmemlog</b>(7), <b>libpmemobj</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
