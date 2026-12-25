---
title: "nvme-sed-discover(1)"
name: "nvme-sed-discover"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sed-discover/"
description: "nvme-sed-discover – Discover SED Opal Locking Features"
---

<p>nvme-sed-discover – Discover SED Opal Locking Features</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sed discover [--verbose | -v] [--udev | -u]  &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Query the NVMe device given to determine its SED Opal capabilities.</p> <h2>OPTIONS</h2>
<p>-v, --verbose</p>
<p>Print extended feature discovery information.</p>
<p>-u, --udev</p>
<p>Print locking information in form suitable for udev rules.</p> <h2>EXAMPLES</h2>
<p>nvme sed discover /dev/nvme5n1 Locking Features: Locking Supported : yes Locking Feature Enabled : yes Locked : no Media Encryption : yes MBR Enabled : no MBR Done : no</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>
