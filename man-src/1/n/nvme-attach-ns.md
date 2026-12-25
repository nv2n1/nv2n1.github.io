---

title: "nvme-attach-ns(1)"
name: "nvme-attach-ns"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-attach-ns/"
description: "nvme-attach-ns – Send NVMe attach namespace, return result."
---

<p>nvme-attach-ns – Send NVMe attach namespace, return result.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme attach-ns &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--controllers=&lt;ctrl-list,&gt; | -c &lt;ctrl-list,&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the nvme namespace attach command for the provided namespace identifier, attaching to the provided list of controller identifiers.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0) but not a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>The namespace identifier to attach but not attached already.</p>
<p>-c &lt;ctrl-list,&gt;, -controllers=&lt;ctrl-list,&gt;</p>
<p>The comma separated list of controller identifiers to attach the namespace too. If no list is provided, the namespace will be attached to the &lt;device&gt; controller used for this command.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2> <pre>Attach namespace 2 to the controllers with id 0x21 and 0x22:</pre>  <pre># nvme attach-ns /dev/nvme1 -n 0x2 -c 0x21,0x22</pre>  <pre>Attach namespace 3 to nvme0:</pre>  <pre># nvme attach-ns /dev/nvme0 -n 3</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
