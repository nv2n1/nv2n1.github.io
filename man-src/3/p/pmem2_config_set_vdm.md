---
title: "pmem2_config_set_vdm(3)"
name: "pmem2_config_set_vdm"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_config_set_vdm/"
description: "pmem2_config_set_vdm()(DEPRECATED), pmem2_memcpy_async()(DEPRECATED), pmem2_memmove_async()(DEPRECATED), pmem2_memset_async()(DEPRECATED) – asynchronous data movement operations"
---

<p><b>pmem2_config_set_vdm</b>()(DEPRECATED), <b>pmem2_memcpy_async</b>()(DEPRECATED), <b>pmem2_memmove_async</b>()(DEPRECATED), <b>pmem2_memset_async</b>()(DEPRECATED) - asynchronous data movement operations</p> <p>NOTICE: Support for async functions is deprecated since PMDK 1.13.0 release and will be removed in the PMDK 1.14.0 release along with the miniasync dependency.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#define PMEM2_USE_MINIASYNC 1
#include &lt;libpmem2.h&gt;
struct pmem2_future;
int pmem2_config_set_vdm(struct pmem2_config *cfg, struct vdm *vdm);
struct pmem2_future pmem2_memcpy_async(struct pmem2_map *map,
    void *pmemdest, const void *src, size_t len, unsigned flags);
struct pmem2_future pmem2_memmove_async(struct pmem2_map *map, void *pmemdest, const void *src,
    size_t len, unsigned flags)
struct pmem2_future pmem2_memset_async(struct pmem2_map *map,
    void *pmemstr,  int c, size_t n, unsigned flags)
{
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>To use those functions, you must have <i>libminiasync</i> installed. Those functions use futures and vdm (virtual data mover) concepts from this library. Please check <b>miniasync</b>(7) for more details.</p>
<p>The struct <b>pmem2_future</b> is a structure describing a task to be done asynchronously taking into account persistence of the operation. It means that by the time the future is complete, all the data is safely written into a persistent domain.</p>
<p>The <b>pmem2_config_set_vdm</b> sets a vdm structure in the <i>pmem2_config</i>. This structure will be used by pmem2_*_async functions, to create a <i>pmem2_future</i>. If vdm is not set in the config, pmem2_map_new will use a default one which uses a pmem2 memory movement functions to perform memory operations. (<b>pmem2_get_memcpy_fn</b>(3), <b>pmem2_get_memmove_fn</b>(3), <b>pmem2_get_memset_fn</b>(3)).</p>
<p>The <b>pmem2_memcpy_async</b> uses <i>vdm</i> structure held inside the <i>pmem2_map</i> structure to initialise and returns <b>pmem2_future</b>. This future will perform memcpy operation defined in <i>vdm</i> to copy <i>len</i> bytes from <i>src</i> to <i>pmemdest</i>. In the current implementation <i>flags</i> are ignored.</p>
<p>The <b>pmem2_memmove_async</b> returns <b>pmem2_future</b> which will perform memmove operation defined in <i>vdm</i> to copy <i>len</i> bytes from <i>src</i> to <i>pmemdest</i>. In the current implementation <i>flags</i> are ignored.</p>
<p>The <b>pmem2_memset_async</b> returns <b>pmem2_future</b> which will perform memset operation defined in <i>vdm</i> to fill <i>n</i> bytes from <i>pmemstr</i> with value of int <i>c</i> interpreted as unsigned char. In the current implementation <i>flags</i> are ignored.</p> <h2>RETURN VALUE</h2>
<p>The <b>pmem2_config_set_vdm</b> always return 0.</p>
<p>The <b>pmem2_memcpy_async</b> returns a new instance of <b>pmem2_future</b> performing memcpy operation. You can execute returned structure using methods from the <b>libminiasync</b>() library such as <b>FUTURE_BUSY_POLL</b>(3).</p>
<p>The <b>pmem2_memmove_async</b> returns a new instance of <b>pmem2_future</b> performing memmove operation.</p>
<p>The <b>pmem2_memset_async</b> returns a new instance of <b>pmem2_future</b> performing memset operation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-memmove/">memmove</a></b>(3), <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3), <b>pmem2_get_drain_fn</b>(3), <b>pmem2_get_memcpy_fn</b>(3), <b>pmem2_get_memset_fn</b>(3), <b>pmem2_map_new</b>(3), <b>pmem2_get_persist_fn</b>(3), <b>vdm_memcpy</b>(3), <b>miniasync</b>(7), <b>miniasync_future</b>(7), <b>libpmem2</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>
