---

title: "ibv_alloc_parent_domain(3)"
name: "ibv_alloc_parent_domain"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_alloc_parent_domain/"
description: "ibv_alloc_parent_domain(), ibv_dealloc_pd() – allocate and deallocate the parent domain object"
---

<p>ibv_alloc_parent_domain(), ibv_dealloc_pd() – allocate and deallocate the parent domain object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/verbs.h&gt;
struct ibv_pd *ibv_alloc_parent_domain(struct ibv_context *context, struct ibv_parent_domain_init_attr *attr);</code></pre><h2>DESCRIPTION</h2>
<p><b>ibv_alloc_parent_domain()</b> allocates a parent domain object for the RDMA device context <i>context.</i></p>
<p>The parent domain object extends the normal protection domain with additional objects, such as a thread domain.</p>
<p>A parent domain is completely interchangeable with the <i>struct ibv_pd</i> used to create it, and can be used as an input argument to any function accepting a <i>struct ibv_pd.</i></p>
<p>The behavior of each verb may be different if the verb is passed a parent domain <i>struct ibv_pd</i> that contains a <i>struct ibv_td pointer.</i> For instance the verb may choose to share resources between objects using the same thread domain. The exact behavior is provider dependent.</p>
<p>The <i>attr</i> argument specifies the following:</p>

<pre>enum ibv_parent_domain_init_attr_mask {
IBV_PARENT_DOMAIN_INIT_ATTR_ALLOCATORS = 1 &lt;&lt; 0,
IBV_PARENT_DOMAIN_INIT_ATTR_PD_CONTEXT = 1 &lt;&lt; 1,
IBV_PARENT_DOMAIN_INIT_ATTR_ALLOW_CC_UNPROTECTED_ALLOC = 1 &lt;&lt; 2,
};
struct ibv_parent_domain_init_attr {
struct ibv_pd *pd; /* reference to a protection domain, can't be NULL */
struct ibv_td *td; /* reference to a thread domain, or NULL */
uint32_t comp_mask;
void *(*alloc)(struct ibv_pd *pd, void *pd_context, size_t size,
               size_t alignment, uint64_t resource_type);
void (*free)(struct ibv_pd *pd, void *pd_context, void *ptr,
             uint64_t resource_type);
void *pd_context;
};</pre>
<p><b>ibv_dealloc_pd()</b> will deallocate the parent domain as its exposed as an ibv_pd <i>pd.</i> All resources created with the parent domain should be destroyed prior to deallocating the parent domain.</p> <h2>ARGUMENTS</h2>
<p><b>pd</b> Reference to the protection domain that this parent domain uses.</p>
<p><b>td</b> An optional thread domain that the parent domain uses.</p>
<p><b>comp_mask</b> Bit-mask of optional fields in the ibv_parent_domain_init_attr struct.</p>
<p><b>IBV_PARENT_DOMAIN_INIT_ATTR_ALLOW_CC_UNPROTECTED_ALLOC</b> When set, allows a provider to allocate unprotected/shared memory for provider-managed buffers when running in a Confidential Computing (CoCo) guest on a device that reports <b>IBV_DEVICE_CC_DMA_BOUNCE.</b> If the device does not report this flag, providers may continue to use plain memory. Applications opt in and then allocate memory through <b>ibv_alloc_buf()</b> and register it with <b>ibv_reg_buf_mr()</b> or <b>ibv_reg_mr_ex()</b> with <b>IBV_REG_MR_MASK_BUF.</b></p>
<p><b>alloc</b> Custom memory allocation function for this parent domain. Provider memory allocations will use this function to allocate the needed memory. The allocation function is passed the parent domain <b>pd</b> and the user-specified context <b>pd_context.</b> In addition, the callback receives the <b>size</b> and the <b>alignment</b> of the requested buffer, as well a vendor-specific <b>resource_type</b> , which is derived from the rdma_driver_id enum (upper 32 bits) and a vendor specific resource code. The function returns the pointer to the allocated buffer, or NULL to designate an error. It may also return <b>IBV_ALLOCATOR_USE_DEFAULT</b> asking the callee to allocate the buffer using the default allocator.</p>
<p>The callback makes sure the allocated buffer is initialized with zeros. It is also the responsibility of the callback to make sure the memory cannot be COWed, e.g. by using madvise(MADV_DONTFORK) or by allocating anonymous shared memory.</p>
<p><b>free</b> Callback to free memory buffers that were allocated using a successful alloc().</p>
<p><b>pd_context</b> A pointer for additional user-specific data to be associated with this parent domain. The pointer is passed back to the custom allocator functions.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_alloc_parent_domain()</b> returns a pointer to the allocated struct <i>ibv_pd</i> object, or NULL if the request fails (and sets errno to indicate the failure reason).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_alloc_parent_domain/">ibv_alloc_parent_domain</a></b>(3), <b><a href="/docs/linux/man/3-ibv_dealloc_pd/">ibv_dealloc_pd</a></b>(3), <b><a href="/docs/linux/man/3-ibv_alloc_pd/">ibv_alloc_pd</a></b>(3), <b><a href="/docs/linux/man/3-ibv_alloc_td/">ibv_alloc_td</a></b>(3)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Alex Rosenbaum &lt;alexr@mellanox.com&gt;</dt> 
 
<dt>Yishai Hadas &lt;yishaih@mellanox.com&gt;</dt> 

</dl>
