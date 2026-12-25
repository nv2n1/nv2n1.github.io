---

title: "nvme-list-ctrl(1)"
name: "nvme-list-ctrl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-list-ctrl/"
description: "nvme-list-ctrl – Send NVMe Identify List Controllers, return result and structure"
---

<p>nvme-list-ctrl – Send NVMe Identify List Controllers, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme list-ctrl &lt;device&gt; [--cntid=&lt;cntid&gt; | -c &lt;cntid&gt;]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends an identify command for controller list and provides the result and returned structure. This uses either mode 12h or 13h depending on the requested namespace identifier.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1). The starting controller in the list always begins with 0 unless the '--cntid' option is given to override.</p>
<p>On success, the controller array is printed for each index and controller identifier.</p> <h2>OPTIONS</h2>
<p>-c &lt;cntid&gt;, --cntid=&lt;cntid&gt;</p>
<p>Retrieve the identify list structure starting with the given controller id.</p>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>If provided, will request the controllers attached to the specified namespace. If no namespace is given, or set to 0, the command requests the controller list for the entire subsystem, whether or not they are attached to namespace(s).</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
