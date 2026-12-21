---
title: "rdma-statistic(8)"
name: "rdma-statistic"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdma-statistic/"
description: "rdma-statistic – RDMA statistic counter configuration"
---

<p>rdma-statistic – RDMA statistic counter configuration</p> <h2>SYNOPSIS</h2>
<p>rdma [ OPTIONS ] statistic { COMMAND | help }</p><p>rdma statistic { OBJECT } show</p><p>rdma statistic [ OBJECT ] show link [ DEV/PORT_INDX ] [ FILTER_NAME FILTER_VALUE ]</p><p>rdma statistic OBJECT mode</p><p>rdma statistic OBJECT set COUNTER_SCOPE [ DEV/PORT_INDEX ] auto { CRITERIA | off } [ optional-counters | on/off ]</p><p>rdma statistic OBJECT bind COUNTER_SCOPE [ DEV/PORT_INDEX ] [ OBJECT-ID ] [ COUNTER-ID ]</p><p>rdma statistic OBJECT unbind COUNTER_SCOPE [ DEV/PORT_INDEX ] [ COUNTER-ID ] [ OBJECT-ID ]</p><p>rdma statistic mode [ supported ] link [ DEV/PORT_INDEX ]</p><p>rdma statistic set link [ DEV/PORT_INDEX ] optional-counters [ OPTIONAL-COUNTERS ]</p><p>rdma statistic unset link [ DEV/PORT_INDEX ] optional-counters</p><p>COUNTER_SCOPE := { link | dev }</p><p>OBJECT := { qp | mr }</p><p>CRITERIA := { type | pid }</p><p>FILTER_NAME := { cntn | lqpn | pid | qp-type }</p><h2>DESCRIPTION</h2> <h3>rdma statistic [object] show - display RDMA statistics</h3>
<p>Queries the specified RDMA device for RDMA and driver-specific statistics. Shows the default hw counters if object is not specified.</p>

<p><i>DEV</i> - specifies counters on this RDMA device to show.</p>
<p><i>PORT_INDEX</i> - specifies counters on this RDMA port to show.</p>
<p><i>FILTER_NAME</i> - specifies a filter to show only the results matching it.</p>
 <h3>rdma statistic &lt;object&gt; set - configure counter statistic auto-mode for a specific device/port</h3>
<p>In auto mode all objects belong to one category are bound automatically to a single counter set. The &quot;off&quot; is global for all auto modes together. Not applicable for MR's.</p>
 <h3>rdma statistic &lt;object&gt; bind - manually bind an object (e.g., a qp) with a counter</h3>
<p>When bound the statistics of this object are available in this counter. Not applicable for MR's.</p>
 <h3>rdma statistic &lt;object&gt; unbind - manually unbind an object (e.g., a qp) from the counter previously bound</h3>
<p>When unbound the statistics of this object are no longer available in this counter; And if object id is not specified then all objects on this counter will be unbound. Not applicable for MR's.</p>
<p><i>COUNTER-ID</i> - specifies the id of the counter to be bound. If this argument is omitted then a new counter will be allocated.</p>
 <h3>rdma statistic mode - Display the enabled optional counters for each link.</h3> <h3>rdma statistic mode supported - Display the supported optional counters for each link.</h3> <h3>rdma statistic set - Enable a set of optional counters for a specific device/port.</h3>
<p><i>OPTIONAL-COUNTERS</i> - specifies the name of the optional counters to enable. Optional counters that are not specified will be disabled. Note that optional counters are driver-specific.</p>
 <h3>rdma statistic unset - Disable all optional counters for a specific device/port.</h3> <h2>EXAMPLES</h2>
<p>rdma statistic show</p>
<p>Shows the state of the default counter of all RDMA devices on the system.</p>
<p>rdma statistic show link mlx5_2/1</p>
<p>Shows the state of the default counter of specified RDMA port.</p>
<p>rdma statistic qp show</p>
<p>Shows the state of all qp counters of all RDMA devices on the system.</p>
<p>rdma statistic qp show link mlx5_2/1</p>
<p>Shows the state of all qp counters of specified RDMA port.</p>
<p>rdma statistic qp show link mlx5_2 pid 30489</p>
<p>Shows the state of all qp counters of specified RDMA port and belonging to pid 30489.</p>
<p>rdma statistic qp show link mlx5_2 qp-type UD</p>
<p>Shows the state of all qp counters of specified RDMA port and with QP type UD.</p>
<p>rdma statistic qp mode</p>
<p>List current counter mode on all devices.</p>
<p>rdma statistic qp mode link mlx5_2/1</p>
<p>List current counter mode of device mlx5_2 port 1.</p>
<p>rdma statistic qp set link mlx5_2/1 auto type on</p>
<p>On device mlx5_2 port 1, for each new user QP bind it with a counter automatically. Per counter for QPs with same qp type.</p>
<p>rdma statistic qp set link mlx5_2/1 auto type on optional-counters on</p>
<p>On device mlx5_2 port 1, for each new user QP bind it with a counter automatically. Per counter for QPs with same qp type. Whilst also binding the currently enabled optional-counters.</p>
<p>rdma statistic qp set link mlx5_2/1 auto pid on</p>
<p>On device mlx5_2 port 1, for each new user QP bind it with a counter automatically. Per counter for QPs with same pid.</p>
<p>rdma statistic qp set link mlx5_2/1 auto pid,type on</p>
<p>On device mlx5_2 port 1, for each new user QP bind it with a counter automatically. Per counter for QPs with same pid and same type.</p>
<p>rdma statistic qp set link mlx5_2/1 auto off</p>
<p>Turn-off auto mode on device mlx5_2 port 1. The allocated counters can be manually accessed.</p>
<p>rdma statistic qp bind link mlx5_2/1 lqpn 178</p>
<p>On device mlx5_2 port 1, allocate a counter and bind the specified qp on it.</p>
<p>rdma statistic qp unbind link mlx5_2/1 cntn 4 lqpn 178</p>
<p>On device mlx5_2 port 1, bind the specified qp on the specified counter.</p>
<p>rdma statistic qp unbind link mlx5_2/1 cntn 4</p>
<p>On device mlx5_2 port 1, unbind all QPs on the specified counter. After that this counter will be released automatically by the kernel.</p>
<p>rdma statistic show mr</p>
<p>List all currently allocated MR's and their counters.</p>
<p>rdma statistic show mr mrn 6</p>
<p>Dump a specific MR statistics with mrn 6. Dumps nothing if it does not exist.</p>
<p>rdma statistic mode link mlx5_2/1</p>
<p>Display the optional counters that were enabled on mlx5_2/1.</p>
<p>rdma statistic mode supported link mlx5_2/1</p>
<p>Display the optional counters that mlx5_2/1 supports.</p>
<p>rdma statistic set link mlx5_2/1 optional-counters cc_rx_ce_pkts,cc_rx_cnp_pkts</p>
<p>Enable the cc_rx_ce_pkts,cc_rx_cnp_pkts counters on device mlx5_2 port 1.</p>
<p>rdma statistic unset link mlx5_2/1 optional-counters</p>
<p>Disable all the optional counters on device mlx5_2 port 1.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rdma/">rdma</a></b>(8), <b><a href="/docs/linux/man/8-rdma-dev/">rdma-dev</a></b>(8), <b><a href="/docs/linux/man/8-rdma-link/">rdma-link</a></b>(8), <b><a href="/docs/linux/man/8-rdma-resource/">rdma-resource</a></b>(8),</p>
 <h2>AUTHORS</h2>
<p>Mark Zhang &lt;markz@mellanox.com&gt; <br/> Erez Alfasi &lt;ereza@mellanox.com&gt; <br/> Neta Ostrovsky &lt;netao@nvidia.com&gt;</p>
