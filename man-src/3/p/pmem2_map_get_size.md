---
title: "pmem2_map_get_size(3)"
name: "pmem2_map_get_size"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_map_get_size/"
description: "pmem2_map_get_size() – reads mapping size"
---

<p><b>pmem2_map_get_size</b>() - reads mapping size</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
size_t pmem2_map_get_size(struct pmem2_map *map);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_map_get_size</b>() function reads size of the created mapping. The <i>map</i> parameter points to the structure describing mapping created using the <b>pmem2_map_new</b>(3) function.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_map_get_size</b>() function returns a size of the mapped area.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_map_new</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
