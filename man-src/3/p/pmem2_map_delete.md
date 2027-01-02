---
title: "pmem2_map_delete(3)"
name: "pmem2_map_delete"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_map_delete/"
description: "pmem2_map_delete() – deletes a mapping"
---

<p><b>pmem2_map_delete</b>() - deletes a mapping</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
int pmem2_map_delete(struct pmem2_map **map_ptr);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_map_delete</b>() function deletes the mapping described by the <i>struct pmem2_map</i> object.</p>
<p>If <b>pmem2_map_delete</b>() succeeds in deleting the mapping, it releases the <i>struct pmem2_map</i> object describing it and writes a NULL value to <i>map_ptr</i>. If the function fails, the <i>map_ptr</i> variable and the map object itself are left unmodified and appropriate error value is returned. For a list of possible return values please see RETURN VALUE.</p>
<p>The <b>pmem2_map_delete</b>() function will not unmap mapping provided by the user by <b>pmem2_map_from_existing</b>() function. In such case it will only free <i>struct pmem2_map</i> object.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_map_delete</b>() function returns 0 on success or a negative error code on failure.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_map_delete</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_MAPPING_NOT_FOUND</b> - mapping was not found (it was already unmapped or pmem2_map state was corrupted)</dd>
</dl>
<p>On systems other than Windows it can also return <b>-EINVAL</b> from the underlying <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2) function.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_map_new(3)</b>, <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
