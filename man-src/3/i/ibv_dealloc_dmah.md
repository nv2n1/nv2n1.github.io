---
title: "ibv_dealloc_dmah(3)"
name: "ibv_dealloc_dmah"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_dealloc_dmah/"
description: "ibv_alloc_dmah – allocate a dma handle"
---

<p>ibv_alloc_dmah – allocate a dma handle</p>
<p>int ibv_dealloc_dmah - deallocate a dma handle</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
<b>struct</b> ibv_dmah *ibv_alloc_dmah(<b>struct</b> ibv_context *context, <b>struct</b> ibv_dmah_init_attr *attr);
int ibv_dealloc_dmah(<b>struct</b> ibv_dmah *dmah);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_alloc_dmah()</b> allocates an <i>ibv_dmah</i> object that is associated with the given <i>context</i> and the input <i>attr</i> parameter.</p>
<p>The allocated handle can be later used for optimizing DMA and RDMA operations associated with a registered memory region.</p>
<p>Once the <i>ibv_dmah</i> usage has been ended <i>ibv_dealloc_dmah()</i> should be called.</p>
<p>This call will release resources that were earlier allocated using the <b>ibv_alloc_dmah()</b> API.</p> <h2>ARGUMENTS</h2> <h3>attr</h3>
<dl> 
 
<dd> <pre><b>enum</b> ibv_tph_mem_type {
    IBV_TPH_MEM_TYPE_VM, <i>/* volatile memory */</i>
    IBV_TPH_MEM_TYPE_PM, <i>/* persistent memory */</i>
};
<b>enum</b> ibv_dmah_init_attr_mask {
    IBV_DMAH_INIT_ATTR_MASK_CPU_ID = 1 &lt;&lt; 0,
    IBV_DMAH_INIT_ATTR_MASK_PH = 1 &lt;&lt; 1,
    IBV_DMAH_INIT_ATTR_MASK_TPH_MEM_TYPE = 1 &lt;&lt; 2,
};
<b>struct</b> ibv_dmah_init_attr {
    uint32_t comp_mask; <i>/* From ibv_dmah_init_attr_mask */</i>
    uint32_t cpu_id;
    uint8_t ph;
    uint8_t tph_mem_type; <i>/* From enum ibv_tph_mem_type */</i>
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>comp_mask</i></dt> 
<dd>Bitmask specifying what fields in the structure are valid.</dd> 
<dt><i>cpu_id</i></dt> 
<dd>The cpu id that the dma handle refers to.</dd> 
<dt><i>ph</i></dt> 
<dd>Processing hints, used to aid in optimizing the handling of transactions over PCIe.</dd> 
<dt><i>tph_mem_type</i></dt> 
<dd>The target memory type, one among <i>enum ibv_tph_mem_type</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_alloc_dmah()</b> returns a pointer to the allocated dma handle object, or NULL if the request fails.</p>
<p><b>ibv_dealloc_dmah()</b> returns 0 upon success, otherwise the errno value.</p> <h2>SEE ALSO</h2>
<p><b>ibv_reg_mr_ex</b>(3)</p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@nvidia.com">yishaih@nvidia.com</a></p>
