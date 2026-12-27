---
title: "ibv_reg_mr_ex(3)"
name: "ibv_reg_mr_ex"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_reg_mr_ex/"
description: "ibv_reg_mr, ibv_reg_mr_iova, ibv_reg_dmabuf_mr, ibv_reg_mr_ex, ibv_dereg_mr – register or deregister a memory region (MR)"
---

<p>ibv_reg_mr, ibv_reg_mr_iova, ibv_reg_dmabuf_mr, ibv_reg_mr_ex, ibv_dereg_mr – register or deregister a memory region (MR)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/verbs.h&gt;
struct ibv_mr *ibv_reg_mr(struct ibv_pd *pd, void *addr,
                          size_t length, int access);
struct ibv_mr *ibv_reg_mr_iova(struct ibv_pd *pd, void *addr,
                               size_t length, uint64_t hca_va,
                               int access);
struct ibv_mr *ibv_reg_dmabuf_mr(struct ibv_pd *pd, uint64_t offset,
                                 size_t length, uint64_t iova,
                                 int fd, int access);
struct ibv_mr *ibv_reg_mr_ex(struct ibv_pd *pd, struct ibv_mr_init_attr *mr_init_attr");
int ibv_dereg_mr(struct ibv_mr *mr);</code></pre><h2>DESCRIPTION</h2>
<p><b>ibv_reg_mr()</b> registers a memory region (MR) associated with the protection domain <i>pd.</i> The MR's starting address is <i>addr</i> and its size is <i>length.</i> The argument <i>access</i> describes the desired memory protection attributes; it is either 0 or the bitwise OR of one or more of the following flags:</p>
<dl> 
<dt><b>IBV_ACCESS_LOCAL_WRITE </b></dt> 
<dd>Enable Local Write Access</dd> 
<dt><b>IBV_ACCESS_REMOTE_WRITE </b></dt> 
<dd>Enable Remote Write Access</dd> 
<dt><b>IBV_ACCESS_REMOTE_READ</b></dt> 
<dd>Enable Remote Read Access</dd> 
<dt><b>IBV_ACCESS_REMOTE_ATOMIC</b></dt> 
<dd>Enable Remote Atomic Operation Access (if supported)</dd> 
<dt><b>IBV_ACCESS_FLUSH_GLOBAL</b></dt> 
<dd>Enable Remote Flush Operation with global visibility placement type (if supported)</dd> 
<dt><b>IBV_ACCESS_FLUSH_PERSISTENT</b></dt> 
<dd>Enable Remote Flush Operation with persistence placement type (if supported)</dd> 
<dt><b>IBV_ACCESS_MW_BIND</b></dt> 
<dd>Enable Memory Window Binding</dd> 
<dt><b>IBV_ACCESS_ZERO_BASED</b></dt> 
<dd>Use byte offset from beginning of MR to access this MR, instead of a pointer address</dd> 
<dt><b>IBV_ACCESS_ON_DEMAND</b></dt> 
<dd>Create an on-demand paging MR</dd> 
<dt><b>IBV_ACCESS_HUGETLB</b></dt> 
<dd>Huge pages are guaranteed to be used for this MR, applicable with IBV_ACCESS_ON_DEMAND in explicit mode only</dd> 
<dt><b>IBV_ACCESS_RELAXED_ORDERING</b></dt> 
<dd>This setting allows the NIC to relax the order that data is transferred between the network and the target memory region. Relaxed ordering allows network initiated writes (such as incoming message send or RDMA write operations) to reach memory in an arbitrary order. This can improve the performance of some applications. However, relaxed ordering has the following impact: RDMA write-after-write message order is no longer guaranteed. (Send messages will still match posted receive buffers in order.) Back-to-back network writes that target the same memory region leave the region in an unknown state. Relaxed ordering does not change completion semantics, such as data visibility. That is, a completion still ensures that all data is visible, including data from prior transfers. Relaxed ordered operations will also not bypass atomic operations.</dd>
</dl>
<p>If <b>IBV_ACCESS_REMOTE_WRITE</b> or <b>IBV_ACCESS_REMOTE_ATOMIC</b> is set, then <b>IBV_ACCESS_LOCAL_WRITE</b> must be set too.</p>
<p>Local read access is always enabled for the MR.</p>
<p>To create an implicit ODP MR, IBV_ACCESS_ON_DEMAND should be set, addr should be 0 and length should be SIZE_MAX.</p>
<p>If <b>IBV_ACCESS_HUGETLB</b> is set, then application awares that for this MR all pages are huge and must promise it will never do anything to break huge pages.</p>
<p><b>ibv_reg_mr_iova()</b> ibv_reg_mr_iova is the same as the normal reg_mr, except that the user is allowed to specify the virtual base address of the MR when accessed through a lkey or rkey. The offset in the memory region is computed as 'addr + (iova - hca_va)'. Specifying 0 for hca_va has the same effect as IBV_ACCESS_ZERO_BASED.</p>
<p><b>ibv_reg_dmabuf_mr()</b> registers a dma-buf based memory region (MR) associated with the protection domain <i>pd.</i> The MR starts at <i>offset</i> of the dma-buf and its size is <i>length.</i> The dma-buf is identified by the file descriptor <i>fd.</i> The argument <i>iova</i> specifies the virtual base address of the MR when accessed through a lkey or rkey. It must have the same page offset as <i>offset.</i> The argument <i>access</i> describes the desired memory protection attributes; it is similar to the ibv_reg_mr case except that only the following flags are supported: <b>IBV_ACCESS_LOCAL_WRITE, IBV_ACCESS_REMOTE_WRITE, IBV_ACCESS_REMOTE_READ, IBV_ACCESS_REMOTE_ATOMIC, IBV_ACCESS_RELAXED_ORDERING.</b></p>
<p><b>ibv_reg_mr_ex()</b> ibv_reg_mr_ex is a an API that enables all the variants of the other ibv_reg_mr_xxx() that desecibed in that man page. It has the <i>mr_init_attr-&gt;comp_mask</i> field to let application mark which fields are applicable. In addition, it includes the <i>mr_init_attr-&gt;dmah</i> which can be used to include an ibv_dmah object that will be used for that MR. It also includes the <i>mr_init_attr-&gt;buf</i> field, selected by <b>IBV_REG_MR_MASK_BUF,</b> which can be used to register a buffer handle returned by <b>ibv_alloc_buf</b>(3). When <b>IBV_REG_MR_MASK_BUF</b> is set, <i>mr_init_attr-&gt;buf</i> must point to the buffer handle and <i>mr_init_attr-&gt;addr</i> and <i>mr_init_attr-&gt;length</i> describe the buffer range to register. The protection domain must be the same protection domain used to allocate the buffer, and the range must be within the allocated buffer. The other fields on the input pointer have the same meaning as of the fields that described in that man page for the other verbs.</p>
<p><b>ibv_dereg_mr()</b> deregisters the MR <i>mr.</i></p> <h2>RETURN VALUE</h2>
<p><b>ibv_reg_mr() / ibv_reg_mr_iova() / ibv_reg_dmabuf_mr() / ibv_reg_mr_ex()</b> returns a pointer to the registered MR, or NULL if the request fails. The local key (<b>L_Key</b>) field <b>lkey</b> is used as the lkey field of struct ibv_sge when posting buffers with ibv_post_* verbs, and the the remote key (<b>R_Key</b>) field <b>rkey</b> is used by remote processes to perform Atomic and RDMA operations. The remote process places this <b>rkey</b> as the rkey field of struct ibv_send_wr passed to the ibv_post_send function.</p>
<p><b>ibv_dereg_mr()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>NOTES</h2>
<p><b>ibv_dereg_mr()</b> fails if any memory window is still bound to this MR.</p>
<p><b>ibv_reg_mr_ex()</b> One among mr_init_attr-&gt;fd and mr_init_attr-&gt;addr is required, both can't come together. When <b>IBV_REG_MR_MASK_BUF</b> is set, <i>mr_init_attr-&gt;buf</i> identifies the buffer handle returned by <b>ibv_alloc_buf</b>(3), and <i>mr_init_attr-&gt;addr</i> is required and <b>IBV_REG_MR_MASK_ADDR</b> must be set; the address selects the registered range within <i>mr_init_attr-&gt;buf;</i></p>
<p>For a dma-buf backed buffer, the caller must not set <i>mr_init_attr-&gt;fd,</i> <i>mr_init_attr-&gt;fd_offset,</i> or <i>mr_init_attr-&gt;iova</i> because libibverbs derives them from the buffer handle.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_alloc_pd/">ibv_alloc_pd</a></b>(3), <b>ibv_alloc_buf</b>(3), <b><a href="/docs/linux/man/3-ibv_post_send/">ibv_post_send</a></b>(3), <b><a href="/docs/linux/man/3-ibv_post_recv/">ibv_post_recv</a></b>(3), <b><a href="/docs/linux/man/3-ibv_post_srq_recv/">ibv_post_srq_recv</a></b>(3)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Dotan Barak &lt;dotanba@gmail.com&gt;</dt> 

</dl>
