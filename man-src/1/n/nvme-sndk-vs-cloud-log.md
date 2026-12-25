---
title: "nvme-sndk-vs-cloud-log(1)"
name: "nvme-sndk-vs-cloud-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-vs-cloud-log/"
description: "nvme-sndk-vs-cloud-log – Send NVMe sndk vs-cloud-log Vendor Unique Command, return result"
---

<p>nvme-sndk-vs-cloud-log – Send NVMe sndk vs-cloud-log Vendor Unique Command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk vs-cloud-log &lt;device&gt; [--output-format=&lt;normal|json&gt; -o &lt;normal|json&gt;]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send a Vendor Unique sndk vs-cloud-log command and provide the smart/health log.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, or <i>json</i>. Only one output format can be used at a time. Default is normal.</p>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Sets the command’s nsid value to the given nsid. Defaults to 0xffffffff if not given. This option may not affect anything depending on the log page, which may or may not be specific to a namespace.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue sndk vs-cloud-log Vendor Unique Command :</p> <pre># nvme sndk vs-cloud-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
