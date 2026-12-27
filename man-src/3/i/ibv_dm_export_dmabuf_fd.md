---
title: "ibv_dm_export_dmabuf_fd(3)"
name: "ibv_dm_export_dmabuf_fd"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_dm_export_dmabuf_fd/"
description: "ibv_dm_export_dmabuf_fd – export dmabuf fd for a given ibv_dm."
---

<p>ibv_dm_export_dmabuf_fd – export dmabuf fd for a given ibv_dm.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_dm_export_dmabuf_fd(<b>struct</b> ibv_dm *dm);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_dm_export_dmabuf_fd()</b> exports a dmabuf fd that is associated with the given <i>dm</i>.</p>
<p>The returned fd can be later used for DMA and RDMA operations associated with it.</p>
<p>Once the usage has been ended close() should be called while supplying the fd.</p>
<p>This call will release resources that were earlier allocated using the <b>ibv_dm_export_dmabuf_fd()</b> API.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dm</i></dt> 
<dd>An ibv_dm pointer to export the dmabuf fd for its memory.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_dm_export_dmabuf_fd()</b> returns an fd number &gt;= 0 upon success, or -1 if the request fails and errno set to the error.</p> <h2>SEE ALSO</h2>
<p><b>ibv_reg_mr_ex</b>(3)</p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@nvidia.com">yishaih@nvidia.com</a></p>
