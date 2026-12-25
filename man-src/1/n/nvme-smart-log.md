---

title: "nvme-smart-log(1)"
name: "nvme-smart-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-smart-log/"
description: "nvme-smart-log – Send NVMe SMART log page request, returns result and log"
---

<p>nvme-smart-log – Send NVMe SMART log page request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme smart-log &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe SMART log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned smart log structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Retrieve the SMART log for the given nsid. This is optional and its success may depend on the device’s capabilities to provide this log on a per-namespace basis (see the NVMe Identify Controller for this capability). The default nsid to use is 0xffffffff for the device global SMART log.</p>
<p>-b, --raw-binary</p>
<p>Print the raw SMART log buffer to stdout.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Print the SMART log page in a human readable format:</p> <pre># nvme smart-log /dev/nvme0</pre> 
<p>•Print the raw SMART log to a file:</p> <pre># nvme smart-log /dev/nvme0 --raw-binary &gt; smart_log.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
