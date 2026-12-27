---
title: "ibv_reg_buf_mr(3)"
name: "ibv_reg_buf_mr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_reg_buf_mr/"
description: "ibv_alloc_buf, ibv_free_buf, ibv_reg_buf_mr – allocate provider-aware buffers and register them as memory regions"
---

<p>ibv_alloc_buf, ibv_free_buf, ibv_reg_buf_mr – allocate provider-aware buffers and register them as memory regions</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
void *ibv_alloc_buf(<b>struct</b> ibv_pd *pd, size_t size, <b>struct</b> ibv_buf **buf);
void ibv_free_buf(<b>struct</b> ibv_buf *buf);
<b>struct</b> ibv_mr *ibv_reg_buf_mr(<b>struct</b> ibv_pd *pd, <b>struct</b> ibv_buf *buf, void *addr,
                              size_t length, int access);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_alloc_buf()</b> allocates a buffer using the allocation method selected by the provider for the protection domain <i>pd</i>. On success it returns the mapped address and stores an opaque buffer handle in <i>buf</i>. The handle is used by <b>ibv_free_buf()</b>, <b>ibv_reg_buf_mr()</b>, and <b>ibv_reg_mr_ex()</b> with <b>IBV_REG_MR_MASK_BUF</b>, and must not be interpreted by applications.</p>
<p><b>ibv_free_buf()</b> releases a buffer handle returned by <b>ibv_alloc_buf()</b>. The protection domain used for allocation must remain valid until the buffer is freed.</p>
<p><b>ibv_reg_buf_mr()</b> registers a memory region for a buffer returned by <b>ibv_alloc_buf()</b>. Applications can register the same buffer through <b>ibv_reg_mr_ex()</b> by setting both <b>IBV_REG_MR_MASK_BUF</b> and <b>IBV_REG_MR_MASK_ADDR</b>, passing the buffer handle in mr_init_attr-&gt;buf and the address to register in mr_init_attr-&gt;addr. When <b>IBV_REG_MR_MASK_BUF</b> is set the caller must not set <b>IBV_REG_MR_MASK_FD</b> or <b>IBV_REG_MR_MASK_FD_OFFSET</b>, and, for a DMA-buf backed buffer, must not set <b>IBV_REG_MR_MASK_IOVA</b>; libibverbs derives these from the buffer handle and otherwise fails with <b>EINVAL</b>. The <i>pd</i> argument must be the same protection domain that was used to allocate the buffer. If a different protection domain is supplied, registration fails with <b>EINVAL</b>. For ordinary memory it behaves like <b>ibv_reg_mr()</b>. For provider allocations backed by a DMA-buf, it registers the corresponding DMA-buf range using the metadata stored in the opaque <i>buf</i> handle.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>pd</i></dt> 
<dd>For <b>ibv_alloc_buf()</b>, the protection domain (or parent domain) to allocate from; its provider selects the buffer’s backing allocation method. It must remain valid until the buffer is freed with <b>ibv_free_buf()</b>. For <b>ibv_reg_buf_mr()</b>, the same protection domain that allocated <i>buf</i> (otherwise registration fails with <b>EINVAL</b>).</dd> 
<dt><i>size</i></dt> 
<dd>Size of the buffer to allocate, in bytes (<b>ibv_alloc_buf()</b>).</dd> 
<dt><i>buf</i></dt> 
<dd>For <b>ibv_alloc_buf()</b>, an output parameter set on success to an opaque buffer handle. For <b>ibv_free_buf()</b> and <b>ibv_reg_buf_mr()</b>, the buffer handle returned by <b>ibv_alloc_buf()</b> to be released or registered, respectively.</dd> 
<dt><i>addr</i></dt> 
<dd>The start address to register (<b>ibv_reg_buf_mr()</b>): the buffer base returned by <b>ibv_alloc_buf()</b> or an address within that buffer.</dd> 
<dt><i>length</i></dt> 
<dd>Length in bytes to register (<b>ibv_reg_buf_mr()</b>); <i>addr</i> + <i>length</i> must stay within the buffer.</dd> 
<dt><i>access</i></dt> 
<dd>Access flags for the memory region (<b>ibv_reg_buf_mr()</b>), the same as for <b>ibv_reg_mr()</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_alloc_buf()</b> returns the mapped buffer address on success, or NULL if the request fails.</p>
<p><b>ibv_reg_buf_mr()</b> returns a pointer to the registered MR on success, or NULL if the request fails.</p>
<p><b>ibv_free_buf()</b> does not return a value.</p> <h2>NOTES</h2>
<p>Applications running in a CoCo guest that need unprotected/shared memory should first create a parent domain with <b>IBV_PARENT_DOMAIN_INIT_ATTR_ALLOW_CC_UNPROTECTED_ALLOC</b>, then use that parent domain as the <i>pd</i> argument to <b>ibv_alloc_buf()</b> and <b>ibv_reg_buf_mr()</b> (or <b>ibv_reg_mr_ex()</b> with <b>IBV_REG_MR_MASK_BUF</b>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_alloc_parent_domain/">ibv_alloc_parent_domain</a></b>(3), <b><a href="/docs/linux/man/3-ibv_reg_mr/">ibv_reg_mr</a></b>(3), <b>ibv_reg_mr_ex</b>(3), <b>ibv_reg_dmabuf_mr</b>(3)</p>
