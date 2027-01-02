---
title: "pmem2_source_get_fd(3)"
name: "pmem2_source_get_fd"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_source_get_fd/"
description: "pmem2_source_get_fd() – reads file descriptor of the data source"
---

<p><b>pmem2_source_get_fd</b>() - reads file descriptor of the data source</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
int pmem2_source_get_fd(const struct pmem2_source *src, int *fd);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_source_get_fd</b>() function reads the file descriptor of *struct pmem2_source** object describing the data source and returns it by <i>fd</i> parameter.</p>
<p>This function is Linux only, on Windows use <b>pmem2_source_get_handle</b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_source_get_fd</b>() function returns 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_source_get_fd</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_FILE_DESCRIPTOR_NOT_SET</b> - in case of an instance of <i>struct pmem2_source</i> that does not come from source type that support file descriptors, eg. anonymous data source.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pmem2_source_get_handle</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
