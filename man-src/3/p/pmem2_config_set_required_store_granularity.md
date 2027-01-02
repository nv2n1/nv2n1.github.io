---
title: "pmem2_config_set_required_store_granularity(3)"
name: "pmem2_config_set_required_store_granularity"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_config_set_required_store_granularity/"
description: "pmem2_config_set_required_store_granularity() – set a granularity in pmem2_config structure."
---

<p><b>pmem2_config_set_required_store_granularity</b>() - set a granularity in pmem2_config structure.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
enum pmem2_granularity {
    PMEM2_GRANULARITY_BYTE,
    PMEM2_GRANULARITY_CACHE_LINE,
    PMEM2_GRANULARITY_PAGE,
};
int pmem2_config_set_required_store_granularity(struct pmem2_config *cfg,
        enum pmem2_granularity g);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_config_set_required_store_granularity</b>() sets a maximum permitted granularity <i>g</i> requested by user in the <i>pmem2_config</i> structure.</p>
<p>Granularity must be one of the following values:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_GRANULARITY_BYTE</b></dd> 
<dt>•</dt> 
<dd><b>PMEM2_GRANULARITY_CACHE_LINE</b></dd> 
<dt>•</dt> 
<dd><b>PMEM2_GRANULARITY_PAGE</b></dd>
</dl>
<p>A description of the granularity concept can be found in <b>libpmem2</b>(7) manpage.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_config_set_required_store_granularity</b>() function returns 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_config_set_required_store_granularity</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_GRANULARITY_NOT_SUPPORTED</b> - granularity <i>g</i> is not a valid value.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pmem2_config_new</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
