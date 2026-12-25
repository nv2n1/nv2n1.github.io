---
title: "nvme-netapp-smdevices(1)"
name: "nvme-netapp-smdevices"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-netapp-smdevices/"
description: "nvme-netapp-smdevices – Display information for each NVMe path to an E-Series volume"
---

<p>nvme-netapp-smdevices – Display information for each NVMe path to an E-Series volume</p> <h2>SYNOPSIS</h2>
<pre><code>nvme netapp smdevices [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Display vendor-specific information for each NVMe path to an E-Series namespace currently connected to the host. The E-Series paths are identified from the NVMe nodes in /dev by sending an Identify Controller.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i> (default), <i>column</i>, or <i>json</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Display additional information of E-Series devices on the host.</p> <h2>EXAMPLES</h2>
<p>•Display information, in a column-based format, for each path to an E-Series namespace.</p> <pre># nvme netapp smdevices -o column</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
