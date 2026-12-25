---

title: "nvme-io-passthru(1)"
name: "nvme-io-passthru"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-io-passthru/"
description: "nvme-io-passthru – Submit an arbitrary io command, return results"
---

<p>nvme-io-passthru – Submit an arbitrary io command, return results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme-io-passthru &lt;device&gt; [--opcode=&lt;opcode&gt; | -O &lt;opcode&gt;]
                        [--flags=&lt;flags&gt; | -f &lt;flags&gt;] [-rsvd=&lt;rsvd&gt; | -R &lt;rsvd&gt;]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;] [--cdw2=&lt;cdw2&gt; | -2 &lt;cdw2&gt;]
                        [--cdw3=&lt;cdw3&gt; | -3 &lt;cdw3&gt;] [--cdw10=&lt;cdw10&gt; | -4 &lt;cdw10&gt;]
                        [--cdw11=&lt;cdw11&gt; | -5 &lt;cdw11&gt;] [--cdw12=&lt;cdw12&gt; | -6 &lt;cdw12&gt;]
                        [--cdw13=&lt;cdw13&gt; | -7 &lt;cdw13&gt;] [--cdw14=&lt;cdw14&gt; | -8 &lt;cdw14&gt;]
                        [--cdw15=&lt;cdw15&gt; | -9 &lt;cdw15&gt;]
                        [--data-len=&lt;data-len&gt; | -l &lt;data-len&gt;]
                        [--metadata-len=&lt;len&gt; | -m &lt;len&gt;]
                        [--read | -r] [--write | -w]
                        [--input-file=&lt;file&gt; | -i &lt;file&gt;]
                        [--metadata=&lt;file&gt; | -M &lt;file&gt;]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;] [--show-command | -s]
                        [--dry-run | -d] [--raw-binary | -b]
                        [--prefill=&lt;prefill&gt; | -p &lt;prefill&gt;]
                        [--latency | -T]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Submits an arbitrary NVMe IO command and returns the applicable results. This may be the simply the command’s result and status, or may also include a buffer if the command returns one. This command does no interpretation of the opcodes or options.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned structure (if applicable) may be returned in one of several ways depending on the option flags; the structure may printed by the program as a hex dump, or may be returned as a raw buffer printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-O &lt;opcode&gt;, --opcode=&lt;opcode&gt;</p>
<p>The NVMe opcode to send to the device in the command Required argument as this param is mandatory.</p>
<p>-f &lt;flags&gt;, --flags=&lt;flags&gt;</p>
<p>The NVMe command flags to send to the device in the command</p>
<p>-R &lt;rsvd&gt;, --rsvd=&lt;rsvd&gt;</p>
<p>The value for the reserved field in the command.</p>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>The value for the ns-id in the command. Defaults to <i>0</i>.</p>
<p>-[2-9] &lt;cdw&gt;, --cdw[2-3,10-15]=&lt;cdw&gt;</p>
<p>Specifies the command dword value for that specified entry in the command</p>
<p>-r, --read, -w, --write</p>
<p>Used for the data-direction for the command and required for commands sending/receiving data. Don’t use both read and write at the same time.</p>
<p>-i &lt;file&gt;, --input-file=&lt;file&gt;</p>
<p>If the command is a data-out (write) command, use this file to fill the buffer sent to the device. If no file is given, assumed to use STDIN. If the command is a data-in (read) command, the data returned from the device will be saved here.</p>
<p>-M &lt;file&gt;, --metadata=&lt;file&gt;</p>
<p>If the command is a data-out (write) command, use this file to fill the metadata buffer sent to the device. If no file is given, assumed to use STDIN. If the command is a data-in (read) command, the metadata returned from the device will be saved here.</p>
<p>-l &lt;data-len&gt;, --data-len=&lt;data-len&gt;</p>
<p>The data length for the buffer used for this command.</p>
<p>-m &lt;data-len&gt;, --metadata-len=&lt;data-len&gt;</p>
<p>The metadata length for the buffer used for this command.</p>
<p>-s, --show-cmd</p>
<p>Print out the command to be sent.</p>
<p>-d, --dry-run</p>
<p>Do not actually send the command. If want to use --dry-run option, --show-cmd option <i>must</i> be set. Otherwise --dry-run option will be <i>ignored</i>.</p>
<p>-b, --raw-binary</p>
<p>Print the raw returned buffer to stdout if the command returns data or a structure.</p>
<p>-p &lt;prefill&gt;, --prefill &lt;prefill&gt;</p>
<p>Prefill the buffer with a predetermined byte value. Defaults to 0. This may be useful if the data you are writing is shorter than the required buffer, and you need to pad it with a known value. It may also be useful if you need to confirm if a device is overwriting a buffer on a data-in command.</p>
<p>-T, --latency</p>
<p>Print out the latency the IOCTL took (in us).</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>nvme io-passthru /dev/nvme0n1 --opcode=2 --namespace-id=1 --data-len=4096 --read --cdw10=0 --cdw11=0 --cdw12=0x70000 --raw-binary</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
