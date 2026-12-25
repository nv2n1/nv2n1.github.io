---

title: "nvme-detach-ns(1)"
name: "nvme-detach-ns"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-detach-ns/"
description: "nvme-detach-ns – Send NVMe detach namespace, return result."
---

<p>nvme-detach-ns – Send NVMe detach namespace, return result.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme detach-ns &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--controllers=&lt;ctrl-list,&gt; | -c &lt;ctrl-list,&gt;
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the nvme namespace detach command for the provided namespace identifier, attaching to the provided list of controller identifiers.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>The namespace identifier to detach.</p>
<p>-c &lt;ctrl-list,&gt;, --controllers=&lt;ctrl-list,&gt;</p>
<p>The comma separated list of controller identifiers to detach the namespace from.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
