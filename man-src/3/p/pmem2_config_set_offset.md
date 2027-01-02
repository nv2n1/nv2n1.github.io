---
title: "pmem2_config_set_offset(3)"
name: "pmem2_config_set_offset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_config_set_offset/"
description: "pmem2_config_set_offset() – set offset in the pmem2_config structure"
---

<p><b>pmem2_config_set_offset</b>() - set offset in the pmem2_config structure</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_config;
int pmem2_config_set_offset(struct pmem2_config *config, size_t offset);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_config_set_offset</b>() function configures the offset which will be used to map the contents from the specified location of the source. <i>*config</i> should be already initialized, please see <b>pmem2_config_new</b>(3) for details. The <i>must be a multiple of the alignment required for the config.</i> <i>The alignment requirements are specific to a data source. To retrieve</i> <i>the alignment required for specific instance of </i>pmem2_source** use <b>pmem2_source_alignment</b>(3). By default, the offset is 0.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_config_set_offset</b>() function returns 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_config_set_offset</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_OFFSET_OUT_OF_RANGE</b> - argument out of range, offset is greater than <b>INT64_MAX</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libpmem2</b>(7), <b>pmem2_source_alignment</b>(3), <b>pmem2_config_new</b>(3), <b>pmem2_map_new</b>(3), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3) and <b>&lt;https://pmem.io&gt;</b></p>
