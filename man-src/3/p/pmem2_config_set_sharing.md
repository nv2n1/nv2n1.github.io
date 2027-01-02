---
title: "pmem2_config_set_sharing(3)"
name: "pmem2_config_set_sharing"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_config_set_sharing/"
description: "pmem2_config_set_sharing() – set sharing in the pmem2_config structure"
---

<p><b>pmem2_config_set_sharing</b>() - set sharing in the pmem2_config structure</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_config;
enum pmem2_sharing_type {
    PMEM2_SHARED,
    PMEM2_PRIVATE,
};
int pmem2_config_set_sharing(struct pmem2_config *config, enum pmem2_sharing_type sharing);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_config_set_sharing</b>() function configures the behavior and visibility of writes to the mapping’s pages. The possible values are listed below:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_SHARED</b> - Writes are made directly to the underlying memory, making them visible to other mappings of the same memory region. (default)</dd> 
<dt>•</dt> 
<dd><b>PMEM2_PRIVATE</b> - Writes do not affect the underlying memory and are not visible to other mappings of the same memory region.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_config_set_sharing</b>() function returns 0 on success or a negative error code on failure.</p> <h2>ERRORRS</h2>
<p>The <b>pmem2_config_set_sharing</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_SHARING_VALUE</b> - <i>sharing</i> value is invalid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libpmem2</b>(7), <b>pmem2_config_new</b>(3), <b>pmem2_map_new</b>(3), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3) and <b>&lt;https://pmem.io&gt;</b></p>
