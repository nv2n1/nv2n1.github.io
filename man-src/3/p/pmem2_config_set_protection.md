---
title: "pmem2_config_set_protection(3)"
name: "pmem2_config_set_protection"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_config_set_protection/"
description: "pmem2_config_set_protection() – set a protection flags in pmem2_config structure."
---

<p><b>pmem2_config_set_protection</b>() - set a protection flags in pmem2_config structure.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_config;
#define PMEM2_PROT_EXEC     (1U &lt;&lt; 29)
#define PMEM2_PROT_READ     (1U &lt;&lt; 30)
#define PMEM2_PROT_WRITE    (1U &lt;&lt; 31)
#define PMEM2_PROT_NONE     0
int pmem2_config_set_protection(struct pmem2_config *cfg,
        unsigned prot);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_config_set_protection</b>() function sets the protection flags which will be used for memory mapping. The default value in pmem2_config structure is <b>PMEM2_PROT_READ |</b> <b>PMEM2_PROT_WRITE</b>. The <i>argument describes the desired memory protection of the</i> <i>mapping. The memory protection cannot conflict with the file</i> <i>opening-mode. </i>*config* should be already initialized, please see <b>pmem2_config_new</b>(3) for details.</p>
<p>It is either PROT_NONE or the bitwise OR of one or more of the following flags:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_PROT_EXEC</b> - Pages may be executed.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_PROT_READ</b> - Pages may be read.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_PROT_WRITE</b> - Pages may be written.</dd> 
<dt>•</dt> 
<dd><b>PMEM2_PROT_NONE</b> - Pages may not be accessed. On Windows this flag is not supported.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_config_set_protection</b>() function returns 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_config_set_protection</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_INVALID_PROT_FLAG</b> - some or all of the provided flags are not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libpmem2</b>(7), <b>pmem2_config_new</b>(3), <b>pmem2_map_new</b>(3) and <b>&lt;https://pmem.io&gt;</b></p>
