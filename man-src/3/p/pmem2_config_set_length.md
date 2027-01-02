---
title: "pmem2_config_set_length(3)"
name: "pmem2_config_set_length"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_config_set_length/"
description: "pmem2_config_set_length() – set length in the pmem2_config structure"
---

<p><b>pmem2_config_set_length</b>() - set length in the pmem2_config structure</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_config;
int pmem2_config_set_length(struct pmem2_config *config, size_t length);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_config_set_length</b>() function configures the length which will be used for mapping. <i>*config</i> should be already initialized, please see <b>pmem2_config_new</b>(3) for details. The <i>must be a multiple of the alignment required for the data</i> <i>source which will be used for mapping alongside the config. To retrieve</i> <i>the alignment required for specific instance of </i>pmem2_source** use <b>pmem2_source_alignment</b>(3). By default, the length is equal to the size of the file that is being mapped.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_config_set_length</b>() function always returns 0.</p> <h2>SEE ALSO</h2>
<p><b>libpmem2</b>(7), <b>pmem2_map_new</b>(3), <b>pmem2_source_alignment</b>(3), <b>pmem2_config_new</b>(3), <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3) and <b>&lt;https://pmem.io&gt;</b></p>
