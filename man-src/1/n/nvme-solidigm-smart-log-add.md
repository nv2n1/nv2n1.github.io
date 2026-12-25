---
title: "nvme-solidigm-smart-log-add(1)"
name: "nvme-solidigm-smart-log-add"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-smart-log-add/"
description: "nvme-solidigm-smart-log-add – Retrieve Solidigm SMART Log"
---

<p>nvme-solidigm-smart-log-add – Retrieve Solidigm SMART Log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm smart-log-add &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                                       [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the Solidigm vendor-specific SMART log for the given NVMe device and optionally the specified namespace, then displays the log.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Retrieve the log for the given nsid. If not specified, the log will be retrieved for all namespaces.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Retrieve the Solidigm SMART log for all namespaces:</p> <pre># nvme solidigm smart-log-add /dev/nvme0</pre> 
<p>•Retrieve the Solidigm SMART log for namespace 1:</p> <pre># nvme solidigm smart-log-add /dev/nvme0 -n 1</pre> 
<p>•Retrieve the Solidigm SMART log in JSON format:</p> <pre># nvme solidigm smart-log-add /dev/nvme0 -o json</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
