---
title: "ibv_query_port_speed(3)"
name: "ibv_query_port_speed"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_query_port_speed/"
description: "ibv_query_port_speed – query an RDMA port’s effective bandwidth in 100Mb/s granularity"
---

<p>ibv_query_port_speed – query an RDMA port’s effective bandwidth in 100Mb/s granularity</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_query_port_speed(<b>struct</b> ibv_context *context, uint32_t port_num, uint64_t *port_speed);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_query_port_speed()</b> Queries the device of the context at the given port number for the effective bandwidth of the port in 100Mb/s granularity.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 

<dd> <pre>  The device context.
    </pre> </dd></dl>
<dl> 
<dt><i>port_num</i></dt> 

<dd> <pre>  The device port number which needs to be queried.
    </pre> </dd></dl>
<dl> 
<dt><i>port_speed</i></dt> 
<dd>The effective bandwidth of port for device context in a granularity of 100 Mb/s</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ibv_query_port_speed()</b> Returns 0 on success, or the value of errno on failure (which indicates the failure reason)</p> <h2>NOTES</h2>
<p>port_speed pointer value is valid only when the function returns 0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_query_port/">ibv_query_port</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Patrisious Haddad <a href="mailto:phaddad@nvidia.com">phaddad@nvidia.com</a> Or Har-Toov <a href="mailto:ohartoov@nvidia.com">ohartoov@nvidia.com</a></p>
