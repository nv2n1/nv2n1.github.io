---
title: "nvd(4)"
name: "nvd"
section: "4"
letter: "n"
url: "/docs/linux/man/4-nvd/"
description: "nvd – NVM Express disk driver"
---

<p><code>nvd</code> – NVM Express disk driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into your kernel, place the following lines in your kernel configuration file:</p><p>device nvme device nvd</p><p>Or, to load the driver as a module at boot, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>nvme_load="YES"
nvd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>nvd</code> driver exposes NVM Express (NVMe) namespaces as disks to the kernel disk storage API. It depends on the nvme(4) driver for notification of existing NVMe namespaces and submission of NVM I/O commands.</p>
<p>Device nodes from the <code>nvd</code> driver will have the format /dev/nvdX and are GEOM(4) disks which can be partitioned by geom(8). Note that device nodes from the nvme(4) driver are not GEOM(4) disks and cannot be partitioned.</p> <h2>CONFIGURATION</h2>
<p>The <code>nvd</code> driver defines a system-wide maximum delete size for NVMe devices. The default is 1GB. To select a different value, set the following tunable in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>hw.nvd.delete_max=&lt;delete size in bytes&gt;</pre> <h2>SEE ALSO</h2>
<p>GEOM(4), nda(4), nvme(4), geom(8), nvmecontrol(8), disk(9)</p> <h2>HISTORY</h2>
<p>The <code>nvd</code> driver first appeared in FreeBSD 9.2.</p> <h2>AUTHORS</h2>
<p>The <code>nvd</code> driver was developed by Intel and originally written by Jim Harris &lt;<a href="mailto:jimharris@FreeBSD.org">jimharris@FreeBSD.org</a>&gt;, with contributions from Joe Golio at EMC.</p>
<p>This man page was written by Jim Harris &lt;<a href="mailto:jimharris@FreeBSD.org">jimharris@FreeBSD.org</a>&gt;.</p>
