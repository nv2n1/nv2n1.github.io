---
title: "iser(4)"
name: "iser"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iser/"
description: "iser – iSCSI Extensions for RDMA (iSER) driver"
---

<p><code>iser</code> – iSCSI Extensions for RDMA (iSER) driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in the kernel configuration file:</p><p>device iser</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>iser_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>iser</code> (iSCSI Extensions for RDMA) initiator driver extends the iSCSI protocol to RDMA. It permits data to be transferred directly into and out of SCSI buffers without intermediate data copies. iSER uses the RDMA protocol suite to supply higher bandwidth for block storage transfers (zero copy behavior). To that fact, it eliminates the TCP/IP processing overhead while preserving the compatibility with iSCSI protocol. The initiator is the iSCSI/iSER client, which connects to an iSCSI/iSER target, providing local access to a remote block device. The userland component is provided by <a href="/docs/linux/man/8-iscsid/">iscsid</a>(8) and both the kernel and userland are configured using iscsictl(8).</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>kern.iser.debug</var></dt> 
<dd>Verbosity level for log messages from the <code>iser</code> driver. Set to 0 to disable logging or 1 to warn about potential problems. Larger values enable info and debugging output. Defaults to 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>iscsi(4), iscsi.conf(5), iscsictl(8), <a href="/docs/linux/man/8-iscsid/">iscsid</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>iser</code> subsystem first appeared in FreeBSD 11.0.</p> <h2>AUTHORS</h2>
<p>The <code>iser</code> subsystem was developed by Max Gurtovoy &lt;<a href="mailto:maxg@mellanox.com">maxg@mellanox.com</a>&gt; and <br/> Sagi Grimberg &lt;<a href="mailto:sagig@mellanox.com">sagig@mellanox.com</a>&gt; under sponsorship from Mellanox Technologies.</p>
