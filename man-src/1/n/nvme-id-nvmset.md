---
title: "nvme-id-nvmset(1)"
name: "nvme-id-nvmset"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-id-nvmset/"
description: "nvme-id-nvmset – Send NVMe Identify NVM Set List, return result and structure"
---

<p>nvme-id-nvmset – Send NVMe Identify NVM Set List, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme id-nvmset &lt;device&gt; [--nvmset_id=&lt;id&gt; | -i &lt;id&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends an identify NVM set list command and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the structure may be returned in one of several ways depending on the option flags; the structure may be parsed by the program or the raw buffer may be printed to stdout.</p> <h2>OPTIONS</h2>
<p>-i &lt;id&gt;, --nvmset_id=&lt;id&gt;</p>
<p>This field specifies the identifier of the NVM Set. If given, NVM set identifier whose entry is to be in result data will be greater than or equal to this value.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Has the program interpret the returned buffer and display the known fields in a human readable format:</p> <pre># nvme id-nvmset /dev/nvme0</pre> 
<p>•Have the program return the raw structure in binary:</p> <pre># nvme id-nvmset /dev/nvme0 --output-format=binary &gt; id_nvmset.raw
# nvme id-nvmset /dev/nvme0 -o binary &gt; id_nvmset.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> 
<p>•Alternatively you may want to send the data to another program that can parse the raw buffer.</p> <pre># nvme id-nvmset /dev/nvme0 -o binary | nvme_parse_id_nvmset</pre> <p>The parse program in the above example can be a program that shows the structure in a way you like. The following program is such an example that will parse it and can accept the output through a pipe, '|', as shown in the above example, or you can 'cat' a saved output buffer to it.</p>  <pre>NVME</pre> <p>Part of the nvme-user suite</p>
