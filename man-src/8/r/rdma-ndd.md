---
title: "rdma-ndd(8)"
name: "rdma-ndd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rdma-ndd/"
description: "RDMA-NDD – RDMA device Node Description update daemon"
---

<p>RDMA-NDD – RDMA device Node Description update daemon</p> <h2>SYNOPSIS</h2>
<pre><code>rdma-ndd &lt;options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>rdma-ndd is a system daemon which watches for rdma device changes and/or hostname changes and updates the Node Description of the rdma devices based on those changes.</p> <h2>DETAILS</h2>
<p>Full operation of this daemon requires kernels which support polling of the procfs hostname file as well as libudev.</p>
<p>If your system does not support either of these features, the daemon will set the Node Descriptions at start up and then sleep forever.</p> <h3>Node Description configuration</h3>
<p>The daemon uses the environment variable RDMA_NDD_ND_FORMAT to set the node description. The following wild cards can be specified for more dynamic control.</p>
<p>%h -- replace with the current hostname (not including domain)</p>
<p>%d -- replace with the device name (for example mlx4_0, qib0, etc.)</p>
<p>If not specified the default is &quot;%h %d&quot;.</p>
<p>NOTE: At startup, and on new device detection, the Node Description is always written to ensure the SM and rdma-ndd are in sync. Subsequent events will only write the Node Description on a device if it has changed.</p> <h3>Using systemd</h3>
<p>Setting the environment variable for the daemon is normally be done via a systemd drop in unit. For example the following could be added to a file named /etc/systemd/system/rdma-ndd.service.d/nd-format.conf to use only the hostname as your node description.</p>
<p>[Service] Environment=&quot;RDMA_NDD_ND_FORMAT=%%h&quot;</p>
<p>NOTE: Systemd requires an extra '%'.</p> <h2>OPTIONS</h2>
<p><b>-f, --foreground</b> Run in the foreground instead of as a daemon</p>
<p><b>-d, --debug</b> Log additional debugging information to syslog</p>
<p><b>--systemd</b> Enable systemd integration.</p> <h2>AUTHOR</h2> <dl> 
<dt><b>Ira Weiny</b></dt> 
<dd>&lt; <i>ira.weiny@intel.com</i> &gt;</dd>
</dl>
