---
title: "ibsrpdm(8)"
name: "ibsrpdm"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibsrpdm/"
description: "ibsrpdm – Discover SRP targets on an InfiniBand Fabric"
---

<p>ibsrpdm – Discover SRP targets on an InfiniBand Fabric</p>
 <h2>SYNOPSIS</h2>
<pre><code>ibsrpdm [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>List InfiniBand SCSI RDMA Protocol (SRP) targets on an IB fabric.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Generate output suitable for piping directly to a /sys/class/infiniband_srp/srp-&lt;device&gt;-&lt;port&gt;/add_target file</dd> 
<dt><b>-d</b> <i>DEVICE</i></dt> 
<dd>Use device file <i>DEVICE</i> (default /dev/infiniband/umad0)</dd> 
<dt><b>-k</b> <i>P_KEY</i></dt> 
<dd>Use InfiniBand partition key <i>P_KEY</i> (default 0xffff)</dd> 
<dt><b>-v</b></dt> 
<dd>Print more verbose output  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-srp_daemon/">srp_daemon</a></b>(1)</p>
 <h2>AUTHORS</h2>
<dl> 
<dt>Roland Dreier</dt> 
<dd>&lt;<i>roland@kernel.org</i>&gt;  </dd>
</dl>
