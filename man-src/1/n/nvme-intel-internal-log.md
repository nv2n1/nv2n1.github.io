---
title: "nvme-intel-internal-log(1)"
name: "nvme-intel-internal-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-intel-internal-log/"
description: "nvme-intel-internal-log – Retrieve Intel device's internal log and save to file."
---

<p>nvme-intel-internal-log – Retrieve Intel device's internal log and save to file.</p> <h2>SYNOPSIS</h2>
<pre><code>'nvme intel internal-log ' &lt;device&gt; [--log=&lt;NUM&gt;, -l &lt;NUM&gt;]
                [--region=&lt;NUM&gt;, r &lt;NUM&gt;]
                [--nlognum=&lt;NUM&gt;, m &lt;NUM&gt;]
                [--namespace-id=&lt;NUM&gt;, -n &lt;NUM&gt;]
                [--output-file=&lt;FILE&gt;, -o &lt;FILE&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the Intel vendor unique device log request and saves the result to a file.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1). If using the character device, the namespace id parameter is mandatory.</p>
<p>This will only work on Intel devices supporting this feature which includes (but not limited to) all the Intel DC P3xxx family of controllers. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>-l &lt;NUM&gt;, --log=&lt;NUM&gt;</p>
<p>Log type: 0, 1, or 2 for nlog, event log, and assert log, respectively.</p>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Namespace to use.</p>
<p>-o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>Output file; defaults to device name provided</p>
<p>-r &lt;NUM&gt;, --region=&lt;NUM&gt;</p>
<p>Select which core region to retrieve the log from. -1 for all available, if supported by the device.</p>
<p>-m &lt;NUM&gt;, --nlognum=&lt;NUM&gt;</p>
<p>When used with <i>nlog</i>, this specifies which nlog to read. -1 for all, if supported by the device.</p> <h2>EXAMPLES</h2>
<p>•Gets the nlog from the device and saves to default file:</p> <pre># nvme intel internal-log /dev/nvme0 --namespace-id=1 --log=0</pre> 
<p>•Gets the event log from the device and saves to defined file:</p> <pre># nvme intel internal-log /dev/nvme0 --namespace-id=1 --log=1 --output-file=MyAwesomeEventLog</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
