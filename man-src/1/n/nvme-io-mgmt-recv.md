---
title: "nvme-io-mgmt-recv(1)"
name: "nvme-io-mgmt-recv"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-io-mgmt-recv/"
description: "nvme-io-mgmt-recv – I/O Management Receive command"
---

<p>nvme-io-mgmt-recv – I/O Management Receive command</p> <h2>SYNOPSIS</h2>
<pre><code>nvme io-mgmt-recv &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                        [--mos=&lt;NUM&gt; | -s &lt;NUM&gt;] [--mo=&lt;NUM&gt; | -m &lt;NUM&gt;]
                        [--data=&lt;FILE&gt; | -d &lt;FILE&gt;]
                        [--data-len=&lt;NUM&gt; | -l &lt;NUM&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, issues the I/O Management Receive command with the requested management operation (mo) and management operation specific parameter (mos). This is the generic interface provided for forward compatibility as new operations are added that this program isn’t aware of at the time of its development. As such, this is a generic command that does not do any additional decoding for specific types of data received. This will only report the data as a hex dump, or binary.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Use the provided namespace id for the command. If not provided, the namespace id of the block device will be used. If the command is issued to a non-block device, the parameter is required.</p>
<p>-d &lt;FILE&gt;, --data=&lt;FILE&gt;</p>
<p>File to write received data into. If unspecified, received data will be hex dumped to the standard output stream.</p>
<p>-l &lt;NUM&gt;, --data-len=&lt;NUM&gt;</p>
<p>Received data buffer length</p>
<p>-m &lt;NUM&gt;, --mo &lt;NUM&gt;</p>
<p>Management Operation to perform.</p>
<p>-s &lt;NUM&gt;, --mos=&lt;NUM&gt;</p>
<p>Management Operation Specific parameter.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>
