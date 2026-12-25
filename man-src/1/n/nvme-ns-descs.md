---
title: "nvme-ns-descs(1)"
name: "nvme-ns-descs"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ns-descs/"
description: "nvme-ns-descs – Send NVMe Identify for a list of Namespace Identification Descriptor structure, return result and structure"
---

<p>nvme-ns-descs – Send NVMe Identify for a list of Namespace Identification Descriptor structure, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ns-descs &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends an identify for a list of namespace identification descriptor structures command and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1). If the character device is given, the '--namespace-id' option is mandatory, otherwise it will use the ns-id of the namespace for the block device you opened. For block devices, the ns-id used can be overridden with the same option.</p>
<p>On success, the structure may be returned in one of several ways depending on the option flags; the structure may be parsed by the program or the raw buffer may be printed to stdout.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Retrieve the identify namespace identification descriptor structure for the given nsid. This is required for the character devices, or overrides the block nsid if given.</p>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to stdout. Structure is not parsed by program.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•If using the character device or overriding namespace #2:</p> <pre># nvme ns-descs /dev/nvme0 -n 1
# nvme ns-descs /dev/nvme0n1 -n 2
# nvme ns-descs /dev/nvme0 --namespace-id=1</pre> 
<p>•Have the program return the raw structure in binary:</p> <pre># nvme ns-descs /dev/nvme0n1 --raw-binary &gt; ns_descs.raw
# nvme ns-descs /dev/nvme0n1 -b &gt; ns_descs.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
