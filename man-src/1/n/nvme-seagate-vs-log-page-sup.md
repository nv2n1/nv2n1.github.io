---
title: "nvme-seagate-vs-log-page-sup(1)"
name: "nvme-seagate-vs-log-page-sup"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-seagate-vs-log-page-sup/"
description: "nvme-seagate-vs-log-page-sup – Retrieve Seagate vendor specific Supported Log-pages Information"
---

<p>nvme-seagate-vs-log-page-sup – Retrieve Seagate vendor specific Supported Log-pages Information</p> <h2>SYNOPSIS</h2>
<pre><code>nvme seagate vs-log-page-sup &lt;device&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command will only work on Seagate devices supporting this feature. Not all commands work across all product families.</p>
<p>The <i>&lt;device&gt;</i> may be either an NVMe character device (ex: /dev/nvme0) or an NVMe block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Output in binary format</p> <h2>EXAMPLES</h2>
<p>Get the vendor specific log page information for a particular device.</p>
 <pre># nvme seagate vs-log-page-sup /dev/nvme0
Output:
Seagate Supported Log-pages count :8
LogPage-Id      LogPage-Name
0x1              ERROR_INFORMATION
0x2              SMART_INFORMATION
0x3              FW_SLOT_INFORMATION
0x5              COMMANDS_SUPPORTED_AND_EFFECTS
0xC8             VS_RECENT_DRIVE_HISTORY
0xC4             VS_EXTENDED_SMART_INFO
0xC5             VS_LIST_SUPPORTED_LOG_PAGE
0xCB             VS_PCIE_ERROR_LOG_PAGE</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
