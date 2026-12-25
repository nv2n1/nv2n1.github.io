---
title: "nvme-get-lba-status(1)"
name: "nvme-get-lba-status"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-get-lba-status/"
description: "nvme-get-lba-status – Get LBA Status from NVMe device"
---

<p>nvme-get-lba-status – Get LBA Status from NVMe device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme get-lba-status &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--start-lba=&lt;slba&gt; | -s &lt;slba&gt;]
                        [--max-dw=&lt;max-dw&gt; | -m &lt;max-dw&gt;]
                        [--action=&lt;action-type&gt; | -a &lt;action-type&gt;]
                        [--range-len=&lt;range-len&gt; | -l &lt;range-len&gt;]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send an nvme Get LBA Status admin command and provides the results.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned get lba data structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Send the Get LBA Status command for the specified nsid. This can be used to override the default value for either character device (unspecified) or the block device (result from NVME_IOCTL_ID).</p>
<p>-s &lt;slba&gt;, --start-lba=&lt;slba&gt;</p>
<p>Starting LBA(SLBA) in 64-bit address of the first logical block addressed</p>
<p>-m &lt;max-dw&gt;, --max-dw=&lt;max-dw&gt;</p>
<p>Maximum Number of Dwords(MNDW) specifies maximum number of dwords to return</p>
<p>-a &lt;action-type&gt;, --action=&lt;action-type&gt;</p>
<p>Action Type(ATYPE) specifies the mechanism it uses in determining the LBA Status Descriptors.</p>
<p>-l &lt;range-len&gt;, --range-len=&lt;range-len&gt;</p>
<p>Range Length(RL) specifies the length of the range of contiguous LBAs beginning at SLBA</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Get the LBA Status of the device using all defaults:</p> <pre># nvme get-lba-status /dev/nvme0n1</pre> 
<p>•Get LBA Status of the namespace 1 from SLBA 10 for the max Dwords of 0x1000</p> <pre># nvme get-lba-status /dev/nvme0 --namespace-id=1 --start-lba=10 --max-dw=0x1000</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
