---
title: "nvme-zns-id-ns(1)"
name: "nvme-zns-id-ns"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-zns-id-ns/"
description: "nvme-zns-id-ns – Send NVMe Zoned Command Set Identify namespace, return result and structure"
---

<p>nvme-zns-id-ns – Send NVMe Zoned Command Set Identify namespace, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme zns id-ns &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the zoned command set’s identify namespace command and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the data structure returned by the device will be decoded and displayed in one of several ways.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Use the provided namespace id for the command. If not provided, the namespace id of the block device will be used. If the command is issued to a non-block device, the parameter is required.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Has the program interpret the returned buffer and display the known fields in a human readable format:</p> <pre># nvme zns id-ns /dev/nvme0 -n 1</pre> 
<p>•Show the output in json format with extra details</p> <pre># nvme zns id-ns /dev/nvme0 -o json -v</pre> <h2>NVME</h2>
<p>Part of nvme-cli</p>
