---
title: "rdma-link(8)"
name: "rdma-link"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdma-link/"
description: "rdma-link – rdma link configuration"
---

<p>rdma-link – rdma link configuration</p> <h2>SYNOPSIS</h2>
<p>rdma [ OPTIONS ] link { COMMAND | help }</p><p>OPTIONS := { -V[ersion] | -d[etails] }</p><p>rdma link show [ DEV/PORT_INDEX ]</p><p>rdma link add NAME type TYPE netdev NETDEV</p><p>rdma link delete NAME</p><p>rdma link help</p><h2>DESCRIPTION</h2> <h3>rdma link show - display rdma link attributes</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the RDMA link to show. If this argument is omitted all links are listed.</p>
 <h3>rdma link add - add an rdma link</h3>
<p>Add an rdma link for the specified type to the network device.</p>
<p><b>NAME</b> - specifies the new name of the rdma link to add</p>
<p><b>TYPE</b> - specifies which rdma type to use. Link types:</p>
<p> <br/> <b>rxe</b> - Soft RoCE driver</p>
<p><b>siw</b> - Soft iWARP driver <br/>
</p>
<p><b>NETDEV</b> - specifies the network device to which the link is bound</p>
 <h3>rdma link delete NAME - delete an rdma link</h3>
<p><b>NAME</b> - specifies the name of the rdma link to delete</p> <h2>EXAMPLES</h2>
<p>rdma link show</p>
<p>Shows the state of all rdma links on the system.</p>
<p>rdma link show mlx5_2/1</p>
<p>Shows the state of the specified rdma link.</p>
<p>rdma link add rxe_eth0 type rxe netdev eth0</p>
<p>Adds a RXE link named rxe_eth0 to network device eth0.</p>
<p>rdma link del rxe_eth0</p>
<p>Removes RXE link rxe_eth0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rdma/">rdma</a></b>(8), <b><a href="/docs/linux/man/8-rdma-dev/">rdma-dev</a></b>(8), <b><a href="/docs/linux/man/8-rdma-resource/">rdma-resource</a></b>(8), <b><a href="/docs/linux/man/8-rdma-statistic/">rdma-statistic</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Leon Romanovsky &lt;leonro@mellanox.com&gt;</p>
