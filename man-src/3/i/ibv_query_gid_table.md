---
title: "ibv_query_gid_table(3)"
name: "ibv_query_gid_table"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_query_gid_table/"
description: "ibv_query_gid_table – query an InfiniBand device’s GID table"
---

<p>ibv_query_gid_table – query an InfiniBand device’s GID table</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
ssize_t ibv_query_gid_table(<b>struct</b> ibv_context *context,
                            <b>struct</b> ibv_gid_entry *entries,
                            size_t max_entries,
                            uint32_t flags);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_query_gid_table()</b> returns the valid GID table entries of the RDMA device context <i>context</i> at the pointer <i>entries</i>.</p>
<p>A caller must allocate <i>entries</i> array for the GID table entries it desires to query. This API returns only valid GID table entries.</p>
<p>A caller must pass non zero number of entries at <i>max_entries</i> that corresponds to the size of <i>entries</i> array.</p>
<p><i>entries</i> array must be allocated such that it can contain all the valid GID table entries of the device. If there are more valid GID entries than the provided value of <i>max_entries</i> and <i>entries</i> array, the call will fail. For example, if an RDMA device <i>context</i> has a total of 10 valid GID entries, <i>entries</i> should be allocated for at least 10 entries, and <i>max_entries</i> should be set appropriately.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>The context of the device to query.</dd> 
<dt><i>entries</i></dt> 
<dd>Array of ibv_gid_entry structs where the GID entries are returned. Please see <b>ibv_query_gid_ex</b>(3) man page for <i>ibv_gid_entry</i>.</dd> 
<dt><i>max_entries</i></dt> 
<dd>Maximum number of entries that can be returned.</dd> 
<dt><i>flags</i></dt> 
<dd>Extra fields to query post <i>entries-&gt;ndev_ifindex</i>, for now must be 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_query_gid_table()</b> returns the number of entries that were read on success or negative errno value on error. Number of entries returned is &lt;= max_entries.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_device/">ibv_query_device</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_port/">ibv_query_port</a></b>(3), <b>ibv_query_gid_ex</b>(3)</p> <h2>AUTHOR</h2>
<p>Parav Pandit <a href="mailto:parav@nvidia.com">parav@nvidia.com</a></p>
