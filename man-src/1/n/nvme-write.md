---

title: "nvme-write(1)"
name: "nvme-write"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-write/"
description: "nvme-write – Send an NVMe write command, provide results"
---

<p>nvme-write – Send an NVMe write command, provide results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme-write &lt;device&gt; [--start-block=&lt;slba&gt; | -s &lt;slba&gt;]
                        [--block-count=&lt;nlb&gt; | -c &lt;nlb&gt;]
                        [--block-size=&lt;size&gt; | -b &lt;size&gt;]
                        [--data-size=&lt;size&gt; | -z &lt;size&gt;]
                        [--metadata-size=&lt;size&gt; | -y &lt;size&gt;]
                        [--ref-tag=&lt;reftag&gt; | -r &lt;reftag&gt;]
                        [--data=&lt;data-file&gt; | -d &lt;data-file&gt;]
                        [--metadata=&lt;metadata-file&gt; | -M &lt;metadata-file&gt;]
                        [--prinfo=&lt;prinfo&gt; | -p &lt;prinfo&gt;]
                        [--app-tag-mask=&lt;appmask&gt; | -m &lt;appmask&gt;]
                        [--app-tag=&lt;apptag&gt; | -a &lt;apptag&gt;]
                        [--limited-retry | -l] [--force-unit-access | -f]
                        [--dir-type=&lt;type&gt; | -T &lt;type&gt;]
                        [--dir-spec=&lt;spec&gt; | -S &lt;spec&gt;] [--dsm=&lt;dsm&gt; | -D &lt;dsm&gt;]
                        [--show-command | -V] [--dry-run | -w] [--latency | -t]
                        [--storage-tag&lt;storage-tag&gt; | -g &lt;storage-tag&gt;]
                        [--storage-tag-check | -C] [--force]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Write command writes the logical blocks specified by the command to the medium from the data data buffer provided. Will use stdin by default if you don’t provide a file.</p> <h2>OPTIONS</h2>
<p>-s &lt;slba&gt;, --start-block=&lt;slba&gt;</p>
<p>Start block.</p>
<p>-c, --block-count</p>
<p>The number of blocks to transfer. This is a zeroes based value to align with the kernel’s use of this field. (ie. 0 means transfer 1 block).</p>
<p>-b &lt;size&gt;, --block-size=&lt;size&gt;</p>
<p>If specified, the logical block size in bytes, with metasize also describing the metadata size for an individual block. Discovered by identify namespace otherwise.</p>
<p>-z &lt;size&gt;, --data-size=&lt;size&gt;</p>
<p>Size of data, in bytes.</p>
<p>-y &lt;size&gt;, --metadata-size=&lt;size&gt;</p>
<p>Size of metadata in bytes.</p>
<p>-d &lt;data-file&gt;, --data=&lt;data-file&gt;</p>
<p>Data file. If none provided, contents are sent from STDIN.</p>
<p>-M &lt;metadata-file&gt;, --metadata=&lt;metadata-file&gt;</p>
<p>Metadata file, if necessary.</p>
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
<p>-f, --force-unit-access</p>
<p>Set the force-unit access flag.</p>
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
