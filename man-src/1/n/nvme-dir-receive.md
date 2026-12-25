---
title: "nvme-dir-receive(1)"
name: "nvme-dir-receive"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-dir-receive/"
description: "nvme-dir-receive – Send a directive receive command, returns applicable results"
---

<p>nvme-dir-receive – Send a directive receive command, returns applicable results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme dir-receive &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--data-len=&lt;data-len&gt; | -l &lt;data-len&gt;]
                        [--dir-type=&lt;dtype&gt; | -D &lt;dtype&gt;]
                        [--dir-spec=&lt;dspec&gt; | -S &lt;dspec&gt;]
                        [--dir-oper=&lt;doper&gt; | -O &lt;doper&gt;]
                        [--req-resource=&lt;nsr&gt; | -r &lt;nsr&gt;]
                        [--human-readable | -H] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Submits an NVMe Directive Receive admin command and returns the applicable results. This may be the combination of directive type, and operation, as well as number of requested resource if specific operation needs it.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned directive’s parameter structure (if applicable) is returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format if it is a known structure, displayed in hex, or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Retrieve the feature for the given nsid. This is optional and most features do not use this value.</p>
<p>-D &lt;dtype&gt;, --dir-type=&lt;dtype&gt;</p>
<p>Directive type</p>
<p>-S &lt;dspec&gt;, --dir-spec=&lt;dspec&gt;</p>
<p>Directive specific</p>
<p>-O &lt;doper&gt;, --dir-oper=&lt;doper&gt;</p>
<p>Directive operation</p>
<p>-r &lt;nsr&gt;, --req-resource=&lt;nsr&gt;</p>
<p>Directive requested resource count</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Select</td> <td style="vertical-align: top;">Description</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Current</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Default</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Saved</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">Supported capabilities</td> </tr> <tr> <td style="vertical-align: top;">4–7</td> <td style="vertical-align: top;">Reserved</td> </tr>
</table>
 <p>-l &lt;data-len&gt;, --data-len=&lt;data-len&gt;</p>
<p>The data length for the buffer returned for this feature. Most known features do not use this value. The exception is LBA Range Type</p>
<p>-b, --raw-binary</p>
<p>Print the raw receive buffer to stdout if the command returns a structure.</p>
<p>-H, --human-readable</p>
<p>Print the decoded receive buffer to stdout if the command returns a structure.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•Identify directive type supported :</p> <pre># nvme dir-receive /dev/nvme0 --dir-type 0 --dir-oper 1 --human-readable</pre> 
<p>•Get stream directive parameters :</p> <pre># nvme dir-receive /dev/nvme0 --dir-type 1 --dir-oper 1 --human-readable</pre> 
<p>•Allocate 3 streams for namespace 1</p> <pre># nvme dir-receive /dev/nvme0n1 --dir-type 1 --dir-oper 3 --req-resource 3 --human-readable</pre> 
<p>•Get streams directive status :</p> <pre># nvme dir-receive /dev/nvme0 --dir-type 1 --dir-oper 2 --human-readable</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
