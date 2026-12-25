---
title: "nvme-solidigm-vs-smart-add-log(1)"
name: "nvme-solidigm-vs-smart-add-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-vs-smart-add-log/"
description: "nvme-solidigm-vs-smart-add-log – Get SMART / health extended log"
---

<p>nvme-solidigm-vs-smart-add-log – Get SMART / health extended log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm vs-smart-add-log &lt;device&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command retrieves the SMART / health extended log for Solidigm NVMe devices. It redirects to the OCP plug-in for compatibility.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i> or <i>json</i>. Only one output format can be used at a time. Default is normal.</p> <h2>EXAMPLES</h2>
<p>•Print the SMART / health extended log in normal format:</p> <pre># nvme solidigm vs-smart-add-log /dev/nvme0</pre> 
<p>•Print the SMART / health extended log in JSON format:</p> <pre># nvme solidigm vs-smart-add-log /dev/nvme0 -o json</pre> <h2>NVME</h2>
<p>Part of the nvme-cli suite</p>
