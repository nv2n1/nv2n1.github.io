---
title: "rdma-dev(8)"
name: "rdma-dev"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdma-dev/"
description: "rdma-dev – RDMA device configuration"
---

<p>rdma-dev – RDMA device configuration</p> <h2>SYNOPSIS</h2>
<p>rdma [ OPTIONS ] dev { COMMAND | help }</p><p>OPTIONS := { -V[ersion] | -d[etails] }</p><p>rdma dev show [ DEV ]</p><p>rdma dev set [ DEV ] name NEWNAME</p><p>rdma dev set [ DEV ] netns {NSNAME|PID}</p><p>rdma dev set [ DEV ] adaptive-moderation [on/off]</p><p>rdma dev add [ NAME ] type [ TYPE ] parent [ PARENT_DEV ]</p><p>rdma dev delete [ NAME ]</p><p>rdma dev help</p><h2>DESCRIPTION</h2> <h3>rdma dev set - rename RDMA device or set network namespace or set RDMA device adaptive-moderation</h3> <h3>rdma dev show - display RDMA device attributes</h3>
<p><i>DEV</i> - specifies the RDMA device to show. If this argument is omitted all devices are listed.</p>
 <h3>rdma dev add - add a RDMA device</h3>
<p>Add a RDMA device with a specific type and parent IB device. This new device provides a subset of functionalities defined in the IBTA spec.</p>
 <h3>rdma dev delete - delete a RDMA device</h3>
<p>Delete a RDMA device which was created with the &quot;add&quot; command. <i>NAME</i> - The name of the device being added/deleted.</p>
<p><i>TYPE</i> - The type of the device being added. It specifies which functionalities it provides. Supported device type:</p>
<p> <br/> <b>SMI</b> - A device with this type provides SMI (QP0) interface. This device and its parent associates with the same HCA port and shares the physical link, so when the parent doesn't support SMI, then this type of device can be created to allow the subnet manager to configure the link. <br/>
</p>
<p><i>PARENT_DEV</i> - The name of its parent IB device.</p>
 <h2>EXAMPLES</h2>
<p>rdma dev</p>
<p>Shows the state of all RDMA devices on the system.</p>
<p>rdma dev show mlx5_3</p>
<p>Shows the state of the specified RDMA device.</p>
<p>rdma dev set mlx5_3 name rdma_0</p>
<p>Renames the mlx5_3 device to rdma_0.</p>
<p>rdma dev set mlx5_3 netns foo rdma dev set mlx5_3 netns 1234</p>
<p>Changes the network namespace of RDMA device to foo where foo was previously created using the iproute2 ip command.</p>
<p>rdma dev set mlx5_3 adaptive-moderation [on/off]</p>
<p>Sets the state of adaptive interrupt moderation for the RDMA device.</p>
<p>This is a global setting for the RDMA device but the value is printed for each CQ individually because the state is constant from CQ allocation.</p>
<p>rdma dev add smi1 type SMI parent ibp8s0f1</p>
<p>Adds a new IB device with name &quot;smi1&quot;, type &quot;SMI&quot;, and &quot;ibp8s0f1&quot; as its parent device.</p>
<p>rdma dev delete smi1</p>
<p>Deletes the IB device &quot;smi1&quot;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-rdma/">rdma</a></b>(8), <b><a href="/docs/linux/man/8-rdma-link/">rdma-link</a></b>(8), <b><a href="/docs/linux/man/8-rdma-resource/">rdma-resource</a></b>(8), <b><a href="/docs/linux/man/8-rdma-system/">rdma-system</a></b>(8), <b><a href="/docs/linux/man/8-rdma-statistic/">rdma-statistic</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Leon Romanovsky &lt;leonro@mellanox.com&gt; <br/> Mark Zhang &lt;markzhang@nvidia.com&gt;</p>
