---
title: "ibv_query_gid_ex(3)"
name: "ibv_query_gid_ex"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_query_gid_ex/"
description: "ibv_query_gid_ex – Query an InfiniBand port’s GID table entry"
---

<p>ibv_query_gid_ex – Query an InfiniBand port’s GID table entry</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_query_gid_ex(<b>struct</b> ibv_context *context,
                     uint32_t port_num,
                     uint32_t gid_index,
                     <b>struct</b> ibv_gid_entry *entry,
                     uint32_t flags);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_query_gid_ex()</b> returns the GID entry at <i>entry</i> for <i>gid_index</i> of port <i>port_num</i> for device context <i>context</i>.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>The context of the device to query.</dd> 
<dt><i>port_num</i></dt> 
<dd>The number of port to query its GID table.</dd> 
<dt><i>gid_index</i></dt> 
<dd>The index of the GID table entry to query.</dd> 
<dt>## <i>entry</i> Argument</dt> 
<dd>An ibv_gid_entry struct, as defined in &lt;infiniband/verbs.h&gt;.</dd>
<dd> <pre><b>struct</b> ibv_gid_entry {
        <b>union</b> ibv_gid gid;
        uint32_t gid_index;
        uint32_t port_num;
        uint32_t gid_type;
        uint32_t ndev_ifindex;
};
    </pre> </dd> 
 
<dd> <pre>*gid*
    </pre> </dd></dl>
<p>: The GID entry.</p>
<dl> 
 
<dd> <pre>*gid_index*
    </pre> </dd>
</dl>
<p>: The GID table index of this entry.</p>
<dl> 
 
<dd> <pre>*port_num*
    </pre> </dd>
</dl>
<p>: The port number that this GID belongs to.</p>
<dl> 
 
<dd> <pre>*gid_type*
    </pre> </dd>
</dl>
<p>: enum ibv_gid_type, can be one of IBV_GID_TYPE_IB, IBV_GID_TYPE_ROCE_V1 or IBV_GID_TYPE_ROCE_V2.</p>
<dl> 
 
<dd> <pre>*ndev_ifindex*
    </pre> </dd>
</dl>
<p>: The interface index of the net device associated with this GID. It is 0 if there is no net device associated with it.</p>
<dl> 
<dt><i>flags</i></dt> 
<dd>Extra fields to query post <i>ndev_ifindex</i>, for now must be 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_query_gid_ex()</b> returns 0 on success or errno value on error.</p> <h2>ERRORS</h2>
<dl> 
<dt>ENODATA</dt> 
<dd><i>gid_index</i> is within the GID table size of port <i>port_num</i> but there is no data in this index.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_device/">ibv_query_device</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_pkey/">ibv_query_pkey</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_port/">ibv_query_port</a></b>(3), <b>ibv_query_gid_table</b>(3)</p> <h2>AUTHOR</h2>
<p>Parav Pandit <a href="mailto:parav@nvidia.com">parav@nvidia.com</a></p>
