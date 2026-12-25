---
title: "nvme-zns-changed-zone-list(1)"
name: "nvme-zns-changed-zone-list"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-zns-changed-zone-list/"
description: "nvme-zns-changed-zone-list – Retrieve Changed Zone log for the given device"
---

<p>nvme-zns-changed-zone-list – Retrieve Changed Zone log for the given device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme zns changed-zone-list &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]
                        [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;] [--rae | -r]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, requests the namespace’s changed zoned list log and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned list may be decoded and displayed in one of several ways.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-r, --rae</p>
<p>Retain an Asynchronous Event.</p> <h2>EXAMPLES</h2>
<p>•Get the changed zone list log for namespace 1</p> <pre># nvme zns changed-zone-list /dev/nvme0 -n 1</pre> 
<p>•Show the output in json format</p> <pre># nvme zns changed-zone-list /dev/nvme0 -o json -n 1</pre> <h2>NVME</h2>
<p>Part of nvme-cli</p>
