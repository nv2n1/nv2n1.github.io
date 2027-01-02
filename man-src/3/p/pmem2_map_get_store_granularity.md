---
title: "pmem2_map_get_store_granularity(3)"
name: "pmem2_map_get_store_granularity"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_map_get_store_granularity/"
description: "pmem2_map_get_store_granularity() – reads effective mapping granularity"
---

<p><b>pmem2_map_get_store_granularity</b>() - reads effective mapping granularity</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
enum pmem2_granularity {
    PMEM2_GRANULARITY_BYTE,
    PMEM2_GRANULARITY_CACHE_LINE,
    PMEM2_GRANULARITY_PAGE,
};
enum pmem2_granularity pmem2_map_get_store_granularity(struct pmem2_map *map);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmem2_map_get_store_granularity</b>() function reads granularity of the created mapping. The <i>map</i> parameter points to the structure describing mapping created using the <b>pmem2_map_new</b>(3) function. Concept of the granularity is described in <b>libpmem2</b>(7).</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_map_get_store_granularity</b>() function returns a granularity of the mapped area.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_map_new</b>(3), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
