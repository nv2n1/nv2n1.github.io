---

title: "nvme-resv-report(1)"
name: "nvme-resv-report"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-resv-report/"
description: "nvme-resv-report – Send NVMe Reservation Report, parse the result"
---

<p>nvme-resv-report – Send NVMe Reservation Report, parse the result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme resv-report &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--numd=&lt;num-dwords&gt; | -d &lt;num-dwords&gt;] [--eds | -e]
                        [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Reservation Report command returns a Reservation Status data structure to host memory that describes the registration and reservation status of a namespace.</p>
<p>The size of the Reservation Status data structure is a function of the number of controllers in the NVM Subsystem that are associated with hosts that are registrants of the namespace (i.e., there is a Registered Controller data structure for each such controller).</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Retrieve the reservation report structure for the given nsid. This is required for the character devices, or overrides the block nsid if given.</p>
<p>-d &lt;num-dwords&gt;, --numd=&lt;num-dwords&gt;</p>
<p>Specify the number of Dwords of the Reservation Status structure to transfer. Defaults to 4k.</p>
<p>-e, --eds</p>
<p>Request extended Data Structure: If this bit is set to a <i>1</i>, then the controller returns the Extended Data Structure.</p>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to stdout. Structure is not parsed by program.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
