---
title: "pmem2_source_get_handle(3)"
name: "pmem2_source_get_handle"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_source_get_handle/"
description: "pmem2_source_get_handle() – reads file handler of the data source"
---

<p><b>pmem2_source_get_handle</b>() - reads file handler of the data source</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
int pmem2_source_get_handle(const struct pmem2_source *src, HANDLE *h);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_source_get_handle</b>() function reads the file handler of *struct pmem2_source** object describing the data source and returns it by <i>h</i> parameter.</p>
<p>This function is Windows only, on Linux use <b>pmem2_source_get_fd</b>(3). If the source was created using <b>pmem2_source_from_fd</b>(3) then <b>pmem2_source_get_handle</b>() is also valid function to read handler, because file descriptor is converted to file handle during source creation.</p>
<p>However, there are limitations to what you can do with a handle created from a file descriptor. For details refer to <b>DESCRIPTION</b> section in the <b>pmem2_source_from_fd</b>(3) manpage.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_source_get_handle</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_FILE_HANDLE_NOT_SET</b> - in case of an instance of <i>struct pmem2_source</i> that does not come from source type that support file handles, eg. anonymous data source.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_source_get_handle</b>() returns a file handle of data source.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_source_from_fd</b>(3), <b>pmem2_source_get_fd</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
