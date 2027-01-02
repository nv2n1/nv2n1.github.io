---
title: "pmem2_map_from_existing(3)"
name: "pmem2_map_from_existing"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_map_from_existing/"
description: "pmem2_map_from_existing() – creates a pmem2_map object from an existing mapping"
---

<p><b>pmem2_map_from_existing</b>() - creates a pmem2_map object from an existing mapping</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
int pmem2_map_from_existing(struct pmem2_map **map, const struct pmem2_source *src,
    void *addr, size_t len, enum pmem2_granularity gran);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_map_from_existing</b>() returns a new *struct pmem2_map<b> for mapping provided by the user. This function allows</b> <b>usage of </b>libpmem2<b>(7) API without </b>pmem2_map_new<b>(3)</b> <b>for mapping file. Mapping is defined by </b><b><i>addr</i></b><b> and</b> <b></b><b><i>len</i></b><b>. You have to specify underlying file as a </b><b><i>src</i></b><b>,</b> <b>and define granularity of this mapping. See</b> <b></b>pmem2_config_set_required_store_granularity<b>(3) and</b> <b></b>libpmem2**(7) for more details.</p>
<p>For the <i>pmem2_map</i> object created by the <b>pmem2_map_from_existing</b>(3) function, the <b>pmem2_map_delete</b>(3) will only destroy the object, but it won’t unmap the mapping this object describes.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_map_from_existing</b>() function returns 0 when it succeeds or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_map_from_existing</b>() can fail with the following errors:</p>
<p><b>PMEM2_E_MAPPING_EXISTS</b> - when contiguous region (<i>addr</i>, <i>addr</i> + <i>len</i>) is already registered by <i>libpmem2</i></p>
<p>It can also return <b>-ENOMEM</b> from the underlying <b>malloc</b>(2) function.</p> <h2>SEE ALSO</h2>
<p><b>malloc(2)</b>, <b>pmem2_map_delete</b>(3), <b>pmem2_map_new</b>(3), <b>pmem2_source_from_fd</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
