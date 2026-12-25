---

title: "ibv_advise_mr(3)"
name: "ibv_advise_mr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_advise_mr/"
description: "ibv_advise_mr – Gives advice or directions to the kernel about an address range belongs to a memory region (MR)."
---

<p>ibv_advise_mr – Gives advice or directions to the kernel about an address range belongs to a memory region (MR).</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_advise_mr(<b>struct</b> ibv_pd *pd,
          <b>enum</b> ibv_advise_mr_advice advice,
          uint32_t flags,
          <b>struct</b> ibv_sge *sg_list,
          uint32_t num_sge)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_advise_mr()</b> Give advice or directions to the kernel about an address range belonging to a memory region (MR). Applications that are aware of future access patterns can use this verb in order to leverage this knowledge to improve system or application performance.</p>
<p><b>Conventional advice values</b></p>
<dl> 
<dt><i>IBV_ADVISE_MR_ADVICE_PREFETCH</i></dt> 
<dd>Pre-fetch a range of an on-demand paging MR. Make pages present with read-only permission before the actual IO is conducted. This would provide a way to reduce latency by overlapping paging-in and either compute time or IO to other ranges.</dd> 
<dt><i>IBV_ADVISE_MR_ADVICE_PREFETCH_WRITE</i></dt> 
<dd>Like IBV_ADVISE_MR_ADVICE_PREFETCH but with read-access and write-access permission to the fetched memory.</dd> 
<dt><i>IBV_ADVISE_MR_ADVICE_PREFETCH_NO_FAULT</i></dt> 
<dd>Pre-fetch a range of an on-demand paging MR without faulting. This allows presented pages in the CPU to become presented to the device.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>pd</i></dt> 
<dd>The protection domain (PD) associated with the MR.</dd> 
<dt><i>advice</i></dt> 
<dd>The requested advise value (as listed above).</dd> 
<dt><i>flags</i></dt> 
<dd>Describes the properties of the advise operation <b>Conventional</b> <b>advice values</b> <i>IBV_ADVISE_MR_FLAG_FLUSH</i></dd>
</dl>
<p>: Request to be a synchronized operation. Return to the caller after the operation is completed.</p>
<dl> 
<dt><i>sg_list</i></dt> 
<dd>Pointer to the s/g array When using IBV_ADVISE_OP_PREFETCH advise value, all the lkeys of all the scatter gather elements (SGEs) must be associated with ODP MRs (MRs that were registered with IBV_ACCESS_ON_DEMAND).</dd> 
<dt><i>num_sge</i></dt> 
<dd>Number of elements in the s/g array</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_advise_mr()</b> returns 0 when the call was successful, or the value of errno on failure (which indicates the failure reason).</p>
<dl> 
<dt><i>EOPNOTSUPP</i></dt> 
<dd>libibverbs or provider driver doesn’t support the ibv_advise_mr() verb (ENOSYS may sometimes be returned by old versions of libibverbs).</dd> 
<dt><i>ENOTSUP</i></dt> 
<dd>The advise operation isn’t supported.</dd> 
<dt><i>EFAULT</i></dt> 
<dd>In one of the following: o When the range requested is out of the MR bounds, or when parts of it are not part of the process address space. o One of the lkeys provided in the scatter gather list is invalid or with wrong write access.</dd> 
<dt><i>EINVAL</i></dt> 
<dd>In one of the following: o The PD is invalid. o The flags are invalid. o The requested address doesn’t belong to a MR, but a MW or something.</dd> 
<dt><i>EPERM</i></dt> 
<dd>In one of the following: o Referencing a valid lkey outside the caller’s security scope. o The advice is IBV_ADVISE_MR_ADVICE_PREFETCH_WRITE but the specified MR in the scatter gather list is not registered as writable access.</dd> 
<dt><i>ENOENT</i></dt> 
<dd>The providing lkeys aren’t consistent with the MR’s.</dd> 
<dt><i>ENOMEM</i></dt> 
<dd>Not enough memory. # NOTES</dd>
</dl>
<p>An application may pre-fetch any address range within an ODP MR when using the <b>IBV_ADVISE_MR_ADVICE_PREFETCH</b> or <b>IBV_ADVISE_MR_ADVICE_PREFETCH_WRITE</b> advice. Semantically, this operation is best-effort. That means the kernel does not guarantee that underlying pages are updated in the HCA or the pre-fetched pages would remain resident.</p>
<p>When using <b>IBV_ADVISE_MR_ADVICE_PREFETCH</b> or <b>IBV_ADVISE_MR_ADVICE_PREFETCH_WRITE</b> advice, the operation will be done in the following stages: o Page in the user pages to memory (pages aren’t pinned). o Get the dma mapping of these user pages. o Post the underlying page translations to the HCA.</p>
<p>If <b>IBV_ADVISE_MR_FLAG_FLUSH</b> is specified then the underlying pages are guaranteed to be updated in the HCA before returning SUCCESS. Otherwise the driver can choose to postpone the posting of the new translations to the HCA. When performing a local RDMA access operation it is recommended to use IBV_ADVISE_MR_FLAG_FLUSH flag with one of the pre-fetch advices to increase probability that the pages translations are valid in the HCA and avoid future page faults.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_reg_mr/">ibv_reg_mr</a></b>(3), <b><a href="/docs/linux/man/3-ibv_rereg_mr/">ibv_rereg_mr</a></b>(3), <b><a href="/docs/linux/man/3-ibv_dereg_mr/">ibv_dereg_mr</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Aviad Yehezkel <a href="mailto:aviadye@mellanox.com">aviadye@mellanox.com</a></p>
