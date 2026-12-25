---
title: "nvme-sndk-vs-device-waf(1)"
name: "nvme-sndk-vs-device-waf"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-vs-device-waf/"
description: "nvme-sndk-vs-device-waf – Calculates the device write amplification factor and prints both TLC and SLC results"
---

<p>nvme-sndk-vs-device-waf – Calculates the device write amplification factor and prints both TLC and SLC results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk vs-device-waf &lt;device&gt; [--output-format=&lt;normal|json&gt; -o &lt;normal|json&gt;]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, calculates the device TLC and SLC write amplification factor.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, or <i>json</i>. Only one output format can be used at a time. Default is normal.</p>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Sets the command’s nsid value to the given nsid. Defaults to 0xffffffff if not given. This option may not affect anything depending on the log page, which may or may not be specific to a namespace.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue sndk vs-device-waf plugin Command :</p> <pre># nvme sndk vs-device-waf /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
