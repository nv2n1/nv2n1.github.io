---
title: "pmem2_config_delete(3)"
name: "pmem2_config_delete"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_config_delete/"
description: "pmem2_config_new(), pmem2_config_delete() – allocate and free a configuration structure for a libpmem2 mapping"
---

<p><b>pmem2_config_new</b>(), <b>pmem2_config_delete</b>() - allocate and free a configuration structure for a libpmem2 mapping</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_config;
int pmem2_config_new(struct pmem2_config **cfg);
int pmem2_config_delete(struct pmem2_config **cfg);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_config_new</b>() function instantiates a new (opaque) configuration structure, <i>pmem2_config</i>, which is used to define mapping parameters for a <b>pmem2_map_new</b>() function, and returns it through the pointer in <i>*cfg</i>.</p>
<p>New configuration is always initialized with default values for most parameters, which are specified alongside the corresponding setter function. The application must explicitly set the granularity value for the mapping.</p>
<p>The <b>pmem2_config_delete</b>() function frees <i>*cfg</i> returned by <b>pmem2_config_new</b>() and sets <i>*cfg</i> to NULL. If <i>*cfg</i> is NULL, no operation is performed.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_config_new</b>() function returns 0 on success or a negative error code on failure. <b>pmem2_config_new</b>() does set <i>*cfg</i> to NULL on failure.</p>
<p>The <b>pmem2_config_delete</b>() function always returns 0.</p> <h2>ERRORS</h2>
<p><b>pmem2_config_new</b>() can fail with the following error: - <b>-ENOMEM</b> - out of memory</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-errno/">errno</a></b>(3), <b>pmem2_map_new</b>(3), <b>pmem2_config_set_handle</b>(3), <b>pmem2_config_set_fd</b>(3), <b>pmem2_config_get_file_size</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
