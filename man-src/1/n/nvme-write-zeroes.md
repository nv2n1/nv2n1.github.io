---

title: "nvme-write-zeroes(1)"
name: "nvme-write-zeroes"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-write-zeroes/"
description: "nvme-write-zeroes – Send an NVMe write zeroes command, return results"
---

<p>nvme-write-zeroes – Send an NVMe write zeroes command, return results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme-write-zeroes &lt;device&gt; [--start-block=&lt;slba&gt; | -s &lt;slba&gt;]
                        [--block-count=&lt;nlb&gt; | -c &lt;nlb&gt;]
                        [--ref-tag=&lt;reftag&gt; | -r &lt;reftag&gt;]
                        [--prinfo=&lt;prinfo&gt; | -p &lt;prinfo&gt;]
                        [--app-tag-mask=&lt;appmask&gt; | -m &lt;appmask&gt;]
                        [--app-tag=&lt;apptag&gt; | -a &lt;apptag&gt;] [--deac | -d]
                        [--limited-retry | -l] [--force-unit-access | -f]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--storage-tag&lt;storage-tag&gt; | -S &lt;storage-tag&gt;]
                        [--storage-tag-check&lt;storage-tag-check&gt; | -C &lt;storage-tag-check&gt;]
                        [--dir-type=&lt;dtype&gt; | -T &lt;dtype&gt;]
                        [--dir-spec=&lt;dspec&gt; | -D &lt;dspec&gt;] [--namespace-zeroes | -Z]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Write Zeroes command is used to set a range of logical blocks to 0.</p> <h2>OPTIONS</h2>
<p>-s &lt;slba&gt;, --start-block=&lt;slba&gt;</p>
<p>Start block.</p>
<p>-c &lt;nlb&gt;, --block-count=&lt;nlb&gt;</p>
<p>Number of logical blocks to write zeroes.</p>
<p>-p &lt;prinfo&gt;, --prinfo=&lt;prinfo&gt;</p>
<p>Protection Information field definition.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Bit</td> <td style="vertical-align: top;">Description</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">PRACT: Protection Information Action. When set to 1, PI is stripped/inserted on read/write when the block format’s metadata size is 8. When set to 0, metadata is passes.</td> </tr> <tr> <td style="vertical-align: top;">2:0</td> <td style="vertical-align: top;">PRCHK: Protection Information Check:</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Set to 1 enables checking the guard tag</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Set to 1 enables checking the application tag</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Set to 1 enables checking the reference tag</td> </tr>
</table>
 <p>-r &lt;reftag&gt;, --ref-tag=&lt;reftag&gt;</p>
<p>Optional reftag when used with protection information.</p>
<p>-m &lt;appmask&gt;, --app-tag-mask=&lt;appmask&gt;</p>
<p>Optional application tag mask when used with protection information.</p>
<p>-a &lt;apptag&gt;, --app-tag=&lt;apptag&gt;</p>
<p>Optional application tag when used with protection information.</p>
<p>-l, --limited-retry</p>
<p>Sets the limited retry flag.</p>
<p>-d, --deac</p>
<p>Sets the DEAC bit, requesting controller deallocate the logical blocks.</p>
<p>-f, --force-unit-access</p>
<p>Set the force-unit access flag.</p>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Namespace ID use in the command.</p>
<p>-S &lt;storage-tag&gt;, --storage-tag=&lt;storage-tag&gt;</p>
<p>Variable Sized Logical Block Storage Tag(LBST).</p>
<p>-C &lt;storage-tag-check&gt;, --storage-tag-check=&lt;storage-tag-check&gt;</p>
<p>This bit specifies the Storage Tag field shall be checked as part of end-to-end data protection processing.</p>
<p>-T &lt;dtype&gt;, --dir-type=&lt;dtype&gt;</p>
<p>Directive type</p>
<p>-D &lt;dspec&gt;, --dir-spec=&lt;dspec&gt;</p>
<p>Directive specific</p>
<p>-Z, --namespace-zeroes</p>
<p>If set, then the controller clear all logical blocks to zero in the entire namespace.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
