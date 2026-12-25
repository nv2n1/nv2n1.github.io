---
title: "nvme-wdc-drive-essentials(1)"
name: "nvme-wdc-drive-essentials"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-wdc-drive-essentials/"
description: "nvme-wdc-drive-essentials – Retrieve WDC device's drive essentials bin files and save to a tar file."
---

<p>nvme-wdc-drive-essentials – Retrieve WDC device's drive essentials bin files and save to a tar file.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme wdc drive-essentials &lt;device&gt; [--dir-name=&lt;DIRECTORY&gt;, -d &lt;DIRECTORY&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, captures the drive essential bin files and saves them into a tar file. The tar file will be in the following format: DRIVE_ESSENTIALS_&lt;Serial Num&gt;_&lt;FW Revision&gt;_&lt;Date&gt;_&lt;Time&gt;.tar.gz e.g. DRIVE_ESSENTIALS_A00FD8CA_1048_20170713_091731.tar.gz</p>
<p>The &lt;device&gt; parameter is mandatory; NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on WDC devices supporting this feature. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>-d &lt;DIRECTORY&gt;, --dir-name=&lt;DIRECTORY&gt;</p>
<p>Output directory; defaults to current working directory.</p> <h2>EXAMPLES</h2>
<p>•Gets the drive essentials data files from the device and saves the tar file in current directory (e.g. DRIVE_ESSENTIALS_A00FD8CA_1048_20170713_091731.tar.gz):</p> <pre># nvme wdc drive-essentials /dev/nvme0</pre> 
<p>•Gets the drive essentials data files from the device and saves the tar file to specified directory (e.g. /tmp/DRIVE_ESSENTIALS_A00FD8CA_1048_20170713_091731):</p> <pre># nvme wdc drive-essentials /dev/nvme0 -d /tmp/</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
