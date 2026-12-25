---

title: "nvme-compare(1)"
name: "nvme-compare"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-compare/"
description: "nvme-compare – Send an NVMe Compare command, provide results"
---

<p>nvme-compare – Send an NVMe Compare command, provide results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme-compare &lt;device&gt; [--start-block=&lt;slba&gt; | -s &lt;slba&gt;]
                        [--block-count=&lt;nlb&gt; | -c &lt;nlb&gt;]
                        [--block-size=&lt;size&gt; | -b &lt;size&gt;]
                        [--data-size=&lt;size&gt; | -z &lt;size&gt;]
                        [--metadata-size=&lt;metasize&gt; | -y &lt;metasize&gt;]
                        [--ref-tag=&lt;reftag&gt; | -r &lt;reftag&gt;]
                        [--data=&lt;data-file&gt; | -d &lt;data-file&gt;]
                        [--metadata=&lt;meta&gt; | -M &lt;meta&gt;]
                        [--prinfo=&lt;prinfo&gt; | -p &lt;prinfo&gt;]
                        [--app-tag-mask=&lt;appmask&gt; | -m &lt;appmask&gt;]
                        [--app-tag=&lt;apptag&gt; | -a &lt;apptag&gt;]
                        [--limited-retry | -l]
                        [--force-unit-access | -f]
                        [--dir-type=&lt;type&gt; | -T &lt;type&gt;]
                        [--dir-spec=&lt;spec&gt; | -S &lt;spec&gt;]
                        [--dsm=&lt;dsm&gt; | -D &lt;dsm&gt;]
                        [--show-command | -V]
                        [--dry-run | -w]
                        [--latency | -t]
                        [--storage-tag&lt;storage-tag&gt; | -g &lt;storage-tag&gt;]
                        [--storage-tag-check | -C]
                        [--force]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Compare command reads the logical blocks specified by the command from the medium and compares the data read to a comparison data buffer transferred as part of the command. If the data read from the controller and the comparison data buffer are equivalent with no miscompares, then the command completes successfully. If there is any miscompare, the command completes with an error of Compare Failure. If metadata is provided, then a comparison is also performed for the metadata.</p> <h2>OPTIONS</h2>
<p>-s &lt;slba&gt;, --start-block=&lt;slba&gt;</p>
<p>64-bit address of the first block to access.</p>
<p>-c &lt;nlb&gt;, --block-count=&lt;nlb&gt;</p>
<p>Number of blocks to be accessed (zero-based).</p>
<p>-b &lt;size&gt;, --block-size=&lt;size&gt;</p>
<p>If specified, the logical block size in bytes, with metasize also describing the metadata size for an individual block. Discovered by identify namespace otherwise.</p>
<p>-z &lt;size&gt;, --data-size=&lt;size&gt;</p>
<p>Size of data to be compared in bytes.</p>
<p>-y &lt;metasize&gt;, --metadata-size=&lt;metasize&gt;</p>
<p>Size of metadata to be transferred in bytes.</p>
<p>-r &lt;reftag&gt;, --ref-tag=&lt;reftag&gt;</p>
<p>Reference Tag for Protection Information</p>
<p>-d &lt;data-file&gt;, --data=&lt;data-file&gt;</p>
<p>Data file.</p>
<p>-M &lt;meta&gt;, --metadata=&lt;meta&gt;</p>
<p>Metadata file.</p>
<p>-p &lt;prinfo&gt;, --prinfo=&lt;prinfo&gt;</p>
<p>Protection Information and check field.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Bit</td> <td style="vertical-align: top;">Description</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">PRACT: Protection Information Action. When set to 1, PI is stripped/inserted on read/write when the block format’s metadata size is 8. When set to 0, metadata is passes.</td> </tr> <tr> <td style="vertical-align: top;">2:0</td> <td style="vertical-align: top;">PRCHK: Protection Information Check:</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Set to 1 enables checking the guard tag</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Set to 1 enables checking the application tag</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Set to 1 enables checking the reference tag</td> </tr>
</table>
 <p>-m &lt;appmask&gt;, --app-tag-mask=&lt;appmask&gt;</p>
<p>App Tag Mask for Protection Information</p>
<p>-a &lt;apptag&gt;, --app-tag=&lt;apptag&gt;</p>
<p>App Tag for Protection Information</p>
<p>-l, --limited-retry</p>
<p>Number of limited attempts to media.</p>
<p>-f, --force-unit-access</p>
<p>FUA option to guarantee that data is stored to media.</p>
<p>-T &lt;type&gt;, --dir-type=&lt;type&gt;</p>
<p>Optional directive type. The nvme-cli only enforces the value be in the defined range for the directive type, though the NVMe specification (1.3a) defines only one directive, 01h, for write stream identifiers.</p>
<p>-S &lt;spec&gt;, --dir-spec=&lt;spec&gt;</p>
<p>Optional field for directive specifics. When used with write streams, this value is defined to be the write stream identifier. The nvme-cli will not validate the stream requested is within the controller’s capabilities.</p>
<p>-D &lt;dsm&gt;, --dsm=&lt;dsm&gt;</p>
<p>The optional data set management attributes for this command. The argument for this is the least significant 8 bits of the DSM field in a write command; the most significant 16 bits of the field come from the directive specific field, if used. This may be used to set attributes for the LBAs being written, like access frequency, type, latency, among other things, as well as yet to be defined types. Please consult the NVMe specification for detailed breakdown of how to use this field.</p>
<p>-V, --show-cmd</p>
<p>Print out the command to be sent.</p>
<p>-w, --dry-run</p>
<p>Do not actually send the command. If want to use --dry-run option, --show-cmd option <i>must</i> be set. Otherwise --dry-run option will be <i>ignored</i>.</p>
<p>-t, --latency</p>
<p>Print out the latency the IOCTL took (in us).</p>
<p>-g &lt;storage-tag&gt;, --storage-tag=&lt;storage-tag&gt;</p>
<p>Variable Sized Expected Logical Block Storage Tag(ELBST).</p>
<p>-C, --storage-tag-check</p>
<p>This flag enables Storage Tag field checking as part of end-to-end data protection processing.</p>
<p>--force</p>
<p>Ignore namespace is currently busy and performed the operation even though.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>--timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
