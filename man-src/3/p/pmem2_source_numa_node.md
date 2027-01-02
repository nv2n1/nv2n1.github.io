---
title: "pmem2_source_numa_node(3)"
name: "pmem2_source_numa_node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_source_numa_node/"
description: "pmem2_source_numa_node() – returns data source numa node"
---

<p><b>pmem2_source_numa_node</b>() - returns data source numa node</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_source;
int pmem2_source_numa_node(const struct pmem2_source *source, int *numa_node);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_source_numa_node</b>() function retrieves the numa node of the given data source. The numa node can be used to, e.g., pin threads to near-memory cores. The numa node is stored in <i>*numa_node</i>. It is the same value that is shown as numa_node in ndctl list -v.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_source_numa_node</b>() function returns 0 on success. If the function fails, the <i>*numa_node</i> variable is left unmodified and a negative error code is returned.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_source_numa_node</b>() can fail with the following errors:</p>
<p>On all systems:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_NOSUPP</b> - source type or operating system not supported (see #caveats for details.)</dd>
</dl>
<p>on Linux:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_DAX_REGION_NOT_FOUND</b> - no <b>ndctl_region</b> could be determined for the source.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_FILE_TYPE</b> - if the source points to a directory.</dd> 
<dt>•</dt> 
<dd>-<b>errno</b> set by failing <b>ndctl_new</b>, while trying to create a new context.</dd>
</dl> <h2>CAVEATS</h2>
<p>This call requires <b>libndctl</b> to retrieve the numa information. It only works for sources that are actually located on persistent memory, i.e., devdax or fsdax. As anonymous sources are not backed by files on persistent memory, this method is not supported for them. It also does not work under Windows or systems without <b>libndctl</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b>ndctl_new</b>(3), <b>pmem2_source_from_handle</b>(3), <b>pmem2_source_from_fd</b>(3), <b>libpmem2</b>(7), <b>libndctl</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
