---
title: "pmem2_source_from_anon(3)"
name: "pmem2_source_from_anon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_source_from_anon/"
description: "pmem2_source_from_anon() – creates data source backed by anonymous memory pages"
---

<p><b>pmem2_source_from_anon</b>() - creates data source backed by anonymous memory pages</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
int pmem2_source_from_anon(struct pmem2_source **src, size_t size);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_source_from_anon</b>() function instantiates a new <i>struct pmem2_source</i> object describing an anonymous data source. Mappings created using this function are not backed by any file and are zero-initialized.</p>
<p>The <i>size</i> argument for the function defines the length in bytes of the anonymous source, as returned by <b>pmem2_source_size</b>(3). The application should set this value so that it’s greater than or equal to the size of any mapping created with the anonymous source.</p>
<p>The offset value for mapping is ignored.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_source_from_anon</b>() function returns 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_source_form_anon</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>-ENOMEM</b> - in case of insufficient memory to allocate an instance of <i>struct pmem2_source</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b>pmem2_config_set_length</b>(3), <b>pmem2_map_new</b>(3), <b>pmem2_source_size</b>(3), <b>pmem2_config_set_length</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
