---
title: "nvme-dapustor-smart-log-add(1)"
name: "nvme-dapustor-smart-log-add"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-dapustor-smart-log-add/"
description: "nvme-dapustor-smart-log-add – Send NVMe DapuStor Additional SMART log page request, returns result and log"
---

<p>nvme-dapustor-smart-log-add – Send NVMe DapuStor Additional SMART log page request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme dapustor smart-log-add &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--raw-binary | -b] [--json | -j]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe DapuStor Additional SMART log page from the device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned smart log structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Retrieve the Additional SMART log for the given nsid. This is optional and its success may depend on the device’s capabilities to provide this log on a per-namespace basis (see the NVMe Identify Controller for this capability). The default nsid to use is 0xffffffff for the device global SMART log.</p>
<p>-b, --raw-binary</p>
<p>Print the raw DapuStor Additional SMART log buffer to stdout.</p>
<p>-j, --json</p>
<p>Dump output in json format.</p> <h2>EXAMPLES</h2>
<p>•Print the DapuStor Additional SMART log page in a human readable format:</p> <pre># nvme dapustor smart-log-add /dev/nvme0</pre> 
<p>•Print the raw DapuStor Additional SMART log to a file:</p> <pre># nvme dapustor smart-log-add /dev/nvme0 --raw-binary &gt; smart_log.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
