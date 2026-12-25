---
title: "nvme-netapp-ontapdevices(1)"
name: "nvme-netapp-ontapdevices"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-netapp-ontapdevices/"
description: "nvme-netapp-ontapdevices – Display information about ONTAP devices"
---

<p>nvme-netapp-ontapdevices – Display information about ONTAP devices</p> <h2>SYNOPSIS</h2>
<pre><code>nvme netapp ontapdevices [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Display information about ONTAP devices on the host. The ONTAP devices are identified using the Identify Controller data.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i> (default), <i>column</i>, or <i>json</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Display additional information of ONTAP devices on the host.</p> <h2>EXAMPLES</h2>
<p>•Display information, in a column-based format, for ONTAP devices.</p> <pre># nvme netapp ontapdevices -o column</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
