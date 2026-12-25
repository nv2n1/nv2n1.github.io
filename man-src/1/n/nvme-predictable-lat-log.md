---
title: "nvme-predictable-lat-log(1)"
name: "nvme-predictable-lat-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-predictable-lat-log/"
description: "nvme-predictable-lat-log – Send Predictable latency per NVM set log page request, returns result and log"
---

<p>nvme-predictable-lat-log – Send Predictable latency per NVM set log page request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme predictable-lat-log &lt;device&gt; [--nvmset-id=&lt;nvmset_id&gt; | -i &lt;nvmset_id&gt;]
                        [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Predictable latency per NVM set log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned Predictable latency per NVM set log structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-i &lt;nvmset_id&gt;, --nvmset-id=&lt;nvmset_id&gt;</p>
<p>Retrieve the Predictable latency per NVM set log for the given nvmset id. This argument is mandatory and its success may depend on the device’s statistics to provide this log For More details see NVM Express 1.4 Spec. Section 5.14.1.10. The default nvmset id to use is 1 for the device.</p>
<p>-b, --raw-binary</p>
<p>Print the raw Predictable latency per NVM set log buffer to stdout.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Print the Predictable latency per NVM set log page in a human readable format:</p> <pre># nvme predictable-lat-log /dev/nvme0</pre> 
<p>•Print the raw Predictable latency per NVM set log to a file:</p> <pre># nvme predictable-lat-log /dev/nvme0 --raw-binary &gt; nvmset_log.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
