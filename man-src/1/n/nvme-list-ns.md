---

title: "nvme-list-ns(1)"
name: "nvme-list-ns"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-list-ns/"
description: "nvme-list-ns – Send NVMe Identify List Namespaces, return result and structure"
---

<p>nvme-list-ns – Send NVMe Identify List Namespaces, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme list-ns &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--csi=&lt;command_set_identifier&gt; | -y &lt;command_set_identifier&gt;]
                        [--all | -a]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends an identify command for namespace list and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1). If the starting namespace in the list always begins with 0 unless the '--namespace-id' option is given to override.</p>
<p>On success, the namespace array is printed for each index and nsid for a valid nsid.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Retrieve the identify list structure starting with the given nsid.</p>
<p>-y &lt;command_set_identifier&gt;, --csi=&lt;command_set_identifier&gt;</p>
<p>If this value is given, retrieve the identify list structure associated with the specified I/O command set.</p>
<p>-a, --all</p>
<p>Retrieve the identify list structure for all namespaces in the subsystem, whether attached or inactive.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•Print the namespaces present for zoned command set in JSON format</p> <pre># nvme list-ns /dev/nvme0 -y 2 -a -o json</pre> 
<p>•Print the namespaces present for NVM Command Set in normal format</p> <pre># nvme list-ns /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
