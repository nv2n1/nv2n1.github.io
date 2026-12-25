---
title: "nvme-verify(1)"
name: "nvme-verify"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-verify/"
description: "nvme-verify – Send an NVMe Verify command, return results"
---

<p>nvme-verify – Send an NVMe Verify command, return results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme-verify &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--start-block=&lt;slba&gt; | -s &lt;slba&gt;]
                        [--block-count=&lt;nlb&gt; | -c &lt;nlb&gt;] [--limited-retry | -l]
                        [--force-unit-access | -f]
                        [--prinfo=&lt;prinfo&gt; | -p &lt;prinfo&gt;]
                        [--ref-tag=&lt;reftag&gt; | -r &lt;reftag&gt;]
                        [--app-tag-mask=&lt;appmask&gt; | -m &lt;appmask&gt;]
                        [--app-tag=&lt;apptag&gt; | -a &lt;apptag&gt;]
                        [--storage-tag&lt;storage-tag&gt; | -S &lt;storage-tag&gt;]
                        [--storage-tag-check | -C]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Verify command verifies the integrity of the stored information by reading data and metadata.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Namespace ID use in the command.</p>
<p>-s &lt;slba&gt;, --start-block=&lt;slba&gt;</p>
<p>Start block address.</p>
<p>-c &lt;nlb&gt;, --block-count=&lt;nlb&gt;</p>
<p>Number of logical blocks to Verify.</p>
<p>-l, --limited-retry</p>
<p>Sets the limited retry flag.</p>
<p>-f, --force-unit-access</p>
<p>Set the force-unit access flag.</p>
<p>-p &lt;prinfo&gt;, --prinfo=&lt;prinfo&gt;</p>
<p>Protection Information field definition.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Bit</td> <td style="vertical-align: top;">Description</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">PRACT: Protection Information Action. When set to 1, PI is stripped/inserted on read/write when the block format’s metadata size is 8. When set to 0, metadata is passes.</td> </tr> <tr> <td style="vertical-align: top;">2:0</td> <td style="vertical-align: top;">PRCHK: Protection Information Check:</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Set to 1 enables checking the guard tag</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Set to 1 enables checking the application tag</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Set to 1 enables checking the reference tag</td> </tr>
</table>
 <p>-r &lt;reftag&gt;, --ref-tag=&lt;reftag&gt;</p>
<p>Optional reftag when used with protection information.</p>
<p>-m &lt;appmask&gt;, --app-tag-mask=&lt;appmask&gt;</p>
<p>Optional application tag mask when used with protection information.</p>
<p>-a &lt;apptag&gt;, --app-tag=&lt;apptag&gt;</p>
<p>Optional application tag when used with protection information.</p>
<p>-S &lt;storage-tag&gt;, --storage-tag=&lt;storage-tag&gt;</p>
<p>Variable Sized Expected Logical Block Storage Tag(ELBST).</p>
<p>-C, --storage-tag-check</p>
<p>This flag enables Storage Tag field checking as part of Verify operation.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
