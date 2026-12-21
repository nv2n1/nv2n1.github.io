---
title: "rdma-resource(8)"
name: "rdma-resource"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdma-resource/"
description: "rdma-resource – rdma resource configuration"
---

<p>rdma-resource – rdma resource configuration</p> <h2>SYNOPSIS</h2>
<p>rdma [ OPTIONS ] RESOURCE { COMMAND | help }</p><p>RESOURCE := { cm_id | cq | mr | pd | qp | ctx | srq | frmr_pools }</p><p>OPTIONS := { -j[son] | -d[etails] }</p><p>rdma resource show [ DEV/PORT_INDEX ]</p><p>rdma resource set frmr_pools dev DEV aging AGING_PERIOD</p><p>rdma resource set frmr_pools dev DEV pinned POOL_KEY PINNED_VALUE</p><p>rdma resource help</p><h2>DESCRIPTION</h2> <h3>rdma resource show - display rdma resource tracking information</h3>
<p><i>DEV/PORT_INDEX</i> - specifies the RDMA link to show. If this argument is omitted all links are listed.</p>
 <h3>rdma resource set - configure resource related parameters</h3>
<p><i>DEV</i> - specifies the RDMA device to configure.</p>

<p><i>AGING_PERIOD</i> - specifies the aging period in seconds for unused FRMR handles. Handles unused for this period will be freed.</p>

<p><i>POOL_KEY</i> - specifies the pool key that identifies a specific FRMR pool. The key is a colon-separated list of hexadecimal fields in the format vendor_key:num_dma_blocks:access_flags:ats.</p>

<p><i>PINNED_VALUE</i> - specifies the pinned value for the FRMR pool. A non-zero value pins handles to the pool, preventing them from being freed by the aging mechanism.</p>
 <h2>EXAMPLES</h2>
<p>rdma resource show</p>
<p>Shows summary for all devices on the system.</p>
<p>rdma resource show mlx5_2</p>
<p>Shows the state of the specified rdma device.</p>
<p>rdma res show qp link mlx5_4</p>
<p>Get all QPs for the specific device.</p>
<p>rdma res show qp link mlx5_4/1</p>
<p>Get QPs of specific port.</p>
<p>rdma res show qp link mlx5_4/0</p>
<p>Provide illegal port number (0 is illegal).</p>
<p>rdma res show qp link mlx5_4/-</p>
<p>Get QPs which have not assigned port yet.</p>
<p>rdma res show qp link mlx5_4/- -d</p>
<p>Detailed view.</p>
<p>rdma res show qp link mlx5_4/- -dd</p>
<p>Detailed view including driver-specific details.</p>
<p>rdma res show qp link mlx5_4/1 lqpn 0-6</p>
<p>Limit to specific Local QPNs.</p>
<p>rdma res show qp link mlx5_4/1 lqpn 6 -r</p>
<p>Driver specific details in raw format.</p>
<p>rdma resource show cm_id dst-port 7174</p>
<p>Show CM_IDs with destination ip port of 7174.</p>
<p>rdma resource show cm_id src-addr 172.16.0.100</p>
<p>Show CM_IDs bound to local ip address 172.16.0.100.</p>
<p>rdma resource show cq pid 30489</p>
<p>Show CQs belonging to pid 30489.</p>
<p>rdma resource show ctx ctxn 1</p>
<p>Show contexts that have index equal to 1.</p>
<p>rdma resource show srq lqpn 5-7</p>
<p>Show SRQs that the QPs with lqpn 5-7 are associated with.</p>
<p>rdma resource show frmr_pools ats 1</p>
<p>Show FRMR pools that have ats attribute set.</p>
<p>rdma resource set frmr_pools dev rocep8s0f0 aging 120</p>
<p>Set the aging period for FRMR pools on device rocep8s0f0 to 120 seconds.</p>
<p>rdma resource set frmr_pools dev rocep8s0f0 pinned 0:1000:0:0 25000</p>
<p>Pin 25000 handles to the FRMR pool identified by key 0:1000:0:0 on device rocep8s0f0 to prevent them from being freed.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rdma/">rdma</a></b>(8), <b><a href="/docs/linux/man/8-rdma-dev/">rdma-dev</a></b>(8), <b><a href="/docs/linux/man/8-rdma-link/">rdma-link</a></b>(8), <b><a href="/docs/linux/man/8-rdma-statistic/">rdma-statistic</a></b>(8),</p>
 <h2>AUTHOR</h2>
<p>Leon Romanovsky &lt;leonro@mellanox.com&gt;</p>
